from pathlib import Path
import re
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "data" / "rawdata"
SILVER_DIR = REPO_ROOT / "data" / "processed"
SILVER_DIR.mkdir(parents=True, exist_ok=True)

OWNERSHIP_XLSX = RAW_DIR / "Community+Ownership+in+Scotland+2025+-+Tables.xlsx"
SHS_2025_ODS = RAW_DIR / "Community-Belonging-SHS+2025+Neighbourhoods+and+Communities.ods"
SHS_LEGACY_CSV = RAW_DIR / "Community-belonging-SHS.csv"

SHS_DOMAINS = [
    ("01_neighbourhood_rating", range(1, 11)),
    ("02_neighbourhood_strengths", range(11, 21)),
    ("03_community_belonging", range(21, 28)),
    ("04_mutual_aid", range(28, 31)),
    ("05_neighbourhood_problems", range(31, 37)),
    ("06_perceived_safety", range(37, 43)),
    ("07_social_contact", range(43, 45)),
    ("08_loneliness", range(45, 48)),
]


def clean_label(val: object) -> str:
    if pd.isna(val):
        return ""
    text = str(val).replace("\xa0", " ").strip()
    text = re.sub(r"\[Note\s*\d+\]", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_geo_key(val: object) -> str:
    """
    Canonicalizes geography labels for deterministic Master Data matching:
    - Lowercases, normalizes '&' -> 'and', strips punctuation
    - Reorders inverted comma titles (e.g. 'Edinburgh, City of' -> 'city of edinburgh')
    """
    text = clean_label(val).lower()
    if "," in text:
        parts = [p.strip() for p in text.split(",", 1)]
        text = f"{parts[1]} {parts[0]}"
    text = text.replace("&", "and")
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def resolve_geography_codes(
    df: pd.DataFrame, source_col: str, dim_la: pd.DataFrame, context_label: str
) -> pd.DataFrame:
    """
    Joins canonical GSS geography_code via normalized keys and logs any
    unmatched non-footnote rows so reference-data drift never fails silently.
    """
    working = df.copy()
    working["_geo_key"] = working[source_col].apply(normalize_geo_key)

    lookup = dim_la[["geography_code", "geography_name", "geography_type"]].copy()
    lookup["_geo_key"] = lookup["geography_name"].apply(normalize_geo_key)

    merged = working.merge(
        lookup[["_geo_key", "geography_code", "geography_name", "geography_type"]],
        on="_geo_key",
        how="left",
        suffixes=("_raw", ""),
    )

    # Flag any unexpected unmatched geography labels (excluding blank/footnote rows)
    raw_col = f"{source_col}_raw" if f"{source_col}_raw" in merged.columns else source_col
    unmatched = merged[
        merged["geography_code"].isna()
        & (merged["_geo_key"] != "")
        & (~merged["_geo_key"].str.startswith(("note", "source", "total", "all", "z ", "v ")))
    ][raw_col].unique()

    if len(unmatched) > 0:
        print(f"[GOVERNANCE WARNING] Unmatched geographies in {context_label}: {list(unmatched)}")

    matched = merged[merged["geography_code"].notna()].drop(columns=["_geo_key"], errors="ignore")
    if f"{source_col}_raw" in matched.columns:
        matched = matched.drop(columns=[f"{source_col}_raw"])
    return matched


def build_dim_local_authority() -> pd.DataFrame:
    df = pd.read_csv(SHS_LEGACY_CSV, usecols=["GeographyCode", "GeographyName", "GeographyType"])
    dim = (
        df[df["GeographyType"].isin(["Council Areas", "Country"])]
        .drop_duplicates()
        .rename(
            columns={
                "GeographyCode": "geography_code",
                "GeographyName": "geography_name",
                "GeographyType": "geography_type",
            }
        )
        .sort_values(["geography_type", "geography_name"])
        .reset_index(drop=True)
    )
    dim["geography_name_clean"] = dim["geography_name"].apply(clean_label)
    dim.to_csv(SILVER_DIR / "dim_local_authority.csv", index=False)
    print(f"Saved dim_local_authority.csv ({len(dim)} rows)")
    return dim


def extract_ownership_2025(dim_la: pd.DataFrame) -> None:
    raw = pd.read_excel(OWNERSHIP_XLSX, sheet_name="Table 12a", header=None)
    # Locate the header row dynamically where first cell == 'Local Authority'
    header_idx = raw[raw[0].astype(str).str.strip() == "Local Authority"].index[0]
    df = raw.iloc[header_idx + 1 :].copy()
    df.columns = [clean_label(c) for c in raw.iloc[header_idx]]

    df = df.rename(
        columns={
            "Local Authority": "geography_name",
            "Number of Assets": "asset_count",
            "Number of Groups": "group_count",
            "Area of Assets (hectares)": "area_hectares",
            "Percentage of Land Area in Community Ownership": "pct_land_area",
        }
    )

    df = resolve_geography_codes(df, "geography_name", dim_la, "Ownership Table 12a")

    # Track negligible percentage flag [v] before numeric conversion
    df["is_negligible_pct"] = df["pct_land_area"].astype(str).str.contains(r"\[v\]", regex=True)
    for col in ["asset_count", "group_count", "area_hectares", "pct_land_area"]:
        df[col] = pd.to_numeric(
            df[col].astype(str).str.replace(r"\[.*?\]", "", regex=True).str.strip(),
            errors="coerce",
        )

    out_cols = [
        "geography_code",
        "geography_name",
        "geography_type",
        "asset_count",
        "group_count",
        "area_hectares",
        "pct_land_area",
        "is_negligible_pct",
    ]
    df = df[out_cols]
    df.to_csv(SILVER_DIR / "silver_ownership_2025_council.csv", index=False)
    print(f"Saved silver_ownership_2025_council.csv ({len(df)} rows)")


def parse_shs_sheet(excel: pd.ExcelFile, sheet_name: str, dim_la: pd.DataFrame) -> pd.DataFrame:
    raw = pd.read_excel(excel, sheet_name=sheet_name, header=None)
    table_title = clean_label(raw.iloc[0, 0])

    # Find row where first column equals 'council'
    council_rows = raw[raw[0].astype(str).str.strip().str.lower() == "council"].index
    if len(council_rows) == 0:
        return pd.DataFrame()

    header_idx = council_rows[0]
    headers = [clean_label(c) for c in raw.iloc[header_idx]]
    df = raw.iloc[header_idx + 1 :].copy()
    df.columns = headers

    id_cols = [headers[0], headers[1]]  # ['council', 'Rating' / 'Description' / 'Answer' / 'Sex']
    value_cols = [c for c in headers[2:] if c]

    df = resolve_geography_codes(df, id_cols[0], dim_la, f"SHS Sheet {sheet_name}")

    melted = df.melt(
        id_vars=["geography_code", "geography_name", "geography_type", id_cols[1]],
        value_vars=value_cols,
        var_name="breakdown_category",
        value_name="raw_value",
    )

    melted["sheet_id"] = sheet_name
    melted["table_title"] = table_title
    melted["indicator_dimension"] = id_cols[1]
    melted["indicator_item"] = melted[id_cols[1]].apply(clean_label)
    melted["raw_str"] = melted["raw_value"].astype(str).str.strip()
    melted["is_suppressed"] = melted["raw_str"].str.contains(r"\[u\]", case=False, regex=True)
    melted["numeric_value"] = pd.to_numeric(
        melted["raw_str"].str.replace(r"\[.*?\]", "", regex=True).str.strip(),
        errors="coerce",
    )

    out_cols = [
        "sheet_id",
        "table_title",
        "geography_code",
        "geography_name",
        "geography_type",
        "indicator_dimension",
        "indicator_item",
        "breakdown_category",
        "numeric_value",
        "is_suppressed",
        "raw_str",
    ]
    return melted[out_cols]


def extract_shs_2025_domains(dim_la: pd.DataFrame) -> None:
    print("Loading SHS 2025 .ods workbook (this takes ~30-60s)...")
    excel = pd.ExcelFile(SHS_2025_ODS, engine="odf")

    for domain_name, sheet_nums in SHS_DOMAINS:
        frames = []
        for num in sheet_nums:
            sheet_str = str(num)
            if sheet_str in excel.sheet_names:
                parsed = parse_shs_sheet(excel, sheet_str, dim_la)
                if not parsed.empty:
                    frames.append(parsed)
        domain_df = pd.concat(frames, ignore_index=True)
        out_path = SILVER_DIR / f"silver_shs_{domain_name}.csv"
        domain_df.to_csv(out_path, index=False)
        print(f"Saved {out_path.name} ({len(domain_df):,} rows)")


def main() -> None:
    dim_la = build_dim_local_authority()
    extract_ownership_2025(dim_la)
    extract_shs_2025_domains(dim_la)
    print("Silver layer extraction complete.")


if __name__ == "__main__":
    main()
