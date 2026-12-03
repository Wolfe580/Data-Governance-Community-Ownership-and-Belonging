# Gold Layer Synthesis: Community Ownership, Regional Overlap & Subgroup Equity
Cross-domain SQL and statistical synthesis across 32 Scottish Local Authorities.

## 1. Cohesion Averages by Community Ownership Quartile
| ownership_quartile | tier_label | councils_in_tier | asset_count_range | avg_very_strong_belonging_pct | avg_combined_belonging_pct | avg_neighbourhood_good_pct | avg_mutual_aid_pct | avg_never_lonely_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Q1 (Lowest Asset Count) | 8 | 1 - 4 | 32.1 | 75.3 | 93.7 | 5089.9 | nan |
| 2 | Q2 (Lower-Mid) | 8 | 4 - 13 | 35.0 | 80.5 | 93.9 | 5267.6 | nan |
| 3 | Q3 (Upper-Mid) | 8 | 14 - 32 | 36.7 | 79.2 | 95.4 | 7982.3 | nan |
| 4 | Q4 (Highest Asset Count) | 8 | 40 - 246 | 46.3 | 87.1 | 96.4 | 5422.6 | nan |

## 2. Hypothesis & Confounding Sensitivity Tests (Pearson r, Spearman rho & p-Values)
Tests whether the ownership-belonging link holds across all councils, outside Highlands & Islands, and within individual macro-regions:

| sample_scope | pearson_r | pearson_p | spearman_rho | spearman_p | null_hypothesis_verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| All 32 Councils | 0.407 | 0.023 | 0.574 | 0.0007 | Reject Null (p < 0.05) |
| Excluding Highlands & Islands (n=26) | 0.287 | 0.1649 | 0.307 | 0.1355 | Cannot Reject Null (p >= 0.05) |
| Within Region: East Central & Forth Valley (n=7) | 0.59 | 0.1631 | 0.607 | 0.1482 | Cannot Reject Null (p >= 0.05) |
| Within Region: Highlands & Islands (n=6) | -0.487 | 0.3268 | -0.2 | 0.704 | Cannot Reject Null (p >= 0.05) |
| Within Region: North East & Tayside (n=5) | 0.773 | 0.1252 | 0.7 | 0.1881 | Cannot Reject Null (p >= 0.05) |
| Within Region: West Central (Former Strathclyde) (n=11) | -0.561 | 0.0725 | -0.443 | 0.1725 | Cannot Reject Null (p >= 0.05) |

## 3. Macro-Regional Stratification & Cross-Regional Overlap
**Global Kruskal-Wallis Test across all 5 regions:** H = `14.430`, p = `0.0060`

### 3a. Regional Summary
| macro_region | council_count | total_assets | avg_assets_per_council | avg_very_strong_belonging_pct | avg_combined_belonging_pct | avg_mutual_aid_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Highlands & Islands | 6 | 585.0 | 97.5 | 51.4 | 88.2 | 5273.3 |
| South of Scotland (Borders & D&G) | 2 | 116.0 | 58.0 | 40.1 | 84.2 | 5471.9 |
| West Central (Former Strathclyde) | 11 | 103.0 | 9.4 | 34.0 | 77.6 | 6739.5 |
| North East & Tayside | 5 | 68.0 | 13.6 | 33.5 | 77.9 | 5223.2 |
| East Central & Forth Valley | 8 | 106.0 | 13.3 | 33.3 | 79.6 | 5611.7 |

### 3b. Pairwise Cross-Regional Overlap (Mann-Whitney U Test)
Pairs with `p >= 0.05` share statistically overlapping belonging distributions despite differences in community asset ownership:

| region_a | region_b | mean_diff_pp | mann_whitney_p | distributional_overlap |
| :--- | :--- | :--- | :--- | :--- |
| North East & Tayside | West Central (Former Strathclyde) | -0.5 pp | 1.0 | Statistically Indistinguishable (Overlap) |
| East Central & Forth Valley | North East & Tayside | -0.2 pp | 0.8763 | Statistically Indistinguishable (Overlap) |
| East Central & Forth Valley | West Central (Former Strathclyde) | -0.7 pp | 0.659 | Statistically Indistinguishable (Overlap) |
| East Central & Forth Valley | South of Scotland (Borders & D&G) | -6.8 pp | 0.2222 | Statistically Indistinguishable (Overlap) |
| North East & Tayside | South of Scotland (Borders & D&G) | -6.6 pp | 0.1905 | Statistically Indistinguishable (Overlap) |
| South of Scotland (Borders & D&G) | West Central (Former Strathclyde) | +6.1 pp | 0.1538 | Statistically Indistinguishable (Overlap) |
| Highlands & Islands | South of Scotland (Borders & D&G) | +11.3 pp | 0.1429 | Statistically Indistinguishable (Overlap) |
| Highlands & Islands | North East & Tayside | +17.9 pp | 0.0043 | Distinct Regional Divergence (p < 0.05) |
| East Central & Forth Valley | Highlands & Islands | -18.1 pp | 0.0023 | Distinct Regional Divergence (p < 0.05) |
| Highlands & Islands | West Central (Former Strathclyde) | +17.4 pp | 0.0011 | Distinct Regional Divergence (p < 0.05) |

## 4. Inverse & Counter-Hypothesis Cases (Median Split Quadrants)
| geography_name | macro_region | asset_count | very_strong_belonging_pct | combined_belonging_pct | hypothesis_quadrant |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Highland | Highlands & Islands | 246 | 43.0 | 86.3 | Aligned High (High Ownership + High Belonging) |
| Argyll and Bute | Highlands & Islands | 134 | 45.8 | 91.1 | Aligned High (High Ownership + High Belonging) |
| Dumfries and Galloway | South of Scotland (Borders & D&G) | 76 | 38.6 | 84.7 | Aligned High (High Ownership + High Belonging) |
| Na h-Eileanan Siar | Highlands & Islands | 72 | 63.0 | 90.1 | Aligned High (High Ownership + High Belonging) |
| Orkney Islands | Highlands & Islands | 62 | 57.4 | 92.7 | Aligned High (High Ownership + High Belonging) |
| Aberdeenshire | North East & Tayside | 47 | 40.0 | 84.5 | Aligned High (High Ownership + High Belonging) |
| Moray | Highlands & Islands | 41 | 40.8 | 83.6 | Aligned High (High Ownership + High Belonging) |
| Scottish Borders | South of Scotland (Borders & D&G) | 40 | 41.7 | 83.7 | Aligned High (High Ownership + High Belonging) |
| Shetland Islands | Highlands & Islands | 30 | 58.7 | 85.2 | Aligned High (High Ownership + High Belonging) |
| Stirling | East Central & Forth Valley | 26 | 42.7 | 86.5 | Aligned High (High Ownership + High Belonging) |
| South Lanarkshire | West Central (Former Strathclyde) | 15 | 40.5 | 80.6 | Aligned High (High Ownership + High Belonging) |
| East Ayrshire | West Central (Former Strathclyde) | 13 | 29.1 | 82.1 | Aligned Low (Low Ownership + Low Belonging) |
| North Lanarkshire | West Central (Former Strathclyde) | 8 | 35.1 | 76.4 | Aligned Low (Low Ownership + Low Belonging) |
| West Lothian | East Central & Forth Valley | 7 | 32.2 | 78.9 | Aligned Low (Low Ownership + Low Belonging) |
| Midlothian | East Central & Forth Valley | 6 | 34.1 | 84.1 | Aligned Low (Low Ownership + Low Belonging) |
| Clackmannanshire | East Central & Forth Valley | 4 | 28.0 | 70.5 | Aligned Low (Low Ownership + Low Belonging) |
| Aberdeen City | North East & Tayside | 4 | 26.6 | 78.3 | Aligned Low (Low Ownership + Low Belonging) |
| West Dunbartonshire | West Central (Former Strathclyde) | 4 | 30.5 | 70.3 | Aligned Low (Low Ownership + Low Belonging) |
| Renfrewshire | West Central (Former Strathclyde) | 4 | 33.1 | 79.9 | Aligned Low (Low Ownership + Low Belonging) |
| Angus | North East & Tayside | 3 | 34.2 | 68.0 | Aligned Low (Low Ownership + Low Belonging) |
| Falkirk | East Central & Forth Valley | 2 | 30.0 | 77.3 | Aligned Low (Low Ownership + Low Belonging) |
| Dundee City | North East & Tayside | 1 | 29.7 | 68.9 | Aligned Low (Low Ownership + Low Belonging) |
| Perth and Kinross | North East & Tayside | 13 | 37.0 | 89.6 | Inverse A: Low Ownership + High Belonging |
| South Ayrshire | West Central (Former Strathclyde) | 8 | 36.4 | 83.2 | Inverse A: Low Ownership + High Belonging |
| Inverclyde | West Central (Former Strathclyde) | 6 | 47.8 | 79.4 | Inverse A: Low Ownership + High Belonging |
| East Dunbartonshire | West Central (Former Strathclyde) | 2 | 36.8 | 80.5 | Inverse A: Low Ownership + High Belonging |
| East Renfrewshire | West Central (Former Strathclyde) | 1 | 36.0 | 79.3 | Inverse A: Low Ownership + High Belonging |
| Fife | East Central & Forth Valley | 32 | 32.5 | 84.7 | Inverse B: High Ownership + Low Belonging |
| Glasgow City | West Central (Former Strathclyde) | 24 | 21.5 | 64.2 | Inverse B: High Ownership + Low Belonging |
| North Ayrshire | West Central (Former Strathclyde) | 18 | 27.5 | 78.2 | Inverse B: High Ownership + Low Belonging |
| City of Edinburgh | East Central & Forth Valley | 15 | nan | nan | Inverse B: High Ownership + Low Belonging |
| East Lothian | East Central & Forth Valley | 14 | 33.8 | 75.0 | Inverse B: High Ownership + Low Belonging |

## 5. Subgroup Equity & Suppression Audit in Top 5 Ownership Councils
| geography_name | asset_count | subgroup | council_all_very_strong_pct | subgroup_very_strong_pct | gap_vs_council_avg |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Highland | 246 | Disability: Disabled | 43.0 | 34.4% | -8.6 pp |
| Highland | 246 | SIMD Quintile 1 (20% Most Deprived) | 43.0 | [u] Suppressed | Suppressed / Unknown |
| Highland | 246 | Tenure: Private Rented | 43.0 | [u] Suppressed | Suppressed / Unknown |
| Highland | 246 | Tenure: Social Rented | 43.0 | 24.8% | -18.2 pp |
| Argyll and Bute | 134 | Disability: Disabled | 45.8 | 52.0% | 6.2 pp |
| Argyll and Bute | 134 | SIMD Quintile 1 (20% Most Deprived) | 45.8 | [u] Suppressed | Suppressed / Unknown |
| Argyll and Bute | 134 | Tenure: Private Rented | 45.8 | [u] Suppressed | Suppressed / Unknown |
| Argyll and Bute | 134 | Tenure: Social Rented | 45.8 | [u] Suppressed | Suppressed / Unknown |
| Dumfries and Galloway | 76 | Disability: Disabled | 38.6 | 55.5% | 16.9 pp |
| Dumfries and Galloway | 76 | SIMD Quintile 1 (20% Most Deprived) | 38.6 | [u] Suppressed | Suppressed / Unknown |
| Dumfries and Galloway | 76 | Tenure: Private Rented | 38.6 | [u] Suppressed | Suppressed / Unknown |
| Dumfries and Galloway | 76 | Tenure: Social Rented | 38.6 | 23.1% | -15.5 pp |
| Na h-Eileanan Siar | 72 | Disability: Disabled | 62.8 | 68.4% | 5.6 pp |
| Na h-Eileanan Siar | 72 | SIMD Quintile 1 (20% Most Deprived) | 63.0 | [u] Suppressed | Suppressed / Unknown |
| Na h-Eileanan Siar | 72 | Tenure: Private Rented | 63.0 | [u] Suppressed | Suppressed / Unknown |
| Na h-Eileanan Siar | 72 | Tenure: Social Rented | 63.0 | [u] Suppressed | Suppressed / Unknown |
| Orkney Islands | 62 | Disability: Disabled | 57.4 | 55.9% | -1.5 pp |
| Orkney Islands | 62 | SIMD Quintile 1 (20% Most Deprived) | 57.4 | [u] Suppressed | Suppressed / Unknown |
| Orkney Islands | 62 | Tenure: Private Rented | 57.4 | [u] Suppressed | Suppressed / Unknown |
| Orkney Islands | 62 | Tenure: Social Rented | 57.4 | [u] Suppressed | Suppressed / Unknown |

## 6. Full 32 Local Authority Master Table
| geography_code | geography_name | macro_region | asset_count | group_count | area_hectares | pct_land_area | asset_count_quartile | belonging_very_strongly | belonging_combined_strong | neighbourhood_good_pct | avg_mutual_aid_agreement | never_lonely_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S12000017 | Highland | Highlands & Islands | 246 | 138 | 44902.6 | 1.75 | 4 | 0.43 | 0.863 | 0.945 | 74.699 | nan |
| S12000035 | Argyll and Bute | Highlands & Islands | 134 | 66 | 7992.5 | 1.157 | 4 | 0.458 | 0.911 | 0.973 | 48.737 | nan |
| S12000006 | Dumfries and Galloway | South of Scotland (Borders & D&G) | 76 | 44 | 4441.3 | 0.691 | 4 | 0.386 | 0.847 | 0.968 | 56.677 | nan |
| S12000013 | Na h-Eileanan Siar | Highlands & Islands | 72 | 33 | 153681.2 | 50.296 | 4 | 0.63 | 0.901 | 0.979 | 46.757 | nan |
| S12000023 | Orkney Islands | Highlands & Islands | 62 | 17 | 818.1 | 0.826 | 4 | 0.574 | 0.927 | 0.985 | 48.739 | nan |
| S12000034 | Aberdeenshire | North East & Tayside | 47 | 23 | 572.0 | 0.091 | 4 | 0.4 | 0.845 | 0.972 | 58.713 | nan |
| S12000020 | Moray | Highlands & Islands | 41 | 23 | 619.8 | 0.277 | 4 | 0.408 | 0.836 | 0.955 | 46.728 | nan |
| S12000026 | Scottish Borders | South of Scotland (Borders & D&G) | 40 | 27 | 636.6 | 0.135 | 4 | 0.417 | 0.837 | 0.934 | 52.761 | nan |
| S12000047 | Fife | East Central & Forth Valley | 32 | 22 | 86.8 | 0.066 | 3 | 0.325 | 0.847 | 0.946 | 102.701 | nan |
| S12000027 | Shetland Islands | Highlands & Islands | 30 | 13 | 9.9 | 0.007 | 3 | 0.587 | 0.852 | 0.992 | 50.74 | nan |
| S12000030 | Stirling | East Central & Forth Valley | 26 | 18 | 194.8 | 0.089 | 3 | 0.427 | 0.865 | 0.98 | 48.705 | nan |
| S12000049 | Glasgow City | West Central (Former Strathclyde) | 24 | 18 | 8.8 | 0.051 | 3 | 0.215 | 0.642 | 0.91 | 164.62 | nan |
| S12000021 | North Ayrshire | West Central (Former Strathclyde) | 18 | 11 | 70.0 | 0.079 | 3 | 0.275 | 0.782 | 0.924 | 46.626 | nan |
| S12000036 | City of Edinburgh | East Central & Forth Valley | 15 | 15 | 2.7 | 0.01 | 3 | nan | nan | nan | nan | nan |
| S12000029 | South Lanarkshire | West Central (Former Strathclyde) | 15 | 10 | 95.9 | 0.054 | 3 | 0.405 | 0.806 | 0.947 | 94.671 | nan |
| S12000010 | East Lothian | East Central & Forth Valley | 14 | 7 | 51.6 | 0.076 | 3 | 0.338 | 0.75 | 0.979 | 50.699 | nan |
| S12000008 | East Ayrshire | West Central (Former Strathclyde) | 13 | 9 | 31.4 | 0.025 | 2 | 0.291 | 0.821 | 0.936 | 50.645 | nan |
| S12000048 | Perth and Kinross | North East & Tayside | 13 | 10 | 469.6 | 0.089 | 2 | 0.37 | 0.896 | 0.948 | 46.703 | nan |
| S12000050 | North Lanarkshire | West Central (Former Strathclyde) | 8 | 8 | 69.9 | 0.149 | 2 | 0.351 | 0.764 | 0.923 | 88.634 | nan |
| S12000028 | South Ayrshire | West Central (Former Strathclyde) | 8 | 6 | 0.6 | nan | 2 | 0.364 | 0.832 | 0.972 | 44.716 | nan |
| S12000040 | West Lothian | East Central & Forth Valley | 7 | 5 | 20.1 | 0.047 | 2 | 0.322 | 0.789 | 0.898 | 48.653 | nan |
| S12000018 | Inverclyde | West Central (Former Strathclyde) | 6 | 3 | 0.6 | nan | 2 | 0.478 | 0.794 | 0.966 | 48.664 | nan |
| S12000019 | Midlothian | East Central & Forth Valley | 6 | 5 | 0.4 | nan | 2 | 0.341 | 0.841 | 0.956 | 48.729 | nan |
| S12000005 | Clackmannanshire | East Central & Forth Valley | 4 | 4 | 12.3 | 0.077 | 2 | 0.28 | 0.705 | 0.91 | 44.664 | nan |
| S12000033 | Aberdeen City | North East & Tayside | 4 | 4 | 8.4 | 0.045 | 1 | 0.266 | 0.783 | 0.92 | 62.643 | nan |
| S12000039 | West Dunbartonshire | West Central (Former Strathclyde) | 4 | 4 | 4.6 | 0.029 | 1 | 0.305 | 0.703 | 0.892 | 48.677 | nan |
| S12000038 | Renfrewshire | West Central (Former Strathclyde) | 4 | 4 | 8.8 | 0.034 | 1 | 0.331 | 0.799 | 0.96 | 56.678 | nan |
| S12000041 | Angus | North East & Tayside | 3 | 3 | 51.9 | 0.024 | 1 | 0.342 | 0.68 | 0.932 | 46.546 | nan |
| S12000014 | Falkirk | East Central & Forth Valley | 2 | 1 | 3.3 | 0.011 | 1 | 0.3 | 0.773 | 0.927 | 48.671 | nan |
| S12000045 | East Dunbartonshire | West Central (Former Strathclyde) | 2 | 2 | 16.1 | 0.092 | 1 | 0.368 | 0.805 | 0.988 | 50.693 | nan |
| S12000042 | Dundee City | North East & Tayside | 1 | 1 | 0.2 | nan | 1 | 0.297 | 0.689 | 0.886 | 46.557 | nan |
| S12000011 | East Renfrewshire | West Central (Former Strathclyde) | 1 | 1 | 0.1 | nan | 1 | 0.36 | 0.793 | 0.993 | 46.724 | nan |
