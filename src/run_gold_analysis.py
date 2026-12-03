from itertools import combinations
from pathlib import Path
import duckdb
import numpy as np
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


def fit_standardized_ols(df: pd.DataFrame, target: str, features: list[tuple[str, str]]) -> tuple[pd.DataFrame, float, float]:
    """
    Standardizes (z-scores) target and non-constant predictors to estimate relative
    beta weights, t-statistics, p-values, and overall model R-squared.
    """
    active_features = [
        (lbl, col) for lbl, col in features
        if col in df.columns and df[col].dropna().nunique() > 1
    ]
    cols = [target] + [col for _, col in active_features]
    clean = df[cols].dropna().copy()
    n = len(clean)
    k = len(active_features)

    z_df = (clean - clean.mean()) / clean.std(ddof=1)
    y = z_df[target].values
    X_raw = z_df[[col for _, col in active_features]].values
    X = np.column_stack([np.ones(n), X_raw])

    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    y_hat = X @ beta
    residuals = y - y_hat

    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r_squared = 1.0 - (ss_res / ss_tot)
    adj_r_squared = 1.0 - (1.0 - r_squared) * (n - 1) / max(n - k - 1, 1)

    mse = ss_res / max(n - k - 1, 1)
    cov_beta = mse * np.linalg.pinv(X.T @ X)
    se_beta = np.sqrt(np.maximum(np.diag(cov_beta), 0.0))

    rows = []
    for idx, (label, col) in enumerate(active_features, start=1):
        b_val = float(beta[idx])
        se_val = float(se_beta[idx])
        t_val = b_val / se_val if se_val > 0 else 0.0
        p_val = float(2 * (1 - stats.t.cdf(abs(t_val), df=max(n - k - 1, 1))))
        rows.append({
            "predictor_factor": label,
            "standardized_beta": round(b_val, 3),
            "std_error": round(se_val, 3),
            "t_stat": round(t_val, 3),
            "p_value": round(p_val, 4),
            "independent_effect": "Significant (p < 0.05)" if p_val < 0.05 else "Attenuated / Non-significant",
        })

    res_df = pd.DataFrame(rows).sort_values("standardized_beta", key=abs, ascending=False)
    return res_df, round(float(r_squared), 3), round(float(adj_r_squared), 3)

def main() -> None:
    con = duckdb.connect(database=":memory:")
    con.execute(SQL_FILE.read_text(encoding="utf-8"))

    tier_df = con.execute("SELECT * FROM gold_ownership_tier_comparison").df()
    region_df = con.execute("SELECT * FROM gold_regional_summary").df()
    quadrant_df = con.execute("SELECT * FROM gold_quadrant_outliers").df()
    quartile_equity_df = con.execute("SELECT * FROM gold_quartile_equity_gaps").df()
    council_df = con.execute("SELECT * FROM gold_council_summary").df()

    council_df.to_csv(GOLD_CSV, index=False)
    valid = council_df.dropna(subset=["asset_count", "belonging_very_strongly"])

    # 1. Geographic & Regional Sensitivity Tests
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

    # 3. Full 8-Domain Bivariate Horse-Race & Ownership Interaction Matrix
    factor_specs = [
        ("Community Ownership: Asset Count (Table 12a)", "asset_count"),
        ("Neighbourhood Rating: Good Place to Live (Sheet 6)", "neighbourhood_good_pct"),
        ("Civic Action: Local People Take Action (Sheet 11)", "civic_action_agree_pct"),
        ("Physical Space: Welcoming Places to Meet (Sheet 11)", "welcoming_places_agree_pct"),
        ("Social Capital: Mutual Aid Agreement (Sheet 28)", "avg_mutual_aid_agreement"),
        ("Environmental Stressor: Neighbourhood Problems (Sheet 31)", "avg_neighbourhood_problems_pct"),
        ("Perceived Safety: Walking Alone After Dark (Sheet 38)", "safe_after_dark_pct"),
        ("Social Contact: Weekly Socializing Share (Sheet 44)", "weekly_social_contact_pct"),
        ("Social Isolation: Never Lonely Share (Sheet 47)", "never_lonely_pct"),
    ]

    driver_rows = []
    for label, col in factor_specs:
        clean_sub = valid.dropna(subset=[col, "belonging_very_strongly", "asset_count"])
        if len(clean_sub) < 3:
            continue
        r_b, p_b = stats.spearmanr(clean_sub[col], clean_sub["belonging_very_strongly"])
        r_own, p_own = stats.spearmanr(clean_sub[col], clean_sub["asset_count"])
        driver_rows.append({
            "factor_across_8_domains": label,
            "rho_vs_belonging": round(float(r_b), 3),
            "p_belonging": round(float(p_b), 4),
            "rho_vs_asset_count": round(float(r_own), 3),
            "p_asset_count": round(float(p_own), 4),
        })
    driver_comparison_df = pd.DataFrame(driver_rows).sort_values("rho_vs_belonging", key=abs, ascending=False)

    # 4. Multivariate Standardized Regression (Weighing All Factors Simultaneously)
    ols_features = [
        ("Community Ownership: Asset Count", "asset_count"),
        ("Environmental Stressor: Neighbourhood Problems", "avg_neighbourhood_problems_pct"),
        ("Social Capital: Mutual Aid Agreement", "avg_mutual_aid_agreement"),
        ("Civic Action: Local People Take Action", "civic_action_agree_pct"),
        ("Physical Space: Welcoming Places to Meet", "welcoming_places_agree_pct"),
        ("Perceived Safety: Walking Alone After Dark", "safe_after_dark_pct"),
        ("Social Contact: Weekly Socializing", "weekly_social_contact_pct"),
        ("Social Isolation: Never Lonely Share", "never_lonely_pct"),
    ]
    ols_df, r2, adj_r2 = fit_standardized_ols(valid, "belonging_very_strongly", ols_features)

    report = [
        "# Gold Layer Synthesis: Comprehensive 8-Domain Model, Interactions & Equity",
        "Cross-domain SQL and statistical synthesis across all 32 Scottish Local Authorities.\n",
        "## 1. All 8 SHS Cohesion Domains by Community Ownership Quartile",
        df_to_markdown(tier_df),
        "\n## 2. Geographic & Regional Sensitivity Tests (Ownership vs. Belonging)",
        df_to_markdown(corr_df),
        "\n## 3. Macro-Regional Stratification & Cross-Regional Overlap",
        f"**Global Kruskal-Wallis Test across all 5 regions:** H = `{kw_stat:.3f}`, p = `{kw_p:.4f}`\n",
        "### 3a. Regional Summary",
        df_to_markdown(region_df),
        "\n### 3b. Pairwise Cross-Regional Overlap (Mann-Whitney U Test)",
        df_to_markdown(overlap_df),
        "\n## 4. Inverse & Counter-Hypothesis Cases (Median Split Quadrants)",
        df_to_markdown(quadrant_df),
        "\n## 5. Full 8-Domain Interaction Matrix (Correlation with Belonging & Asset Ownership)",
        "Shows both how strongly each factor predicts `'Very strongly'` belonging (`rho_vs_belonging`) and how strongly it interacts with community asset counts (`rho_vs_asset_count`):\n",
        df_to_markdown(driver_comparison_df),
        "\n## 6. Multivariate Standardized Regression (Simultaneous Factor Weights)",
        f"**Model Fit across 32 Councils:** R² = `{r2}`, Adjusted R² = `{adj_r2}`\n",
        "Standardized beta weights (`z-scores`) measure each factor's independent effect on `'Very strongly'` belonging when all other factors are held constant:\n",
        df_to_markdown(ols_df),
        "\n## 7. Socio-Economic & Generational Equity Gaps Across Ownership Quartiles (Q1 -> Q4)",
        df_to_markdown(quartile_equity_df),
        "\n## 8. Full 32 Local Authority Master Table",
        df_to_markdown(council_df),
        "",
    ]

    OUTPUT_MD.write_text("\n".join(report), encoding="utf-8")
    print(f"Gold synthesis written to {OUTPUT_MD}")
    print("\n--- 8-DOMAIN INTERACTION MATRIX ---")
    print(driver_comparison_df.to_string(index=False))
    print(f"\n--- MULTIVARIATE REGRESSION (R2={r2}, Adj R2={adj_r2}) ---")
    print(ols_df.to_string(index=False))


if __name__ == "__main__":
    main()
