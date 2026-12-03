# 04. Executive Summary & Data Governance Recommendations

## 1. Executive Summary
This governance and analytical audit evaluated whether Scottish Government open datasets support evaluating the impact of **Community Ownership (2025)** on **Community Belonging and Neighbourhood Cohesion (SHS 2025)** across Scotland's **32 Local Authorities**.

* **Data Readiness & Pipeline Integrity:** Automated DuckDB SQL quality assertions (`src/quality_checks.sql`) confirmed **100% referential integrity (`RI-01`, `RI-02`)**, **domain validity (`DM-01`–`DM-03`)**, and **completeness (`CM-01`)** across **78,040 SHS 2025 cells** and **33 ownership geographies** once reference-data normalization resolved an inverted naming mismatch (`"Edinburgh, City of"` → `S12000036`).
* **Substantive Analytical Conclusion:** Community asset ownership correlates positively with belonging nationally (**Spearman ρ = 0.558, p = 0.0009**), but **becomes statistically non-significant once the six Highlands & Islands councils are excluded (ρ = 0.285, p = 0.158)**. Across all eight SHS domains, multivariate modeling (**R² = 0.820**, Adjusted **R² = 0.785**) shows that **neighbourhood problems (`β = -0.729, p < 0.0001`)** and **composite social capital (`β = +0.270, p = 0.0189`)** explain **77.0%** of belonging variance on their own, while community asset ownership adds just **+1.2 percentage points (`ΔR² = +0.012`)** and interacts negatively with local disorder (**`β = -0.497, p = 0.0131`**). Furthermore, even in top-quartile ownership councils (`Q4`), social renters lag owner-occupiers by **-19.0 percentage points** (`26.6%` vs. `50.1%`).
**Governance Conclusion:** Publicly released tables currently **cannot verify hyper-local causal effects** around urban community assets or measure outcomes for deprived (`SIMD Quintile 1`) and private-rented subgroups in high-ownership authorities due to spatial aggregation, portal staleness, and widespread `[u]` disclosure redactions.

---

## 2. Summary of Governance & Open Data Risks

| ID | Governance Dimension | Observed Defect / Risk | Analytical & Policy Impact |
| :--- | :--- | :--- | :--- |
| **GR-01** | **Timeliness & Portal Drift** | `data.gov.scot` CSVs lag departmental releases by **6 years** for SHS Belonging (`2019` vs. `2025`) and **1 year** for Ownership (`2024` vs. `2025`), while back-dated legacy transfers shifted the `2000` baseline (`84` → `88` assets). | Analysts querying open-data portal APIs draw policy conclusions from pre-COVID survey waves and unrevised historical counts. |
| **GR-02** | **Master Data / Key Inconsistency** | Departmental 2025 `.xlsx` and `.ods` releases omit canonical GSS `GeographyCode`s (`S12000005`–`S12000050`) and use inconsistent text labels (`"Edinburgh, City of"` vs. `"City of Edinburgh"`). | Naive string joins silently drop Scotland’s capital city from cross-domain models unless normalized key matching is enforced. |
| **GR-03** | **Sample Floor & Disclosure Redactions (`[u]`)** | Based on **9,720 adults (`0.212%` of Scotland's `16+` population)** with a **220–250 respondent floor** in 25/32 councils, **39.0%** of *Community Belonging* cells are suppressed (`[u]`), redacting `SIMD Quintile 1` (`27/32`), `Age 25–34` (`27/32`), and `Private Rented` (`29/32`), alongside an **11.8%** `"Don't know"` non-response spike in *Angus*. | Prevents evaluating whether community asset ownership reaches low-income, young-adult, or private-rented residents in high-ownership authorities. |
| **GR-04** | **Spatial Granularity Mismatch** | Community assets are geocoded to postcodes, whereas public SHS tables aggregate to **32 Local Authorities**. | Masks hyper-local neighbourhood effects in large urban councils (`Glasgow`, `Edinburgh`, `Fife`) and creates ecological fallacy risks. |
| **GR-05** | **Unquantified Urban Under-Reporting** | Voluntary compilation across 7 external bodies under-captures legacy or unsubsidized urban community halls and civic spaces. | Skews urban vs. rural comparisons and understates civic infrastructure in post-industrial towns. |

---

## 3. Actionable Recommendations for Open Data Publishers

1. **Synchronize `data.gov.scot` Publishing Pipelines (`Addresses GR-01`):**
   * Automate flat-file CSV/Parquet exports directly from departmental statistical production workflows so open-data portal APIs update simultaneously with annual `.xlsx` and `.ods` publications, accompanied by a machine-readable revision log when historical asset baselines are back-dated.
2. **Mandate Canonical GSS `GeographyCode` Columns (`Addresses GR-02`):**
   * Require all Scottish Government statistical tables across directorates to embed standard 9-character GSS identifiers (`S12000005`–`S12000050`) alongside display labels, eliminating brittle string-matching joins.
3. **Publish Multi-Year Rolling Pooled Subgroup Tables (`Addresses GR-03`):**
   * To reduce `[u]` suppression in smaller and rural Local Authorities (`n < 50`), publish rolling 3-year pooled SHS cross-tabulations (e.g., `2023–2025`) for priority equity dimensions (`SIMD Quintile 1`, `Private Rented`, `Disabled`, and `Minority Ethnic Groups`).
4. **Enable Controlled Data-Zone Linkage in Safe Havens (`Addresses GR-04`):**
   * Provide accredited researchers via **Research Data Scotland / Scottish Safe Haven** with a pseudonymized, pre-linked dataset joining geocoded community asset proximity buffers (`500m / 1km`) to respondent-level SHS microdata—enabling rigorous causal evaluation without compromising individual confidentiality.

---

## 4. Completed Repository Deliverables & Audit Trail

* **Governance & Analytical Documentation (`docs/`):**
  * [`01_provenance_and_lineage.md`](01_provenance_and_lineage.md) — Upstream provenance, historical source criticism, schema drift analysis, and Mermaid lineage architecture
  * [`02_business_glossary.md`](02_business_glossary.md) — Canonical domain definitions, Data Owner accountability, GSS standards, and `[u]`/`[v]` stewardship rules
  * [`03_assessment_of_findings.md`](03_assessment_of_findings.md) — In-depth statistical breakdown across ownership quartiles, null-hypothesis sensitivity tests, regional overlap, counter-hypothesis outliers, competing environmental drivers, and socio-economic equity gaps
  * [`04_executive_summary_and_recommendations.md`](04_executive_summary_and_recommendations.md) — Executive summary, governance risk register, and actionable open-data recommendations
* **Metadata & Automated Audit Outputs (`metadata/` & `outputs/`):**
  * [`../metadata/data_dictionary.csv`](../metadata/data_dictionary.csv) — Programmatically harvested schema catalog across all 11 Silver and Gold tables
  * [`../outputs/source_profile.md`](../outputs/source_profile.md) — Read-only structural inventory of raw Bronze sources
  * [`../outputs/governance_scorecard.md`](../outputs/governance_scorecard.md) — Automated DuckDB SQL validation scorecard and subgroup suppression audit
  * [`../outputs/gold_analytical_findings.md`](../outputs/gold_analytical_findings.md) — Raw statistical output tables and 32 Local Authority master matrix
* **Reproducible Python & DuckDB SQL Pipeline (`src/`):**
  * [`../src/profile_sources.py`](../src/profile_sources.py) — Bronze-layer read-only source discovery (`pandas`, `openpyxl`, `odfpy`)
  * [`../src/extract_silver_tables.py`](../src/extract_silver_tables.py) — Bronze-to-Silver transformation with deterministic GSS geography key normalization and domain partitioning
  * [`../src/quality_checks.sql`](../src/quality_checks.sql) & [`../src/run_quality_audit.py`](../src/run_quality_audit.py) — Automated SQL data quality rule engine and scorecard generator
  * [`../src/gold_analysis.sql`](../src/gold_analysis.sql) & [`../src/run_gold_analysis.py`](../src/run_gold_analysis.py) — Cross-domain SQL views and `scipy` statistical hypothesis/overlap testing
  * [`../src/generate_data_dictionary.py`](../src/generate_data_dictionary.py) — Automated metadata harvester via DuckDB `DESCRIBE`
