from pathlib import Path
import duckdb
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
SQL_FILE = REPO_ROOT / "src" / "quality_checks.sql"
OUTPUT_FILE = REPO_ROOT / "outputs" / "governance_scorecard.md"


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
    sql_script = SQL_FILE.read_text(encoding="utf-8")
    con.execute(sql_script)

    summary_df = con.execute("SELECT * FROM audit_rule_summary").df()
    domain_supp_df = con.execute("SELECT * FROM audit_suppression_by_domain").df()
    council_supp_df = con.execute("SELECT * FROM audit_suppression_by_council").df()

    report = [
        "# Data Governance & Quality Audit Scorecard",
        "Automated SQL validation executed via DuckDB against Silver layer datasets.\n",
        "## 1. Governance Rule Execution Summary",
        df_to_markdown(summary_df),
        "\n## 2. Statistical Disclosure Suppression (`[u]`) by SHS Domain",
        "Quantifies the share of sub-population cells suppressed due to small unweighted bases:\n",
        df_to_markdown(domain_supp_df),
        "\n## 3. Top 10 Local Authorities by Subgroup Suppression Rate",
        "Highlights councils where small sample sizes most heavily restrict subgroup equity analysis:\n",
        df_to_markdown(council_supp_df),
        "",
    ]

    OUTPUT_FILE.write_text("\n".join(report), encoding="utf-8")
    print(f"Governance scorecard written to {OUTPUT_FILE}")
    print("\n--- RULE SUMMARY ---")
    print(summary_df.to_string(index=False))


if __name__ == "__main__":
    main()
