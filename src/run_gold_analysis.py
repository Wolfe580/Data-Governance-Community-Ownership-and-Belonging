from itertools import combinations
from pathlib import Path
import duckdb
import pandas as pd
from scipy import stats

REPO_ROOT = Path(__file__).resolve().parent.parent
SQL_FILE = REPO_ROOT / "src" / "gold_analysis.sql"
OUTPUT_MD = REPO_ROOT / "outputs" / "gold_analytical_findings.md"
GOLD_CSV = REPO_ROOT / "data" / "processed" / "gold_council_ownership_cohesion.csv"


def df_to_markdown(df: pd.DataFrame) -> str:
    headers = "| " + " | ".join(str(c) for c in df.columns) + " |"
    sep = "| " + " | ".join(":---" for _ in df.columns) + " |"
    rows = [
        "| " + " | ".join(str(v) for v in row) + " |"
        for row in df.itertuples(index=False)
    ]
    return "\n".join([headers, sep, *rows])


def main() -> None:
    con = duckdb.connect(database=":memory:")
    con.execute(SQL_FILE.read_text(encoding="utf-8"))

    tier_df = con.execute("SELECT * FROM gold_ownership_tier_comparison").df()
    region_df = con.execute("SELECT * FROM gold_regional_summary").df()
    quadrant_df = con.execute("SELECT * FROM gold_quadrant_outliers").df()
    equity_df = con.execute("SELECT * FROM gold_subgroup_equity_gaps").df()
    drivers_df = con.execute("SELECT * FROM gold_structural_drivers").df()
    quartile_equity_df = con.execute("SELECT * FROM gold_quartile_equity_gaps").df()
    council_df = con.execute("SELECT * FROM gold_council_summary").df()

    council_df.to_csv(GOLD_CSV, index=False)

    valid = council_df.dropna(subset=["asset_count", "belonging_very_strongly"])

    # 1. Correlation & Null Hypothesis Sensitivity Tests (Overall, Non-H&I, and Per-Region)
    scopes = [
        ("All 32 Councils", valid),
        ("Excluding Highlands & Islands (n=26)", valid[valid["macro_region"] != "Highlands & Islands"]),
    ]
    for reg, grp in valid.groupby("macro_region"):
        if len(grp) >= 4:
            scopes.append((f"Within Region: {reg} (n={len(grp)})", grp))

    stat_rows = []
    for label, sub in scopes:
        r_p, p_p = stats.pearsonr(sub["asset_count"], sub["belonging_very_strongly"])
        r_s, p_s = stats.spearmanr(sub["asset_count"], sub["belonging_very_strongly"])
        stat_rows.append({
            "sample_scope": label,
            "pearson_r": round(float(r_p), 3),
            "pearson_p": round(float(p_p), 4),
            "spearman_rho": round(float(r_s), 3),
            "spearman_p": round(float(p_s), 4),
            "null_hypothesis_verdict": "Reject Null (p < 0.05)" if p_s < 0.05 else "Cannot Reject Null (p >= 0.05)",
        })
    corr_df = pd.DataFrame(stat_rows)

    # 2. Cross-Regional Overlap Tests (Kruskal-Wallis + Pairwise Mann-Whitney U)
    region_groups = [grp["belonging_very_strongly"].values for _, grp in valid.groupby("macro_region")]
    kw_stat, kw_p = stats.kruskal(*region_groups)

    overlap_rows = []
    for (reg_a, grp_a), (reg_b, grp_b) in combinations(valid.groupby("macro_region"), 2):
        _, u_p = stats.mannwhitneyu(
            grp_a["belonging_very_strongly"],
            grp_b["belonging_very_strongly"],
            alternative="two-sided",
        )
        diff_pp = round((grp_a["belonging_very_strongly"].mean() - grp_b["belonging_very_strongly"].mean()) * 100, 1)
        overlap_rows.append({
            "region_a": reg_a,
            "region_b": reg_b,
            "mean_diff_pp": f"{diff_pp:+.1f} pp",
            "mann_whitney_p": round(float(u_p), 4),
            "distributional_overlap": "Statistically Indistinguishable (Overlap)" if u_p >= 0.05 else "Distinct Regional Divergence (p < 0.05)",
        })
    overlap_df = pd.DataFrame(overlap_rows).sort_values("mann_whitney_p", ascending=False)

    # 3. Competing Structural Drivers Horse-Race (Asset Count vs. Stressors, Mutual Aid & Isolation)
    driver_specs = [
        ("Community Ownership: Asset Count (All 32 Councils)", "asset_count", drivers_df),
        ("Community Ownership: Asset Count (Excl. Highlands & Islands, n=26)", "asset_count", drivers_df[drivers_df["macro_region"] != "Highlands & Islands"]),
        ("Social Capital: Mutual Aid Agreement (Sheet 28)", "avg_mutual_aid_agreement", drivers_df),
        ("Environmental Stressor: Neighbourhood Problems (Sheet 31)", "avg_neighbourhood_problems_pct", drivers_df),
        ("Social Isolation: Never Lonely Share (Sheet 47)", "never_lonely_pct", drivers_df),
        ("Social Contact: Weekly Socializing Share (Sheet 43)", "weekly_social_contact_pct", drivers_df),
    ]

    driver_rows = []
    for label, col, sub_df in driver_specs:
        clean_sub = sub_df.dropna(subset=[col, "belonging_very_strongly"])
        if len(clean_sub) < 3:
            continue
        r_p, p_p = stats.pearsonr(clean_sub[col], clean_sub["belonging_very_strongly"])
        r_p, p_p = stats.pearsonr(clean_sub[col], clean_sub["belonging_very_strongly"])
        r_s, p_s = stats.spearmanr(clean_sub[col], clean_sub["belonging_very_strongly"])
        driver_rows.append({
            "explanatory_lever": label,
            "pearson_r": round(float(r_p), 3),
            "spearman_rho": round(float(r_s), 3),
            "spearman_p": round(float(p_s), 4),
            "effect_direction": "Positive" if r_s > 0 else "Negative",
            "significant_05": "YES (p < 0.05)" if p_s < 0.05 else "NO (p >= 0.05)",
        })
    driver_comparison_df = pd.DataFrame(driver_rows)

    report = [
        "# Gold Layer Synthesis: Community Ownership, Regional Overlap & Subgroup Equity",
        "Cross-domain SQL and statistical synthesis across 32 Scottish Local Authorities.\n",
        "## 1. Cohesion Averages by Community Ownership Quartile",
        df_to_markdown(tier_df),
        "\n## 2. Hypothesis & Confounding Sensitivity Tests (Pearson r, Spearman rho & p-Values)",
        "Tests whether the ownership-belonging link holds across all councils, outside Highlands & Islands, and within individual macro-regions:\n",
        df_to_markdown(corr_df),
        "\n## 3. Macro-Regional Stratification & Cross-Regional Overlap",
        f"**Global Kruskal-Wallis Test across all 5 regions:** H = `{kw_stat:.3f}`, p = `{kw_p:.4f}`\n",
        "### 3a. Regional Summary",
        df_to_markdown(region_df),
        "\n### 3b. Pairwise Cross-Regional Overlap (Mann-Whitney U Test)",
        "Pairs with `p >= 0.05` share statistically overlapping belonging distributions despite differences in community asset ownership:\n",
        df_to_markdown(overlap_df),
        "\n## 4. Inverse & Counter-Hypothesis Cases (Median Split Quadrants)",
        df_to_markdown(quadrant_df),
        "\n## 5. Subgroup Equity & Suppression Audit in Top 5 Ownership Councils",
        df_to_markdown(equity_df),
        "\n## 6. Competing Structural Drivers: Asset Ownership vs. Local Environment & Isolation",
        "Tests how strongly community asset counts predict `'Very strongly'` belonging compared to mutual aid, neighbourhood problems, loneliness, and social contact:\n",
        df_to_markdown(driver_comparison_df),
        "\n## 7. Socio-Economic Equity Gaps Across All Ownership Quartiles (Q1 -> Q4)",
        "Tests whether higher community asset ownership narrows belonging disparities across Tenure, SIMD Deprivation, and Disability:\n",
        df_to_markdown(quartile_equity_df),
        "\n## 8. Full 32 Local Authority Master Table",
        df_to_markdown(council_df),
        "",
    ]

    OUTPUT_MD.write_text("\n".join(report), encoding="utf-8")
    print(f"Gold synthesis written to {OUTPUT_MD}")
    print("\n--- COMPETING STRUCTURAL DRIVERS ---")
    print(driver_comparison_df.to_string(index=False))
    print("\n--- SOCIO-ECONOMIC EQUITY BY QUARTILE ---")
    print(quartile_equity_df.to_string(index=False))


if __name__ == "__main__":
    main()
