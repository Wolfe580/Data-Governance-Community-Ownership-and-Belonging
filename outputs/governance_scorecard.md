# Data Governance & Quality Audit Scorecard
Automated SQL validation executed via DuckDB against Silver layer datasets.

## 1. Governance Rule Execution Summary
| rule_id | dimension | rule_description | records_checked | failed_records | status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RI-01 | Referential Integrity | Ownership 2025 covers all 33 canonical geographies (32 Councils + Scotland) | 33 | 0.0 | PASS |
| RI-02 | Referential Integrity | Zero orphaned geography_code keys in SHS 2025 Silver tables | 75675 | 0.0 | PASS |
| DM-01 | Domain Validity | Asset count >= Community Group count in every Local Authority | 33 | 0.0 | PASS |
| DM-02 | Domain Validity | Percentage of community-owned land area falls within valid bounds (0% to 100%) | 33 | 0.0 | PASS |
| DM-03 | Domain Validity | SHS 2025 survey proportions fall within [0, 1] (excluding Base sample counts) | 42263 | 0.0 | PASS |
| CM-01 | Completeness | Zero unparsed/unexplained NULLs in non-suppressed SHS 2025 cells | 75675 | 0.0 | PASS |
| TM-01 | Timeliness & Freshness | data.gov.scot Belonging CSV aligns with latest 2025 departmental release | 1 | 1.0 | WARN (Lag: 6 yrs) |
| TM-02 | Timeliness & Freshness | data.gov.scot Ownership CSV aligns with latest 2025 departmental release | 1 | 1.0 | WARN (Lag: 1 yrs) |

## 2. Statistical Disclosure Suppression (`[u]`) by SHS Domain
Quantifies the share of sub-population cells suppressed due to small unweighted bases:

| domain | total_cells | suppressed_cells | suppression_pct |
| :--- | :--- | :--- | :--- |
| 03_community_belonging | 7680 | 2995.0 | 39.0 |
| 04_mutual_aid | 4320 | 1648.0 | 38.15 |
| 02_neighbourhood_strengths | 12320 | 4320.0 | 35.06 |
| 01_neighbourhood_rating | 16576 | 5502.0 | 33.19 |
| 05_neighbourhood_problems | 13056 | 3674.0 | 28.14 |
| 08_loneliness | 6080 | 1180.0 | 19.41 |
| 06_perceived_safety | 9499 | 1803.0 | 18.98 |
| 07_social_contact | 6144 | 835.0 | 13.59 |

## 3. Top 10 Local Authorities by Subgroup Suppression Rate
Highlights councils where small sample sizes most heavily restrict subgroup equity analysis:

| geography_code | geography_name | total_cells | suppressed_cells | suppression_pct |
| :--- | :--- | :--- | :--- | :--- |
| S12000021 | North Ayrshire | 2365 | 902.0 | 38.14 |
| S12000018 | Inverclyde | 2365 | 865.0 | 36.58 |
| S12000048 | Perth and Kinross | 2365 | 856.0 | 36.19 |
| S12000042 | Dundee City | 2365 | 854.0 | 36.11 |
| S12000011 | East Renfrewshire | 2365 | 850.0 | 35.94 |
| S12000014 | Falkirk | 2365 | 850.0 | 35.94 |
| S12000028 | South Ayrshire | 2365 | 839.0 | 35.48 |
| S12000019 | Midlothian | 2365 | 817.0 | 34.55 |
| S12000040 | West Lothian | 2365 | 814.0 | 34.42 |
| S12000005 | Clackmannanshire | 2365 | 799.0 | 33.78 |
