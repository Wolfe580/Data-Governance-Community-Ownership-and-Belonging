from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "data" / "rawdata"
OUTPUT_FILE = REPO_ROOT / "outputs" / "source_profile.md"
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)


def profile_dataframe(df: pd.DataFrame) -> list[str]:
    lines = [
        f"- **Rows:** {len(df):,} | **Columns:** {len(df.columns)}",
        "| Column Name | Inferred Type | Nulls | Sample / Range |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for col in df.columns:
        series = df[col].dropna()
        null_count = int(df[col].isna().sum())
        dtype = str(df[col].dtype)
        if series.empty:
            sample = "All NULL"
        elif pd.api.types.is_numeric_dtype(series):
            sample = f"{series.min()} to {series.max()}"
        else:
            unique_vals = series.astype(str).unique()[:3]
            sample = ", ".join(v[:35] for v in unique_vals)
        lines.append(f"| `{col}` | `{dtype}` | {null_count:,} | {sample} |")
    return lines


def main() -> None:
    report = [
        "# Raw Data Source Profile",
        "Automated read-only structural inventory of `data/rawdata/`.\n",
    ]

    files = sorted(p for p in RAW_DIR.rglob("*") if p.is_file() and not p.name.startswith("."))
    if not files:
        print(f"No files found in {RAW_DIR}. Check your folder path.")
        return

    for file_path in files:
        rel_path = file_path.relative_to(RAW_DIR)
        report.append(f"## File: `{rel_path}`")
        suffix = file_path.suffix.lower()

        if suffix == ".csv":
            df = pd.read_csv(file_path, low_memory=False)
            report.extend(profile_dataframe(df))
            report.append("")

        elif suffix in {".xlsx", ".xls", ".ods"}:
            engine = "odf" if suffix == ".ods" else None
            excel = pd.ExcelFile(file_path, engine=engine)
            report.append(
                f"- **Workbook Sheets ({len(excel.sheet_names)}):** "
                f"{', '.join(f'`{s}`' for s in excel.sheet_names)}\n"
            )
            for sheet in excel.sheet_names:
                report.append(f"### Sheet: `{sheet}`")
                preview = pd.read_excel(file_path, sheet_name=sheet, engine=engine, nrows=10)
                report.extend(profile_dataframe(preview))
                report.append("")


    OUTPUT_FILE.write_text("\n".join(report), encoding="utf-8")
    print(f"Profile written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
