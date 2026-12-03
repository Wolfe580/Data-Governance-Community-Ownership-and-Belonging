# 02. Enterprise Business Glossary & Stewardship Rules

## 1. Purpose
In the event that cross-domain analysis fails, it is often because of **semantic ambiguity**. This is when two departments or analysts use similar words (*"community"*, *"ownership"*, *"missing"*) to mean structurally different things. This glossary establishes canonical definitions, authoritative Data Owners, and usage rules across the **Community Ownership** and **Scottish Household Survey (SHS)** domains.

---

## 2. Data Governance Roles & Stewardship Accountability

| Role | Assigned Entity / Artifact | Governance Responsibility |
| :--- | :--- | :--- |
| **Upstream Data Controller (Ownership)** | Scottish Government — Environment & Forestry Directorate (RESAS) | Compiles annual community asset records from 7 external bodies, applies inclusion/exclusion criteria, and publishes under OGL v3.0. |
| **Upstream Data Controller (Cohesion)** | Scottish Government — Communities Analysis Division (SHS Team) | Designs representative household sampling, applies Statistical Disclosure Control (`[u]`), and publishes annual SHS tables. |
| **Domain Data Steward (Repository)** | M Kerr (Project Author) | Maintains canonical GSS geography mappings, enforces automated SQL quality gates, documents lineage caveats, and prevents analytical misuse. |
| **Authoritative Reference Standard** | Office for National Statistics (ONS) / Scottish Government GSS Codes | Standard 9-character geographic identifiers (`S12000005`–`S12000050`) governing all cross-domain table joins. |

---

## 3. Canonical Domain Definitions

### Community-Owned Asset (`asset_count`)
* **Definition:** Land or physical built infrastructure (such as village halls, community shops, woodlands, renewable energy installations, piers, or housing plots) owned outright or held on a long-term lease (typically ≥ 25 years) by an eligible, geographically defined community-controlled organisation.
* **Stewardship Rule:** Must **not** be treated as a complete census of all civic spaces in Scotland. Assets acquired without public grant funding or outside the 7 reporting bodies—particularly in urban areas—may be unrecorded.

### Community-Owning Group (`group_count`)
* **Definition:** An incorporated, community-led body (such as a Development Trust, Community Interest Company, or Scottish Charitable Incorporated Organisation) holding legal title or qualifying lease to at least one community asset.
* **Stewardship Rule:** One group may own multiple distinct land parcels or buildings (`asset_count >= group_count` is enforced as quality rule `DM-01`).

### Terrestrial Asset Area (`area_hectares` & `pct_land_area`)
* **Definition:** The physical land footprint of community-owned assets measured in hectares (`1 ha = 10,000 m²`) and expressed as a share of total Local Authority land area.
* **Stewardship Rule:** Non-terrestrial assets (e.g., community-owned ferries, pontoons, or fishing rights) legitimately have `NULL` land area. Analysts must not impute `0` hectares for non-land assets, and must recognise that two authorities (*Na h-Eileanan Siar* and *Highland*) account for over 92% of total Scottish community-owned acreage.

### Community Belonging (`belonging_very_strongly` / `belonging_combined_strong`)
* **Definition:** Self-reported strength of attachment measured by the Scottish Household Survey question: *"How strongly do you feel you belong to your immediate neighbourhood/community?"* (`Very strongly`, `Fairly strongly`, `Not very strongly`, `Not at all strongly`, `Don't know`).
* **Stewardship Rule:** Council-level percentages reflect weighted adult population estimates (`16+`). Because responses are aggregated to Local Authorities, council-level averages **must not** be used to infer individual-level attitudes or street-level proximity effects (**Ecological Fallacy**).

### Statistical Disclosure Suppression (`[u]` / `is_suppressed`)
* **Definition:** Official redaction marker applied by Scottish Government statisticians when the unweighted respondent sample size (`Base`) for a Local Authority subgroup falls below reliability and confidentiality thresholds (typically `n < 50`).
* **Stewardship Rule:** Suppressed cells must be stored as `NULL` with `is_suppressed = TRUE`. Analysts must **never** treat `[u]` as `0%` or drop suppressed rows silently when reporting subgroup coverage.

### Negligible Value Marker (`[v]` / `is_negligible_pct`)
* **Definition:** Official indicator in *Community Ownership Table 12a* denoting that community-owned land area is greater than zero but rounds below the display precision threshold (`< 0.0005%` of council land area).
* **Stewardship Rule:** Retained as a boolean governance flag (`is_negligible_pct = TRUE`) rather than conflated with zero community ownership.

### Scottish Index of Multiple Deprivation (`SIMD Quintiles`)
* **Definition:** Official Scottish Government area-based measure ranking 6,976 small areas (*Data Zones*) across seven domains (income, employment, education, health, access to services, crime, and housing), grouped into five equal 20% bands from **Quintile 1 (20% Most Deprived)** to **Quintile 5 (20% Least Deprived)**.
* **Stewardship Rule:** SIMD measures *area-level* deprivation, not individual household income—not every low-income resident lives in a Quintile 1 Data Zone, and vice versa.
