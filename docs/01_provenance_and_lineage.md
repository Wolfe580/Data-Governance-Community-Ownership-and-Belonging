# 01. Data Provenance, Source Criticism & End-to-End Lineage

## 1. Purpose & Historical Source-Criticism Approach
In historical scholarship, reconstructing a society actually lived requires interrogating the institutions that produces the surviving record. Sound data governance applies that same discipline before datasets are integrated, establishing a transparent chain of custody and clear structural boundaries across releases.

This document maps the **end-to-end data lineage** across two Scottish Government domains — **Community Ownership in Scotland (2025)** and the **Scottish Household Survey (SHS) 2025: Neighbourhoods and Communities** — documenting upstream collection mechanisms, transformations, schema drift, and structural blind spots prior to cross-domain analysis.

---

## 2. End-to-End Lineage Architecture

```mermaid
flowchart TD
    subgraph Upstream["1. Upstream Collection (External & Departmental)"]
        A1["7 External Funding & Membership Bodies<br/>(HIE, National Lottery, CLS, DTAS, etc.)"]
        A2["Registers of Scotland &<br/>Public Omission Submissions"]
        A3["Scottish Household Survey (SHS)<br/>Annual Representative Sample (~9,720 adults)"]
    end

    subgraph Bronze["2. Bronze Layer: Raw Publications (data/rawdata/)"]
        B1["Community Ownership 2025 Tables (.xlsx)<br/>(2000–2025 | 32 Local Authorities)"]
        B2["data.gov.scot Ownership CSVs (3 files)<br/>(2000–2024 | National Level Only)"]
        B3["SHS 2025 Neighbourhoods & Communities (.ods)<br/>(Sheets 1–47 | 8 Thematic Domains)"]
        B4["data.gov.scot Legacy Belonging CSV<br/>(2013–2019 | 43,611 rows | GSS Coded)"]
    end

    subgraph Silver["3. Silver Layer: Domain-Partitioned Tables (data/processed/)"]
        S1["dim_local_authority.csv<br/>(Canonical 32 Council GSS Master Key)"]
        S2["silver_ownership_2025_council.csv<br/>(Cleaned Table 12a + Historical Audit)"]
        S3["8 Thematic SHS 2025 Tables<br/>(01_rating through 08_loneliness + [u] flags)"]
    end

    subgraph Gold["4. Gold Layer: DuckDB Audit & Equity Analysis"]
        G1["Automated Data Quality & Freshness Checks<br/>(quality_checks.sql)"]
        G2["Cross-Domain Synthesis Views<br/>(Ownership vs. Cohesion & Subgroup Gaps)"]
    end

    A1 & A2 --> B1
    A1 & A2 --> B2
    A3 --> B3
    A3 --> B4

    B4 -->|Extract GSS Codes| S1
    B1 & S1 -->|Strip Banners & Join Keys| S2
    B3 & S1 -->|Partition by Theme & Flag [u]| S3

    S2 & S3 --> G1
    S2 & S3 --> G2
```

---

## 3. Domain 1: Community Ownership in Scotland (2025)
* **Data Controller / Steward:** Scottish Government — Rural & Environmental Science and Analytical Services (RESAS) / Environment & Forestry Directorate.
* **Primary Artifacts:** `Community+Ownership+in+Scotland+2025+-+Tables.xlsx` (published Nov 2026) and three `data.gov.scot` CSV extracts (`area-of-land`, `number-of-community-groups`, `number-of-land-parcel-assets`).

### Upstream Provenance & Methodological Caveats
1. **No Statutory Central Register:** Unlike land title deeds, Scotland has no single mandatory register of "community-owned" assets. Analysts compile the dataset annually by reconciling records from **seven external bodies** (including Highlands and Islands Enterprise, the National Lottery Community Fund, Community Land Scotland, and Development Trusts Association Scotland), cross-checking against Registers of Scotland, and incorporating voluntary public submissions.
2. **Survivorship & Urban Under-Reporting Bias:** Because records heavily reflect grant-funded acquisitions and rural land buyouts, legacy community halls or urban assets acquired without public subsidy are systematically undercounted—producing an openly acknowledged, unquantifiable underestimate.
3. **Left-Censored Time Series (`2000` Baseline):** All assets transferred prior to 2000 are bucketed into the year `2000` (`88` assets, `74` groups, `51,971.85` ha), preventing longitudinal analysis of pre-devolution community ownership.
4. **Retrospective Baseline Drift:** Comparing the `data.gov.scot` CSVs (ending 2024) against the 2025 Excel release reveals that historical counts for the year `2000` shifted upward (from `84` to `88` assets; `71` to `74` groups) as newly discovered legacy transfers were back-dated.
5. **Non-Land Asset Nulls:** Assets such as community-owned ferries, pontoons, and salmon fishing rights lack land area measurements (`[z]` / `NULL`), meaning `Area (hectares)` measures terrestrial footprint rather than total asset count.

---

## 4. Domain 2: Community Belonging & Neighbourhood Cohesion (SHS 2025)
* **Data Controller / Steward:** Scottish Government — Communities Analysis Division (Scottish Household Survey Team).
* **Primary Artifacts:** `Community-Belonging-SHS+2025+Neighbourhoods+and+Communities.ods` (published Oct 2026) and `Community-belonging-SHS.csv` (`data.gov.scot`).

### Upstream Provenance & Methodological Caveats
1. **Open Data Portal Staleness (`2019` vs. `2025`):** While `Community-belonging-SHS.csv` on `data.gov.scot` carries a 2026 metadata timestamp, its actual survey observations terminate in **`2019`**. Current `2025` Local Authority figures exist only in the 51-sheet `.ods` release.
2. **COVID-19 Methodological Break (`2020–2021`):** As documented on the `.ods` `Cover` tab, 2020 and 2021 survey waves shifted from in-home face-to-face interviews to telephone/video modes during the pandemic, making those years non-comparable with pre-2020 and 2022–2025 series.
3. **Schema & Encoding Drift:**
   * **Units:** Legacy CSV stores whole percentages (`33.9`); the 2025 `.ods` stores decimal proportions (`0.339`).
   * **Demographic Categories:** Legacy CSV records binary `Gender` (`Male`, `Female`), whereas 2025 tables report `Sex` including `Prefer not to say` alongside expanded ethnicity and disability categories.
   * **Geographic Keys:** Legacy CSV provides GSS `GeographyCode` (`S12000005`–`S12000050`), while the 2025 `.ods` identifies councils strictly by text label (`council`), requiring a canonical lookup dimension to prevent join failures (e.g., `Na h-Eileanan Siar` vs. `Western Isles`).
4. **Statistical Disclosure Suppression (`[u]`) & Subgroup Blind Spots:** Cells with small unweighted respondent bases are suppressed (`[u]`) to protect privacy and prevent unreliable estimates. Crucially, while **Sheets `1`–`47`** cross-tabulate each cohesion theme against single demographic dimensions (e.g., disability, tenure, SIMD deprivation, sex) at the council level, **intersectionality at the Local Authority level is doubly constrained**:
   * Multi-variable intersections (e.g., *disabled women living in deprived areas within a specific high-ownership council*) are not pre-tabulated in public tables due to small sub-sample sizes (`n < 50`).
   * Even single-dimension subgroup slices in smaller councils frequently trigger `[u]` suppression—creating an analytical blind spot where aggregate council satisfaction may mask localized estrangement among marginalized groups.

---

## 5. Ingestion & Transformation Rules (Bronze → Silver)
To preserve raw source immutability while organizing outputs into intuitive, domain-specific analytical tables:
1. **Master Geography Dimension (`dim_local_authority.csv`):** Extract unique `(GeographyCode, GeographyName)` pairs from `Community-belonging-SHS.csv` where `GeographyType IN ('Council Areas', 'Country')` to serve as the authoritative foreign key reference.
2. **Ownership Extraction (`silver_ownership_2025_council.csv`):** Parse `Table 12a`, skip the 3 accessibility banner rows, strip footnote markers (`[Note 1]`, `[v]`), cast numeric metrics, and map `Local Authority` names to `GeographyCode`.
3. **Domain-Partitioned SHS 2025 Tables (`silver_shs_01_*.csv` – `silver_shs_08_*.csv`):** Route worksheets `1`–`47` into eight thematic CSVs aligned with the SHS questionnaire modules (*Neighbourhood Rating*, *Strengths*, *Community Belonging*, *Mutual Aid*, *Problems*, *Safety*, *Social Contact*, and *Loneliness*). Each table preserves sheet provenance, survey statement/response, demographic breakdown slice, decimal value, and an explicit boolean `is_suppressed` flag whenever `[u]` is encountered.
