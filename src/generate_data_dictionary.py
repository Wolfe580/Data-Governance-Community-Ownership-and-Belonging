from pathlib import Path
import duckdb
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
SILVER_DIR = REPO_ROOT / "data" / "processed"
OUT_CSV = REPO_ROOT / "metadata" / "data_dictionary.csv"
OUT_CSV.parent.mkdir(parents=True, exist_ok=True)

# Semantic governance metadata maintained by the Data Steward
SEMANTIC_CATALOG = {
    "geography_code": ("PK/FK", "^S(12|92)\\d{6}$", "Public (OGL v3.0)", "Authoritative ONS/Scottish Government GSS geographic identifier (32 Councils + Scotland)."),
    "geography_name": ("UK", "NOT NULL", "Public (OGL v3.0)", "Canonical Scottish Government Local Authority or country name."),
    "geography_type": ("NONE", "IN ('Council Areas', 'Country')", "Public (OGL v3.0)", "Administrative geography tier distinguishing Local Authorities from national totals."),
    "geography_name_clean": ("NONE", "NOT NULL", "Public (OGL v3.0)", "Whitespace- and footnote-stripped geography label retained for audit traceability."),
    "macro_region": ("NONE", "NOT NULL", "Derived Analytical", "Analytical grouping into 5 Scottish macro-regions for regional stratification and overlap testing."),
    "asset_count": ("NONE", "asset_count >= group_count", "Public (OGL v3.0)", "Cumulative count of land parcels and physical assets in community ownership (Dec 2025)."),
    "group_count": ("NONE", "group_count >= 0", "Public (OGL v3.0)", "Count of distinct community-controlled organisations owning at least one asset."),
    "area_hectares": ("NONE", "area_hectares >= 0 OR NULL", "Public (OGL v3.0)", "Terrestrial land footprint in hectares; NULL where assets lack land area (e.g. ferries/pontoons)."),
    "pct_land_area": ("NONE", "0.0 <= val <= 1.0 (or 0-100 in Gold)", "Public (OGL v3.0)", "Share of total Local Authority land area in community ownership."),
    "is_negligible_pct": ("NONE", "IN (TRUE, FALSE)", "Public (OGL v3.0)", "Governance flag indicating raw source contained [v] (percentage below display precision)."),
    "asset_count_quartile": ("NONE", "IN (1, 2, 3, 4)", "Derived Analytical", "Equal-count quartile rank (NTILE(4)) ordering councils from lowest (1) to highest (4) asset count."),
    "sheet_id": ("NONE", "IN ('1'..'47')", "Public (OGL v3.0)", "Source worksheet number from the SHS 2025 Neighbourhoods and Communities .ods release."),
    "table_title": ("NONE", "NOT NULL", "Public (OGL v3.0)", "Full official title of the source SHS cross-tabulation worksheet."),
    "indicator_dimension": ("NONE", "NOT NULL", "Public (OGL v3.0)", "Row-axis dimension label from source worksheet (e.g. Rating, Description, Answer, Sex)."),
    "indicator_item": ("NONE", "NOT NULL", "Public (OGL v3.0)", "Specific survey statement, response category, or demographic slice on the row axis."),
    "breakdown_category": ("NONE", "NOT NULL", "Public (OGL v3.0)", "Column-axis demographic breakdown or response category (e.g. All, Disabled, Social rented, Base)."),
    "numeric_value": ("NONE", "0.0 <= val <= 1.0 (excl. Base)", "Public (OGL - SDC Protected)", "Parsed survey proportion (0-1 scale) or unweighted respondent base; NULL when suppressed ([u])."),
    "is_suppressed": ("NONE", "IN (TRUE, FALSE)", "Public (OGL - SDC Protected)", "Statistical Disclosure Control flag indicating cell was redacted ([u]) due to small sample base."),
    "raw_str": ("NONE", "NOT NULL", "Public (OGL v3.0)", "Unmodified string value from Bronze worksheet preserved for lineage auditability."),
    "belonging_very_strongly": ("NONE", "0.0 <= val <= 1.0", "Public (OGL v3.0)", "Share of adults feeling they belong 'Very strongly' to their community (SHS 2025 Sheet 21 All)."),
    "belonging_combined_strong": ("NONE", "0.0 <= val <= 1.0", "Derived Analytical", "Combined share of 'Very strongly' and 'Fairly strongly' belonging (SHS 2025 Sheet 21 All)."),
    "neighbourhood_good_pct": ("NONE", "0.0 <= val <= 1.0", "Public (OGL v3.0)", "Share of adults rating their neighbourhood 'Very/fairly good' (SHS 2025 Sheet 6 All)."),
    "avg_mutual_aid_agreement": ("NONE", "0.0 <= val <= 1.0", "Derived Analytical", "Mean agreement across SHS 2025 Sheet 28 neighbourhood involvement statements."),
    "never_lonely_pct": ("NONE", "0.0 <= val <= 1.0", "Public (OGL v3.0)", "Share of adults feeling lonely 'None or almost none of the time' (SHS 2025 Sheet 47 All)."),
}


def main() -> None:
    con = duckdb.connect(database=":memory:")
    records = []

    for csv_path in sorted(SILVER_DIR.glob("*.csv")):
        table_name = csv_path.stem
        layer = "Gold" if table_name.startswith("gold_") else "Silver"

        # Introspect physical schema directly via DuckDB SQL
        schema_df = con.execute(f"DESCRIBE SELECT * FROM read_csv_auto('{csv_path.as_posix()}')").df()
        row_count = con.execute(f"SELECT COUNT(*) FROM read_csv_auto('{csv_path.as_posix()}')").fetchone()[0]

        for row in schema_df.itertuples(index=False):
            col_name = row.column_name
            col_type = row.column_type
            null_cnt = con.execute(
                f'SELECT COUNT(*) FROM read_csv_auto(\'{csv_path.as_posix()}\') WHERE "{col_name}" IS NULL'
            ).fetchone()[0]

            key_type, val_rule, sensitivity, definition = SEMANTIC_CATALOG.get(
                col_name,
                ("NONE", "UNMAPPED", "Review Required", "TODO: Missing business definition in semantic catalog."),
            )

            records.append({
                "layer": layer,
                "table_name": table_name,
                "table_rows": row_count,
                "column_name": col_name,
                "duckdb_type": col_type,
                "observed_nulls": null_cnt,
                "nullable": null_cnt > 0,
                "key_type": key_type,
                "validation_rule": val_rule,
                "sensitivity_tier": sensitivity,
                "business_definition": definition,
            })

    dict_df = pd.DataFrame(records)
    dict_df.to_csv(OUT_CSV, index=False)
    print(f"Generated {OUT_CSV} covering {len(dict_df)} columns across {dict_df['table_name'].nunique()} tables.")


if __name__ == "__main__":
    main()
