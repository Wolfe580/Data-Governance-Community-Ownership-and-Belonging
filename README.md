## Governing the Commons: Provenance, Quality & Policy Blind Spots in Scottish Community Ownership and Belonging Data

## Executive Summary
No dataset or archival record is ever a neutral mirror of reality; all recorded information carries implicit biases, both in what it captures and in what it leaves silent. Public datasets are inevitably shaped by the institutions that collect them, the boundaries used to categorize them, and the methods used to maintain them over time. While these structural limitations can be substantially mitigated by explicitly accounting for them — work that the Scottish Government and Scottish Household Survey (SHS) teams already undertake through detailed caveats on missing, suppressed, and undetermined records — new insights often emerge when established data is examined from a different disciplinary vantage point or theoretical framework.

Approaching open government data through the lens of a social and ancient historian, this repository conducts an end-to-end **Data Governance & Stewardship Audit** across two aligned Scottish Government domains: **Community Ownership in Scotland (2025)** and **Community Belonging (Scottish Household Survey)**.

Before cross-referencing these datasets to test a central policy question — **whether local authorities with higher concentrations of community-owned assets exhibit a stronger sense of community belonging** — the underlying records must be systematically governed. By auditing multi-source lineage, reconciling schema and temporal drift between legacy and current releases, and validating geographic and statistical rules, this project demonstrates how rigorous data stewardship safeguards analytical integrity while uncovering questions that standalone reports leave unasked.

> **Project Status:** 🟢 Complete — End-to-End Bronze → Silver → Gold Governance & 8-Domain SQL Audit Pipeline Verified

---
## Context & Methodological Boundaries

### Institutional & Policy Context
For readers outside Scotland, **Community Ownership** refers to land and physical assets (such as village halls, shops, woodlands, renewable energy schemes, and coastal infrastructure) formally owned or leased long-term by local community-controlled bodies. Supported by legislation such as the *Land Reform (Scotland) Acts* and the *Community Empowerment (Scotland) Act 2015*, successive Scottish Governments have promoted community asset transfers to strengthen local resilience, wealth retention, and civic participation.

Traditionally, the two datasets audited in this repository were tracked separately as standalone National Indicators under Scotland’s **National Performance Framework (NPF)**:
* **Community Ownership in Scotland** *(Environment & Forestry Directorate)*: An administrative register tracking the scale, geographic spread, and acquisition pathways of community-owned assets.
* **Scottish Household Survey (SHS) – Neighbourhoods and Communities** *(Communities Analysis Division)*: A large-scale, representative social survey measuring residents' perceptions of local belonging, social trust, and access to shared community spaces.

Because these datasets are produced by separate directorates with distinct methodologies — and because formal NPF indicator reporting is currently paused pending parliamentary review — the two records are rarely examined side by side. Yet recent findings make that intersection timely: the *2025 SHS report* highlights a decline in residents reporting *"welcoming places and opportunities to meet new people"* (53%, down from 56% in 2024), while the *2025 Community Ownership report* emphasizes asset transfers specifically as a mechanism for preserving shared local spaces.

### Known Project Limitations & Analytical Caveats
Consistent with sound data stewardship, this project explicitly documents what its methodology **cannot** prove alongside what it uncovers:
* **Correlation vs. Causation & Confounding Geography:** High rates of community ownership and strong neighbourhood belonging both cluster heavily in remote rural and island authorities (such as *Na h-Eileanan Siar* and *Highland*). Any Local Authority-level correlation may reflect shared structural factors—such as population density, island geography, or demographic stability—rather than a direct causal effect of asset ownership.
* **Ecological Fallacy (Spatial Granularity Mismatch):** While asset locations are recorded down to postcodes, public SHS belonging metrics are aggregated to the **32 Local Authorities** to protect respondent confidentiality (`n < 50` suppression). Joining granular assets to council-level survey averages cannot prove that residents living *immediately next to* a community-owned asset feel a stronger sense of belonging.
* **Temporal & Registration Lags:** Community asset transfers often take years to complete, and social cohesion shifts slowly. Furthermore, because the ownership dataset relies on voluntary reporting from seven external bodies rather than a mandatory statutory register, unrecorded legacy assets—particularly in urban areas—may skew regional comparisons.

---

## Core Governance Objectives
1. **Lineage & Source Provenance:** Trace how the *Community Ownership 2025* register aggregates records from seven distinct external bodies, accounting for documented survivorship bias, unrecorded legacy assets, and left-censored transfer dates (`pre-2000`).
2. **Temporal & Schema Harmonization:** Audit version drift, freshness lags, and category changes between the legacy `data.gov.scot` *Community Belonging* CSV (`2013–2019`) and the *2025 Scottish Household Survey (SHS) Neighbourhoods and Communities* findings.
3. **Standardization & Referential Integrity:** Validate key alignment across Scotland’s 32 Local Authorities, enforce domain rules (`hectares` vs. non-land assets, postcode formatting), and map statistical disclosure suppression thresholds (`n < 50`).
4. **Cross-Domain Synthesis & Policy Blind Spots:** Join the governed datasets at the Local Authority level to examine whether higher levels of community ownership correlate with stronger reported community belonging — and surface structural patterns (such as urban vs. rural disparities or asset concentration) that each report struggles to see in isolation.

---

## Data Inventory & Scope
All source materials are published by the Scottish Government under the Open Government Licence (OGL v3.0):

| Domain | Artifact / File | Granularity | Reference Period | Primary Governance Focus |
| :--- | :--- | :--- | :--- | :--- |
| **Community Ownership** | `Community Ownership in Scotland 2025` (Report & Supporting Tables/Maps) | National & Local Authority | Up to Dec 2025 | Methodology assumptions, exclusion rules, & unrecorded asset caveats |
| **Community Ownership** | Open Data CSVs (`Area of Land`, `Number of Community Groups`, `Number of Assets`) | Local Authority / Asset | Pre-2000 – 2025 | Multi-source lineage, `NULL` vs. `0` handling for non-land assets, & key standardization |
| **Community Belonging** | `community-belonging-shs` (`data.gov.scot` CSV) | Demographic & Local Authority | 2013 – 2019 *(TBC)* | Freshness lag, legacy schema harmonization, & base suppression (`n < 50`) |
| **Community Belonging** | `SHS 2025 Findings: Neighbourhoods and Communities` (Report & Data Tables) | Demographic & Local Authority | 2025 | Schema drift comparison against legacy `data.gov.scot` extract |

---

## Repository Structure
```text
├── README.md                           # Project charter, governance scope & executive findings
├── data/
│   ├── processed/                          # Location for processed raw data
│   ├── rawdata/                            # Unmodified Scottish Government CSVs, Excel tables & PDFs
│   └── reports/                            # Scottish Government Reports
├── docs/
│   ├── 01_provenance_and_lineage.md    # Source criticism, multi-body aggregation & Mermaid lineage map
│   ├── 02_business_glossary.md         # Standardized domain definitions, owners & stewardship rules
│   └── 03_assessment_of_findings       # Cross-dataset findings & recoomendations for future collections
│   └── 04_summary_and_recommendations  # Condensed version of the project findings paired with recommendations on further steps
├── metadata/
│   └── data_dictionary.csv             # Machine-readable schema, regex rules & sensitivity tiers
├── src/
│   ├── quality_checks.sql              # Referential integrity, completeness & suppression assertions
│   └── profile_sources.py              # Automated schema, freshness & cross-dataset validation
│   └── extract_silver_tables.py        # TBD
│   └── run_quality_audit.py            # TBD
│   └── gold_analysis.sql               # TBD
│   └── run_gold_analysis.py            # TBD
│   └── generate_data_dictionary.py     # TBD
└── outputs/
    └── source_profile.md               # TBD
    └── governance_scorecard.md         # Summary of audit pass/fail metrics & remediation log
    └── gold_analytical_findings        # TBD

```

---

## Planned Audit Deliverables
- [ ] **Phase 1 — Source Profiling:** Confirm exact date coverage and column schemas across all raw CSV/Excel files.
- [ ] **Phase 2 — Metadata & Lineage:** Publish `data_dictionary.csv`, `02_business_glossary.md`, and the end-to-end Mermaid lineage diagram in `01_provenance_and_lineage.md`.
- [ ] **Phase 3 — Automated Quality Checks:** Run SQL/Python assertions verifying Local Authority key alignment, statistical suppression flags, and metadata freshness.
- [ ] **Phase 4 — Executive Scorecard & Policy Brief:** Populate the final findings summary at the top of this README and publish `03_policy_blind_spots.md`.

## Executive Audit & Analytical Summary

### 1. Data Quality & Sample Coverage Scorecard (`src/quality_checks.sql`)
Automated DuckDB SQL assertions executed across **78,040 SHS 2025 cells** and **33 ownership geographies** (`32 Councils + Scotland`):
* **100% Structural Integrity (`PASS`):** Zero orphaned GSS `geography_code` keys (`RI-01`, `RI-02`), zero domain bound violations (`DM-01`–`DM-03`), and zero unparsed nulls in non-suppressed records (`CM-01`) after remediating an inverted naming mismatch (`"Edinburgh, City of"` → `S12000036`).
* **Open Data Portal Staleness (`WARN`):** Verified a **6-year lag** on `data.gov.scot` Community Belonging (`2019` vs. `2025`) and a **1-year lag + historical baseline drift** on `data.gov.scot` Community Ownership (`2024` vs. `2025`).
* **Sample Floor & Subgroup Redactions (`[u]`):** Auditing unweighted `Base` rows confirms SHS 2025 surveys **9,720 random adults (`0.2122%` of Scotland's ~4.58M `16+` population)** with a **220–250 respondent floor** in 25 of 32 councils—driving **39.0%** `[u]` suppression in *Community Belonging* (redacting `SIMD Quintile 1` in `27/32` councils, `Age 25–34` in `27/32`, and `Private Rented` in `29/32`) alongside an anomalous **11.8%** `"Don't know"` non-response rate in *Angus*.

### 2. Comprehensive 8-Domain Synthesis Findings (`src/gold_analysis.sql`)
* **Rural Confounding vs. Mainland Plateau:** Nationally, community asset count correlates moderately with "very strong" belonging (**Spearman ρ = 0.558, p = 0.0009**), rising from **31.8%** (Q1) to **46.3%** (Q4). However, **excluding the six Highlands & Islands councils removes statistical significance (ρ = 0.285, p = 0.158)**, with mainland regions sharing an overlapping belonging plateau (**33.2%–34.0%**).
* **Grouped Domain Bundles & Composite Moderation (`R² = 0.820`):** Environmental stressors (`Neighbourhood Problems`, **β = -0.729, p < 0.0001**) and the **Composite Social Capital Index** (*Mutual Aid + Civic Action + Welcoming Places + Safety*, **β = +0.270, p = 0.0189**) explain **77.0%** of belonging variance on their own, whereas community asset ownership alone explains **16.8%** (`R² = 0.168`) and adds just **+1.2 percentage points (`ΔR² = +0.012`)** incrementally. A significant negative moderation term (**`Asset Ownership × Neighbourhood Problems: β = -0.497, p = 0.0131`**) shows community assets only coincide with high belonging where everyday local disorder is already low.
* **Persistent Tenure & Generational Divides:** Even in Q4 high-ownership councils, social renters lag owner-occupiers by **-19.0 percentage points** (`26.6%` vs. `50.1%`), while young adults (`25–34`) trail older adults (`75+`) by **-24.6 to -31.2 pp** where reported.

---

## Completed Repository Deliverables
* **Governance & Analytical Documentation (`docs/`):**
  * [`docs/01_provenance_and_lineage.md`](docs/01_provenance_and_lineage.md) — Upstream provenance, historical source criticism, schema drift analysis, and Mermaid lineage architecture
  * [`docs/02_business_glossary.md`](docs/02_business_glossary.md) — Canonical domain definitions, Data Owner accountability, GSS standards, and `[u]`/`[v]` stewardship rules
  * [`docs/03_assessment_of_findings.md`](docs/03_assessment_of_findings.md) — In-depth statistical breakdown across all 8 SHS domains, domain bundles, composite moderation regression, regional overlap, and 32-council equity gaps
  * [`docs/04_executive_summary_and_recommendations.md`](docs/04_executive_summary_and_recommendations.md) — Executive summary, governance risk register (`GR-01`–`GR-05`), and actionable open-data recommendations
* **Metadata & Automated Audit Outputs (`metadata/` & `outputs/`):**
  * [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) — Programmatically harvested schema catalog across all 11 Silver and Gold tables
  * [`outputs/source_profile.md`](outputs/source_profile.md) — Read-only structural inventory of raw Bronze sources
  * [`outputs/governance_scorecard.md`](outputs/governance_scorecard.md) — Automated DuckDB SQL validation scorecard and subgroup suppression audit
  * [`outputs/gold_analytical_findings.md`](outputs/gold_analytical_findings.md) — Complete statistical output tables, sample coverage audit, and 32 Local Authority master matrix
* **Reproducible Python & DuckDB SQL Pipeline (`src/`):**
  * [`src/profile_sources.py`](src/profile_sources.py) → [`src/extract_silver_tables.py`](src/extract_silver_tables.py) → [`src/quality_checks.sql`](src/quality_checks.sql) / [`src/run_quality_audit.py`](src/run_quality_audit.py) → [`src/gold_analysis.sql`](src/gold_analysis.sql) / [`src/run_gold_analysis.py`](src/run_gold_analysis.py) → [`src/generate_data_dictionary.py`](src/generate_data_dictionary.py)