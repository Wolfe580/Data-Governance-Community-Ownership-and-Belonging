# Gold Layer Synthesis: Comprehensive 8-Domain Model, Interactions & Equity
Cross-domain SQL and statistical synthesis across all 32 Scottish Local Authorities.

## 1. All 8 SHS Cohesion Domains by Community Ownership Quartile
| ownership_quartile | tier_label | councils_in_tier | asset_count_range | very_strong_belonging_pct | good_rating_pct | civic_action_pct | welcoming_places_pct | mutual_aid_pct | problems_pct | safe_after_dark_pct | weekly_contact_pct | never_lonely_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Q1 (Lowest Assets) | 8 | 1 - 4 | 32.1 | 93.7 | 55.3 | 52.3 | 81.1 | 20.6 | 77.4 | nan | 80.9 |
| 2 | Q2 (Lower-Mid) | 8 | 4 - 13 | 35.0 | 93.9 | 60.1 | 47.2 | 84.5 | 22.3 | 80.1 | nan | 77.6 |
| 3 | Q3 (Upper-Mid) | 8 | 14 - 32 | 36.2 | 95.4 | 63.3 | 58.3 | 84.6 | 20.8 | 82.2 | nan | 78.4 |
| 4 | Q4 (Highest Assets) | 8 | 40 - 246 | 46.3 | 96.4 | 70.2 | 65.0 | 90.8 | 17.5 | 85.3 | nan | 80.0 |

## 2. Geographic & Regional Sensitivity Tests (Ownership vs. Belonging)
| sample_scope | pearson_r | spearman_rho | spearman_p | null_hypothesis_verdict |
| :--- | :--- | :--- | :--- | :--- |
| All 32 Councils | 0.41 | 0.558 | 0.0009 | Reject Null (p < 0.05) |
| Excluding Highlands & Islands (n=26) | 0.286 | 0.285 | 0.158 | Cannot Reject Null (p >= 0.05) |
| Within Region: East Central & Forth Valley (n=8) | 0.58 | 0.575 | 0.1361 | Cannot Reject Null (p >= 0.05) |
| Within Region: Highlands & Islands (n=6) | -0.487 | -0.2 | 0.704 | Cannot Reject Null (p >= 0.05) |
| Within Region: North East & Tayside (n=5) | 0.773 | 0.7 | 0.1881 | Cannot Reject Null (p >= 0.05) |
| Within Region: West Central (Former Strathclyde) (n=11) | -0.561 | -0.443 | 0.1725 | Cannot Reject Null (p >= 0.05) |

## 3. Macro-Regional Stratification & Cross-Regional Overlap
**Global Kruskal-Wallis Test across all 5 regions:** H = `14.764`, p = `0.0052`

### 3a. Regional Summary
| macro_region | council_count | total_assets | avg_assets_per_council | avg_very_strong_belonging_pct | avg_civic_action_pct | avg_mutual_aid_pct | avg_problems_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Highlands & Islands | 6 | 585.0 | 97.5 | 51.4 | 73.3 | 91.7 | 16.5 |
| South of Scotland (Borders & D&G) | 2 | 116.0 | 58.0 | 40.1 | 64.2 | 89.8 | 18.1 |
| West Central (Former Strathclyde) | 11 | 103.0 | 9.4 | 34.0 | 54.9 | 83.5 | 21.1 |
| North East & Tayside | 5 | 68.0 | 13.6 | 33.5 | 59.8 | 79.1 | 19.8 |
| East Central & Forth Valley | 8 | 106.0 | 13.3 | 33.2 | 65.0 | 85.5 | 22.9 |

### 3b. Pairwise Cross-Regional Overlap (Mann-Whitney U Test)
| region_a | region_b | mean_diff_pp | mann_whitney_p | distributional_overlap |
| :--- | :--- | :--- | :--- | :--- |
| North East & Tayside | West Central (Former Strathclyde) | -0.5 pp | 1.0 | Statistically Indistinguishable (Overlap) |
| East Central & Forth Valley | North East & Tayside | -0.3 pp | 0.826 | Statistically Indistinguishable (Overlap) |
| East Central & Forth Valley | West Central (Former Strathclyde) | -0.8 pp | 0.5913 | Statistically Indistinguishable (Overlap) |
| North East & Tayside | South of Scotland (Borders & D&G) | -6.6 pp | 0.1905 | Statistically Indistinguishable (Overlap) |
| South of Scotland (Borders & D&G) | West Central (Former Strathclyde) | +6.1 pp | 0.1538 | Statistically Indistinguishable (Overlap) |
| East Central & Forth Valley | South of Scotland (Borders & D&G) | -7.0 pp | 0.1497 | Statistically Indistinguishable (Overlap) |
| Highlands & Islands | South of Scotland (Borders & D&G) | +11.3 pp | 0.1429 | Statistically Indistinguishable (Overlap) |
| Highlands & Islands | North East & Tayside | +17.9 pp | 0.0043 | Distinct Regional Divergence (p < 0.05) |
| East Central & Forth Valley | Highlands & Islands | -18.3 pp | 0.0036 | Distinct Regional Divergence (p < 0.05) |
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
| West Dunbartonshire | West Central (Former Strathclyde) | 4 | 30.5 | 70.3 | Aligned Low (Low Ownership + Low Belonging) |
| Renfrewshire | West Central (Former Strathclyde) | 4 | 33.1 | 79.9 | Aligned Low (Low Ownership + Low Belonging) |
| Aberdeen City | North East & Tayside | 4 | 26.6 | 78.3 | Aligned Low (Low Ownership + Low Belonging) |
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
| City of Edinburgh | East Central & Forth Valley | 15 | 32.2 | 75.6 | Inverse B: High Ownership + Low Belonging |
| East Lothian | East Central & Forth Valley | 14 | 33.8 | 75.0 | Inverse B: High Ownership + Low Belonging |

## 5. Full 8-Domain Interaction Matrix (Individual Factor Correlations)
| factor_across_8_domains | rho_vs_belonging | p_belonging | rho_vs_asset_count | p_asset_count |
| :--- | :--- | :--- | :--- | :--- |
| Environmental Stressor: Neighbourhood Problems (Sheet 31) | -0.784 | 0.0 | -0.4 | 0.0232 |
| Social Capital: Mutual Aid Agreement (Sheet 28) | 0.726 | 0.0 | 0.487 | 0.0047 |
| Neighbourhood Rating: Good Place to Live (Sheet 6) | 0.695 | 0.0 | 0.307 | 0.0871 |
| Perceived Safety: Walking Alone After Dark (Sheet 38) | 0.598 | 0.0003 | 0.487 | 0.0047 |
| Community Ownership: Asset Count (Table 12a) | 0.558 | 0.0009 | 1.0 | 0.0 |
| Civic Action: Local People Take Action (Sheet 11) | 0.537 | 0.0015 | 0.453 | 0.0093 |
| Physical Space: Welcoming Places to Meet (Sheet 11) | 0.497 | 0.0038 | 0.374 | 0.0352 |
| Social Isolation: Never Lonely Share (Sheet 47) | 0.408 | 0.0203 | -0.05 | 0.7865 |

## 6. Individual-Factor Multivariate Regression (All Levers Unbundled)
**Unbundled Model Fit across 32 Councils:** R² = `0.782`, Adjusted R² = `0.719`

| predictor_factor | standardized_beta | std_error | t_stat | p_value | independent_effect |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Environmental Stressor: Neighbourhood Problems | -0.493 | 0.135 | -3.646 | 0.0013 | Significant (p < 0.05) |
| Social Capital: Mutual Aid Agreement | 0.222 | 0.151 | 1.477 | 0.1528 | Attenuated / Non-significant |
| Social Isolation: Never Lonely Share | 0.201 | 0.116 | 1.728 | 0.0968 | Attenuated / Non-significant |
| Community Ownership: Asset Count | 0.127 | 0.109 | 1.17 | 0.2533 | Attenuated / Non-significant |
| Physical Space: Welcoming Places to Meet | 0.107 | 0.171 | 0.623 | 0.539 | Attenuated / Non-significant |
| Civic Action: Local People Take Action | 0.091 | 0.274 | 0.334 | 0.7416 | Attenuated / Non-significant |
| Perceived Safety: Walking Alone After Dark | -0.024 | 0.206 | -0.115 | 0.9095 | Attenuated / Non-significant |

## 7. Grouped Domain Bundles & Incremental Ownership Value (Variance Explained)
Compares explanatory power (`R²`) across thematic bundles individually and combined:

| model_bundle | r_squared | adjusted_r_squared |
| :--- | :--- | :--- |
| Bundle 1: Community Asset Ownership Alone | 0.168 | 0.141 |
| Bundle 2: Neighbourhood Environment (Problems + Safety) | 0.65 | 0.626 |
| Bundle 3: Civic & Social Capital (Mutual Aid + Civic Action + Welcoming Places) | 0.52 | 0.468 |
| Bundle 4: Personal Connection (Never Lonely + Weekly Social Contact) | 0.266 | 0.242 |
| Combined Social & Environmental Bundles (Without Ownership) | 0.77 | 0.714 |
| Full Model (All Social/Environmental Bundles + Community Asset Ownership) | 0.782 | 0.719 |

## 8. Composite Index & Moderation Regression (Solving Multicollinearity)
**Composite Model Fit across 32 Councils:** R² = `0.82`, Adjusted R² = `0.785`

Combines correlated civic/safety levers into a single Social Capital Index and tests whether Community Asset Ownership moderates Neighbourhood Problems:

| predictor_factor | standardized_beta | std_error | t_stat | p_value | independent_effect |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Environmental Stressor: Neighbourhood Problems | -0.729 | 0.147 | -4.973 | 0.0 | Significant (p < 0.05) |
| Moderation Interaction: Asset Ownership x Neighbourhood Problems | -0.497 | 0.187 | -2.663 | 0.0131 | Significant (p < 0.05) |
| Community Ownership: Asset Count | -0.32 | 0.197 | -1.627 | 0.1157 | Attenuated / Non-significant |
| Composite Social Capital Index (Mutual Aid + Civic Action + Welcoming + Safety) | 0.27 | 0.108 | 2.504 | 0.0189 | Significant (p < 0.05) |
| Personal Isolation: Never Lonely Share | 0.148 | 0.099 | 1.505 | 0.1445 | Attenuated / Non-significant |

## 9. Socio-Economic & Generational Equity Gaps by Ownership Quartile (Q1 -> Q4)
| ownership_quartile | tier_label | equity_comparison | total_councils | suppressed_councils | avg_advantaged_belonging_pct | avg_disadvantaged_belonging_pct | avg_equity_gap_pp |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Q1 (Lowest Assets) | Age Cohort: Young Adults (25-34) vs Older Adults (75+) | 8 | 8.0 | 47.0 | nan | nan |
| 2 | Q2 (Lower-Mid) | Age Cohort: Young Adults (25-34) vs Older Adults (75+) | 8 | 7.0 | 54.0 | 28.1 | -31.2 |
| 3 | Q3 (Upper-Mid) | Age Cohort: Young Adults (25-34) vs Older Adults (75+) | 8 | 4.0 | 48.3 | 23.7 | -24.6 |
| 4 | Q4 (Highest Assets) | Age Cohort: Young Adults (25-34) vs Older Adults (75+) | 8 | 8.0 | 57.9 | nan | nan |
| 1 | Q1 (Lowest Assets) | Disability: Disabled vs Non-Disabled | 8 | 1.0 | 31.9 | 32.3 | 0.9 |
| 2 | Q2 (Lower-Mid) | Disability: Disabled vs Non-Disabled | 8 | 0.0 | 35.1 | 34.8 | -0.3 |
| 3 | Q3 (Upper-Mid) | Disability: Disabled vs Non-Disabled | 8 | 0.0 | 36.5 | 34.7 | -1.8 |
| 4 | Q4 (Highest Assets) | Disability: Disabled vs Non-Disabled | 8 | 0.0 | 45.3 | 48.4 | 3.0 |
| 1 | Q1 (Lowest Assets) | SIMD Deprivation: Q1 Most vs Q5 Least Deprived | 8 | 7.0 | 38.6 | 27.7 | -14.3 |
| 2 | Q2 (Lower-Mid) | SIMD Deprivation: Q1 Most vs Q5 Least Deprived | 8 | 8.0 | 43.7 | 29.4 | nan |
| 3 | Q3 (Upper-Mid) | SIMD Deprivation: Q1 Most vs Q5 Least Deprived | 8 | 4.0 | 38.5 | 28.2 | -8.4 |
| 4 | Q4 (Highest Assets) | SIMD Deprivation: Q1 Most vs Q5 Least Deprived | 8 | 8.0 | 46.8 | nan | nan |
| 1 | Q1 (Lowest Assets) | Tenure: Private Rented vs Owner-Occupied | 8 | 8.0 | 36.4 | nan | nan |
| 2 | Q2 (Lower-Mid) | Tenure: Private Rented vs Owner-Occupied | 8 | 8.0 | 38.3 | nan | nan |
| 3 | Q3 (Upper-Mid) | Tenure: Private Rented vs Owner-Occupied | 8 | 5.0 | 39.0 | 20.2 | -10.8 |
| 4 | Q4 (Highest Assets) | Tenure: Private Rented vs Owner-Occupied | 8 | 8.0 | 50.1 | nan | nan |
| 1 | Q1 (Lowest Assets) | Tenure: Social Rented vs Owner-Occupied | 8 | 2.0 | 36.4 | 24.1 | -11.5 |
| 2 | Q2 (Lower-Mid) | Tenure: Social Rented vs Owner-Occupied | 8 | 3.0 | 38.3 | 26.7 | -12.2 |
| 3 | Q3 (Upper-Mid) | Tenure: Social Rented vs Owner-Occupied | 8 | 1.0 | 39.0 | 32.8 | -5.2 |
| 4 | Q4 (Highest Assets) | Tenure: Social Rented vs Owner-Occupied | 8 | 5.0 | 50.1 | 26.6 | -19.0 |

## 10. All 32 Local Authorities Subgroup Equity & Suppression Matrix
| geography_name | macro_region | asset_count | all_very_strong_pct | social_rented_gap | private_rented_gap | simd_q1_deprived_gap | disabled_gap | age_25_34_gap |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Highland | Highlands & Islands | 246 | 43.0 | -18.2 pp | [u] | [u] | -8.6 pp | [u] |
| Argyll and Bute | Highlands & Islands | 134 | 45.8 | [u] | [u] | [u] | 6.2 pp | [u] |
| Dumfries and Galloway | South of Scotland (Borders & D&G) | 76 | 38.6 | -15.5 pp | [u] | [u] | 16.9 pp | [u] |
| Na h-Eileanan Siar | Highlands & Islands | 72 | 63.0 | [u] | [u] | [u] | 5.4 pp | [u] |
| Orkney Islands | Highlands & Islands | 62 | 57.4 | [u] | [u] | [u] | -1.5 pp | [u] |
| Aberdeenshire | North East & Tayside | 47 | 40.0 | [u] | [u] | [u] | -5.2 pp | [u] |
| Moray | Highlands & Islands | 41 | 40.8 | [u] | [u] | [u] | -0.8 pp | [u] |
| Scottish Borders | South of Scotland (Borders & D&G) | 40 | 41.7 | -9.9 pp | [u] | [u] | 4.2 pp | [u] |
| Fife | East Central & Forth Valley | 32 | 32.5 | 1.5 pp | -5.2 pp | -7.8 pp | 3.2 pp | -7.6 pp |
| Shetland Islands | Highlands & Islands | 30 | 58.7 | -22.7 pp | [u] | [u] | -17.2 pp | [u] |
| Stirling | East Central & Forth Valley | 26 | 42.7 | [u] | [u] | [u] | -1.0 pp | [u] |
| Glasgow City | West Central (Former Strathclyde) | 24 | 21.5 | 2.1 pp | -8.0 pp | -2.3 pp | 6.7 pp | -4.5 pp |
| North Ayrshire | West Central (Former Strathclyde) | 18 | 27.5 | 4.2 pp | [u] | -1.6 pp | -2.9 pp | [u] |
| City of Edinburgh | East Central & Forth Valley | 15 | 32.2 | -0.7 pp | -12.4 pp | 1.0 pp | -2.6 pp | -9.6 pp |
| South Lanarkshire | West Central (Former Strathclyde) | 15 | 40.5 | 5.4 pp | [u] | -2.4 pp | -1.9 pp | -10.3 pp |
| East Lothian | East Central & Forth Valley | 14 | 33.8 | -6.7 pp | [u] | [u] | 4.1 pp | [u] |
| Perth and Kinross | North East & Tayside | 13 | 37.0 | [u] | [u] | [u] | 2.5 pp | [u] |
| East Ayrshire | West Central (Former Strathclyde) | 13 | 29.1 | -14.6 pp | [u] | -1.9 pp | -1.2 pp | [u] |
| South Ayrshire | West Central (Former Strathclyde) | 8 | 36.4 | [u] | [u] | [u] | -6.2 pp | [u] |
| North Lanarkshire | West Central (Former Strathclyde) | 8 | 35.1 | -13.2 pp | [u] | -7.9 pp | 2.4 pp | -7.0 pp |
| West Lothian | East Central & Forth Valley | 7 | 32.2 | -5.6 pp | [u] | [u] | -0.6 pp | [u] |
| Midlothian | East Central & Forth Valley | 6 | 34.1 | [u] | [u] | [u] | 2.9 pp | [u] |
| Inverclyde | West Central (Former Strathclyde) | 6 | 47.8 | -3.5 pp | [u] | -5.9 pp | -6.3 pp | [u] |
| Clackmannanshire | East Central & Forth Valley | 4 | 28.0 | -1.6 pp | [u] | -6.8 pp | 5.0 pp | [u] |
| West Dunbartonshire | West Central (Former Strathclyde) | 4 | 30.5 | 1.1 pp | [u] | -4.0 pp | 2.4 pp | [u] |
| Renfrewshire | West Central (Former Strathclyde) | 4 | 33.1 | -1.5 pp | [u] | -5.0 pp | -1.7 pp | [u] |
| Aberdeen City | North East & Tayside | 4 | 26.6 | -11.9 pp | [u] | [u] | -4.8 pp | [u] |
| Angus | North East & Tayside | 3 | 34.2 | -24.2 pp | [u] | [u] | -11.3 pp | [u] |
| Falkirk | East Central & Forth Valley | 2 | 30.0 | -1.6 pp | [u] | [u] | 4.5 pp | [u] |
| East Dunbartonshire | West Central (Former Strathclyde) | 2 | 36.8 | [u] | [u] | [u] | 10.5 pp | [u] |
| Dundee City | North East & Tayside | 1 | 29.7 | -1.3 pp | [u] | -1.1 pp | 5.6 pp | [u] |
| East Renfrewshire | West Central (Former Strathclyde) | 1 | 36.0 | [u] | [u] | [u] | [u] | [u] |

## 11. Full 32 Local Authority Master Table
| geography_code | geography_name | macro_region | asset_count | group_count | area_hectares | pct_land_area | asset_count_quartile | belonging_very_strongly | belonging_combined_strong | neighbourhood_good_pct | civic_action_agree_pct | welcoming_places_agree_pct | neighbourhood_kindness_pct | avg_mutual_aid_agreement | avg_neighbourhood_problems_pct | safe_after_dark_pct | weekly_social_contact_pct | never_lonely_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S12000017 | Highland | Highlands & Islands | 246 | 138 | 44902.6 | 1.75 | 4 | 0.43 | 0.863 | 0.945 | 0.606 | 0.465 | 0.838 | 0.874 | 0.183 | 0.835 | nan | 0.763 |
| S12000035 | Argyll and Bute | Highlands & Islands | 134 | 66 | 7992.5 | 1.157 | 4 | 0.458 | 0.911 | 0.973 | 0.783 | 0.715 | 0.938 | 0.922 | 0.184 | 0.869 | nan | 0.763 |
| S12000006 | Dumfries and Galloway | South of Scotland (Borders & D&G) | 76 | 44 | 4441.3 | 0.691 | 4 | 0.386 | 0.847 | 0.968 | 0.592 | 0.567 | 0.831 | 0.846 | 0.175 | 0.829 | nan | 0.826 |
| S12000013 | Na h-Eileanan Siar | Highlands & Islands | 72 | 33 | 153681.2 | 50.296 | 4 | 0.63 | 0.901 | 0.979 | 0.785 | 0.761 | 0.948 | 0.946 | 0.158 | 0.899 | nan | 0.88 |
| S12000023 | Orkney Islands | Highlands & Islands | 62 | 17 | 818.1 | 0.826 | 4 | 0.574 | 0.927 | 0.985 | 0.83 | 0.804 | 0.946 | 0.924 | 0.144 | 0.917 | nan | 0.854 |
| S12000034 | Aberdeenshire | North East & Tayside | 47 | 23 | 572.0 | 0.091 | 4 | 0.4 | 0.845 | 0.972 | 0.721 | 0.618 | 0.877 | 0.891 | 0.186 | 0.9 | nan | 0.828 |
| S12000020 | Moray | Highlands & Islands | 41 | 23 | 619.8 | 0.277 | 4 | 0.408 | 0.836 | 0.955 | 0.608 | 0.556 | 0.886 | 0.911 | 0.181 | 0.791 | nan | 0.754 |
| S12000026 | Scottish Borders | South of Scotland (Borders & D&G) | 40 | 27 | 636.6 | 0.135 | 4 | 0.417 | 0.837 | 0.934 | 0.692 | 0.714 | 0.937 | 0.951 | 0.187 | 0.786 | nan | 0.734 |
| S12000047 | Fife | East Central & Forth Valley | 32 | 22 | 86.8 | 0.066 | 3 | 0.325 | 0.847 | 0.946 | 0.655 | 0.548 | 0.846 | 0.876 | 0.221 | 0.791 | nan | 0.779 |
| S12000027 | Shetland Islands | Highlands & Islands | 30 | 13 | 9.9 | 0.007 | 3 | 0.587 | 0.852 | 0.992 | 0.785 | 0.775 | 0.908 | 0.925 | 0.141 | 0.915 | nan | 0.867 |
| S12000030 | Stirling | East Central & Forth Valley | 26 | 18 | 194.8 | 0.089 | 3 | 0.427 | 0.865 | 0.98 | 0.656 | 0.711 | 0.866 | 0.882 | 0.165 | 0.882 | nan | 0.802 |
| S12000049 | Glasgow City | West Central (Former Strathclyde) | 24 | 18 | 8.8 | 0.051 | 3 | 0.215 | 0.642 | 0.91 | 0.502 | 0.551 | 0.759 | 0.775 | 0.249 | 0.744 | nan | 0.771 |
| S12000021 | North Ayrshire | West Central (Former Strathclyde) | 18 | 11 | 70.0 | 0.079 | 3 | 0.275 | 0.782 | 0.924 | 0.513 | 0.448 | 0.859 | 0.782 | 0.221 | 0.754 | nan | 0.697 |
| S12000029 | South Lanarkshire | West Central (Former Strathclyde) | 15 | 10 | 95.9 | 0.054 | 3 | 0.405 | 0.806 | 0.947 | 0.57 | 0.45 | 0.824 | 0.839 | 0.213 | 0.754 | nan | 0.833 |
| S12000036 | City of Edinburgh | East Central & Forth Valley | 15 | 15 | 2.7 | 0.01 | 3 | 0.322 | 0.756 | 0.955 | 0.642 | 0.577 | 0.818 | 0.815 | 0.251 | 0.845 | nan | 0.771 |
| S12000010 | East Lothian | East Central & Forth Valley | 14 | 7 | 51.6 | 0.076 | 3 | 0.338 | 0.75 | 0.979 | 0.745 | 0.602 | 0.94 | 0.873 | 0.201 | 0.892 | nan | 0.753 |
| S12000048 | Perth and Kinross | North East & Tayside | 13 | 10 | 469.6 | 0.089 | 2 | 0.37 | 0.896 | 0.948 | 0.7 | 0.526 | 0.905 | 0.879 | 0.211 | 0.856 | nan | 0.832 |
| S12000008 | East Ayrshire | West Central (Former Strathclyde) | 13 | 9 | 31.4 | 0.025 | 2 | 0.291 | 0.821 | 0.936 | 0.655 | 0.461 | 0.82 | 0.807 | 0.211 | 0.781 | nan | 0.711 |
| S12000028 | South Ayrshire | West Central (Former Strathclyde) | 8 | 6 | 0.6 | nan | 2 | 0.364 | 0.832 | 0.972 | 0.569 | 0.287 | 0.868 | 0.894 | 0.192 | 0.855 | nan | 0.772 |
| S12000050 | North Lanarkshire | West Central (Former Strathclyde) | 8 | 8 | 69.9 | 0.149 | 2 | 0.351 | 0.764 | 0.923 | 0.458 | 0.364 | 0.782 | 0.792 | 0.242 | 0.78 | nan | 0.819 |
| S12000040 | West Lothian | East Central & Forth Valley | 7 | 5 | 20.1 | 0.047 | 2 | 0.322 | 0.789 | 0.898 | 0.621 | 0.518 | 0.829 | 0.816 | 0.242 | 0.82 | nan | 0.725 |
| S12000018 | Inverclyde | West Central (Former Strathclyde) | 6 | 3 | 0.6 | nan | 2 | 0.478 | 0.794 | 0.966 | 0.522 | 0.516 | 0.782 | 0.83 | 0.174 | 0.752 | nan | 0.827 |
| S12000019 | Midlothian | East Central & Forth Valley | 6 | 5 | 0.4 | nan | 2 | 0.341 | 0.841 | 0.956 | 0.745 | 0.601 | 0.922 | 0.911 | 0.264 | 0.8 | nan | 0.761 |
| S12000005 | Clackmannanshire | East Central & Forth Valley | 4 | 4 | 12.3 | 0.077 | 2 | 0.28 | 0.705 | 0.91 | 0.536 | 0.504 | 0.836 | 0.83 | 0.25 | 0.765 | nan | 0.764 |
| S12000033 | Aberdeen City | North East & Tayside | 4 | 4 | 8.4 | 0.045 | 1 | 0.266 | 0.783 | 0.92 | 0.569 | 0.484 | 0.813 | 0.804 | 0.212 | 0.784 | nan | 0.791 |
| S12000038 | Renfrewshire | West Central (Former Strathclyde) | 4 | 4 | 8.8 | 0.034 | 1 | 0.331 | 0.799 | 0.96 | 0.595 | 0.542 | 0.862 | 0.847 | 0.205 | 0.78 | nan | 0.889 |
| S12000039 | West Dunbartonshire | West Central (Former Strathclyde) | 4 | 4 | 4.6 | 0.029 | 1 | 0.305 | 0.703 | 0.892 | 0.354 | 0.38 | 0.732 | 0.846 | 0.24 | 0.666 | nan | 0.808 |
| S12000041 | Angus | North East & Tayside | 3 | 3 | 51.9 | 0.024 | 1 | 0.342 | 0.68 | 0.932 | 0.458 | 0.441 | 0.765 | 0.683 | 0.16 | 0.782 | nan | 0.709 |
| S12000014 | Falkirk | East Central & Forth Valley | 2 | 1 | 3.3 | 0.011 | 1 | 0.3 | 0.773 | 0.927 | 0.6 | 0.423 | 0.828 | 0.839 | 0.235 | 0.783 | nan | 0.774 |
| S12000045 | East Dunbartonshire | West Central (Former Strathclyde) | 2 | 2 | 16.1 | 0.092 | 1 | 0.368 | 0.805 | 0.988 | 0.64 | 0.622 | 0.837 | 0.867 | 0.19 | 0.809 | nan | 0.865 |
| S12000011 | East Renfrewshire | West Central (Former Strathclyde) | 1 | 1 | 0.1 | nan | 1 | 0.36 | 0.793 | 0.993 | 0.662 | 0.623 | 0.899 | 0.904 | 0.183 | 0.86 | nan | 0.855 |
| S12000042 | Dundee City | North East & Tayside | 1 | 1 | 0.2 | nan | 1 | 0.297 | 0.689 | 0.886 | 0.543 | 0.671 | 0.757 | 0.696 | 0.221 | 0.73 | nan | 0.781 |


## 12. Survey Sample Coverage & Item Non-Response Audit (SHS 2025 Sheet 21)
Quantifies unweighted adult respondents (`Base`), share of Scotland's `16+` population (~4.58M), and `'Don't know'` item non-response per geography:

| geography_code | geography_name | geography_type | unweighted_adult_sample | pct_of_scottish_adult_pop | item_dont_know_pct |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S92000003 | Scotland | Country | 9720 | 0.2122 | 1.3 |
| S12000049 | Glasgow City | Council Areas | 820 | 0.0179 | 1.5 |
| S12000036 | City of Edinburgh | Council Areas | 740 | 0.0162 | 0.2 |
| S12000047 | Fife | Council Areas | 510 | 0.0111 | 0.0 |
| S12000029 | South Lanarkshire | Council Areas | 470 | 0.0103 | 1.1 |
| S12000050 | North Lanarkshire | Council Areas | 440 | 0.0096 | 2.3 |
| S12000017 | Highland | Council Areas | 370 | 0.0081 | 1.0 |
| S12000033 | Aberdeen City | Council Areas | 310 | 0.0068 | 1.0 |
| S12000034 | Aberdeenshire | Council Areas | 290 | 0.0063 | 0.6 |
| S12000006 | Dumfries and Galloway | Council Areas | 280 | 0.0061 | 2.1 |
| S12000038 | Renfrewshire | Council Areas | 280 | 0.0061 | 1.5 |
| S12000026 | Scottish Borders | Council Areas | 260 | 0.0057 | 0.7 |
| S12000027 | Shetland Islands | Council Areas | 250 | 0.0055 | 0.0 |
| S12000008 | East Ayrshire | Council Areas | 250 | 0.0055 | 1.7 |
| S12000045 | East Dunbartonshire | Council Areas | 250 | 0.0055 | 1.3 |
| S12000010 | East Lothian | Council Areas | 250 | 0.0055 | 0.5 |
| S12000039 | West Dunbartonshire | Council Areas | 240 | 0.0052 | 2.5 |
| S12000030 | Stirling | Council Areas | 240 | 0.0052 | 1.9 |
| S12000014 | Falkirk | Council Areas | 240 | 0.0052 | 0.6 |
| S12000035 | Argyll and Bute | Council Areas | 240 | 0.0052 | 0.4 |
| S12000018 | Inverclyde | Council Areas | 240 | 0.0052 | 1.8 |
| S12000019 | Midlothian | Council Areas | 240 | 0.0052 | 0.0 |
| S12000040 | West Lothian | Council Areas | 240 | 0.0052 | 2.9 |
| S12000023 | Orkney Islands | Council Areas | 240 | 0.0052 | 0.0 |
| S12000013 | Na h-Eileanan Siar | Council Areas | 230 | 0.005 | 0.0 |
| S12000041 | Angus | Council Areas | 230 | 0.005 | 11.8 |
| S12000021 | North Ayrshire | Council Areas | 230 | 0.005 | 1.1 |
| S12000048 | Perth and Kinross | Council Areas | 230 | 0.005 | 0.4 |
| S12000011 | East Renfrewshire | Council Areas | 230 | 0.005 | 0.2 |
| S12000020 | Moray | Council Areas | 230 | 0.005 | 1.0 |
| S12000042 | Dundee City | Council Areas | 230 | 0.005 | 2.4 |
| S12000028 | South Ayrshire | Council Areas | 220 | 0.0048 | 0.0 |
| S12000005 | Clackmannanshire | Council Areas | 220 | 0.0048 | 0.9 |