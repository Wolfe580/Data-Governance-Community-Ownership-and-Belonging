# 03. In-Depth Assessment of Findings

## 1. Analytical Scope & Methodology
This report presents a comprehensive evaluation of the relationship between **community asset ownership** and **community cohesion** across all **32 Scottish Local Authorities** (`n = 32`), integrating two verified 2025 Scottish Government releases:
* **Community Ownership in Scotland (2025):** Cumulative asset counts, community-owning groups, and terrestrial land area as at December 2025 (`Table 12a`, totalling **978 assets** across the 32 councils).
* **Scottish Household Survey (SHS) 2025 — Neighbourhoods and Communities:** Weighted adult survey estimates across **eight social cohesion domains** (`Sheets 1–47`), encompassing community belonging, neighbourhood rating, mutual aid, neighbourhood problems, perceived safety, social contact, and loneliness.

To guard against confirmation bias and ecological fallacy, the analysis tests **four sequential analytical lenses**:
1. **Aggregate & Quartile Distributions** across all 32 Local Authorities.
2. **Confounding & Null-Hypothesis Sensitivity Tests** (comparing parametric Pearson `r` and non-parametric Spearman `ρ` before and after controlling for Highlands & Islands geography).
3. **Macro-Regional Stratification, Cross-Regional Overlap & Counter-Hypothesis Outliers**.
4. **Competing Structural Levers & Within-Council Socio-Economic Equity Gaps** (housing tenure, SIMD deprivation, disability, environmental stressors, and social isolation).

---

## 2. Aggregate Distribution Across Ownership Quartiles (`Q1`–`Q4`)
Because terrestrial community-owned acreage is overwhelmingly concentrated in two rural authorities — **Na h-Eileanan Siar** (`153,681.2 ha`, or `50.3%` of council land area) and **Highland** (`44,902.6 ha`) — using land hectares distorts cross-council comparisons. Grouping the 32 Local Authorities into four equal quartiles (`n = 8` per tier) by **cumulative asset count** provides a balanced structural comparison:

| Ownership Quartile | Asset Range | Councils (`n`) | Very Strong Belonging | Combined Belonging (Very + Fairly) | Good Neighbourhood Rating | Mean Mutual Aid Agreement | Never Lonely Share |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Q1 (Lowest Assets)** | 1 – 4 | 8 | **31.8%** | 75.3% | 94.0% | 80.9% | 80.3% |
| **Q2 (Lower-Mid)** | 4 – 13 | 8 | **35.3%** | 80.5% | 93.6% | 84.7% | 78.2% |
| **Q3 (Upper-Mid)** | 14 – 32 | 8 | **36.2%** | 78.8% | 95.4% | 84.6% | 78.4% |
| **Q4 (Highest Assets)** | 40 – 246 | 8 | **46.3%** | 87.1% | 96.4% | 90.8% | 80.0% |

### Key Analytical Takeaways
* **The Q4 Step-Change vs. Mainland Plateau:** Across **Q1 through Q3** (spanning councils with anywhere from `1` to `32` community assets), "very strong" belonging rises only modestly (`31.8%` → `35.3%` → `36.2%`, a spread of just **4.4 percentage points**). The dramatic jump occurs almost entirely in **Q4** (`46.3%`, **+14.5 percentage points** above Q1), alongside a **+9.9 pp** rise in mutual aid (`80.9%` → `90.8%`).
* **Personal Isolation (`Never Lonely`) Is Invariant to Asset Ownership:** Unlike belonging and mutual aid, the share of adults reporting they feel lonely *"none or almost none of the time"* remains virtually flat across all four tiers (**78.2% to 80.3%**). Higher council-level community ownership does not measurably reduce individual social isolation.

---

## 3. Null-Hypothesis & Geographic Confounding Tests
To determine whether the national gradient represents a generalizable relationship across Scotland or an artifact of rural/island outliers, correlation tests were executed across six geographic scopes:

| Sample Scope | Councils (`n`) | Pearson `r` | Pearson `p` | Spearman `ρ` | Spearman `p` | Statistical Verdict (`α = 0.05`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **All Scottish Local Authorities** | 32 | +0.410 | 0.0196 | **+0.558** | **0.0009** | **Reject Null** (Significant positive link) |
| **Excluding Highlands & Islands** | 26 | +0.286 | 0.1567 | **+0.285** | **0.1580** | **Cannot Reject Null** (Statistically non-significant) |
| **East Central & Forth Valley** | 8 | +0.580 | 0.1315 | +0.575 | 0.1361 | Cannot Reject Null |
| **Highlands & Islands** | 6 | -0.487 | 0.3268 | -0.200 | 0.7040 | Cannot Reject Null |
| **North East & Tayside** | 5 | +0.773 | 0.1252 | +0.700 | 0.1881 | Cannot Reject Null |
| **West Central (Former Strathclyde)** | 11 | -0.561 | 0.0725 | -0.443 | 0.1725 | Cannot Reject Null |

### Key Analytical Takeaways
* **Geographic Confounding Explains the National Signal:** While all 32 councils together yield a statistically significant rank correlation (**ρ = 0.558, p = 0.0009**), **removing just the six Highlands & Islands councils causes the correlation to drop by nearly half and lose statistical significance (ρ = 0.285, p = 0.1580)**.
* **Within-Region Divergence:** Inside **West Central (Former Strathclyde)** (`n = 11`), the relationship between asset count and belonging actually leans **negative (`r = -0.561`)**, driven by higher-asset urban authorities such as *Glasgow City* (`24` assets, `21.5%` belonging) and *North Ayrshire* (`18` assets, `27.5%` belonging) trailing low-asset authorities such as *Inverclyde* (`6` assets, `47.8%` belonging). Similarly, within the **Highlands & Islands** (`n = 6`), *Highland* (`246` assets, `43.0%` belonging) trails smaller island authorities (*Na h-Eileanan Siar* at `63.0%`, *Shetland* at `58.7%`, and *Orkney* at `57.4%`).

---

## 4. Macro-Regional Stratification & Cross-Regional Overlap
A global **Kruskal-Wallis H-test** confirms statistically significant variation in community belonging across Scotland’s five macro-regions (**H = 14.764, p = 0.0052**). However, pairwise **Mann-Whitney U tests** reveal where regions genuinely diverge versus where they share overlapping baselines:

| Macro-Region | Councils (`n`) | Total Assets | Avg Assets / Council | Very Strong Belonging | Combined Belonging | Mutual Aid Agreement |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Highlands & Islands** | 6 | 585 | 97.5 | **51.4%** | 88.2% | 91.7% |
| **South of Scotland (Borders & D&G)** | 2 | 116 | 58.0 | **40.1%** | 84.2% | 89.8% |
| **West Central (Former Strathclyde)** | 11 | 103 | 9.4 | **34.0%** | 77.6% | 83.5% |
| **North East & Tayside** | 5 | 68 | 13.6 | **33.5%** | 77.9% | 79.1% |
| **East Central & Forth Valley** | 8 | 106 | 13.3 | **33.2%** | 79.1% | 85.5% |

### Pairwise Overlap Findings (Mann-Whitney U)
1. **The Mainland Belonging Plateau (`p = 0.59` to `1.00`):** *West Central (Strathclyde)* (`34.0%`), *North East & Tayside* (`33.5%`), and *East Central & Forth Valley* (`33.2%`) are **statistically indistinguishable** (`p = 1.00`, `0.83`, and `0.59`), clustering within a `0.8 percentage point` band despite substantial differences in industrial history and asset distribution.
2. **Highlands & Islands Divergence (`p < 0.005`):** *Highlands & Islands* (`51.4%`) diverges significantly from all three central/eastern mainland regions (`p = 0.0011` vs. West Central; `p = 0.0036` vs. East Central; `p = 0.0043` vs. North East & Tayside), sitting **+17.4 to +18.3 percentage points** higher.
3. **South of Scotland Transitional Bridge (`p = 0.14` to `0.19`):** *Dumfries and Galloway* (`38.6%`) and *Scottish Borders* (`41.7%`) sit numerically between the central mainland plateau and the Highlands & Islands (`40.1%` mean), showing statistical overlap with both (`p >= 0.14` due to small group size `n = 2`).

---

## 5. Counter-Hypothesis & Inverse Outlier Cases (Median Split)
Splitting all 32 councils at the national medians (**13.5 assets** and **35.55% very strong belonging**) highlights **10 counter-hypothesis authorities** where asset ownership and belonging move in opposite directions:

* **Inverse A — Low Ownership, High Belonging (`5 Councils`):**
  * **Inverclyde** (`6` assets; **47.8%** very strong belonging — 4th highest in Scotland, ahead of *Highland* and *Argyll and Bute*).
  * **Perth and Kinross** (`13` assets; **37.0%** very strong, **89.6%** combined strong belonging).
  * **East Dunbartonshire** (`2` assets; **36.8%** very strong, **98.8%** good neighbourhood rating).
  * **South Ayrshire** (`8` assets; **36.4%** very strong) and **East Renfrewshire** (`1` asset; **36.0%** very strong, **99.3%** good neighbourhood rating).
  * *Takeaway:* Strong civic attachment and neighbourhood satisfaction regularly flourish in both affluent suburban authorities and tight-knit post-industrial towns without formal community asset transfers.
* **Inverse B — High Ownership, Low Belonging (`5 Councils`):**
  * **Glasgow City** (`24` assets — 3rd highest in Strathclyde, yet **21.5%** very strong belonging and **64.2%** combined belonging — lowest in Scotland).
  * **North Ayrshire** (`18` assets; **27.5%** very strong), **City of Edinburgh** (`15` assets; **32.2%**), **Fife** (`32` assets; **32.5%**), and **East Lothian** (`14` assets; **33.8%**).
  * *Takeaway:* In populous urban and mixed authorities, 15–32 community-owned assets are diluted across hundreds of thousands of residents, demonstrating that council-level asset counts cannot overcome macro-urban detachment on their own.

---

## 6. Competing Structural Drivers, Domain Bundles & Moderation Interactions
Benchmarking **Community Asset Count** across all **eight SHS 2025 cohesion domains**—both individually (`Spearman ρ`), in thematic policy bundles (`R²`), and simultaneously via standardized OLS regression—clarifies how environmental, social, and ownership factors interact:

### 6a. Two-Way Interaction Matrix (All 8 Domains vs. Belonging & Asset Ownership)

| Cohesion Domain & Lever | Source | Correlation vs. Belonging (`ρ`) | `p`-Value | Correlation vs. Asset Count (`ρ`) | `p`-Value |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Neighbourhood Problems (Noise, Vandalism, ASB)** | Sheet 31 | **-0.784** | < 0.0001 | -0.400 | 0.0232 |
| **Mutual Aid & Neighbourly Trust** | Sheet 28 | **+0.726** | < 0.0001 | +0.487 | 0.0047 |
| **Good Neighbourhood Rating** | Sheet 6 | **+0.695** | < 0.0001 | +0.307 | 0.0871 |
| **Perceived Safety Walking After Dark** | Sheet 38 | **+0.598** | 0.0003 | +0.487 | 0.0047 |
| **Community Ownership: Asset Count** | Table 12a | **+0.558** | 0.0009 | +1.000 | — |
| **Civic Action (Local People Improve Area)** | Sheet 11 | **+0.537** | 0.0015 | +0.453 | 0.0093 |
| **Welcoming Places to Meet New People** | Sheet 11 | **+0.497** | 0.0038 | +0.374 | 0.0352 |
| **Social Isolation: Never Lonely Share** | Sheet 47 | **+0.408** | 0.0203 | -0.050 | 0.7865 |

### 6b. Grouped Domain Bundles & Incremental Ownership Value (`ΔR²`)
Grouping the predictors into thematic policy bundles demonstrates how much variance in "very strong" belonging each pillar explains independently and combined:

| Thematic Model Bundle | Variance Explained (`R²`) | Adjusted `R²` |
| :--- | :--- | :--- |
| **Bundle 1: Community Asset Ownership Alone** | **16.8%** (`0.168`) | 0.141 |
| **Bundle 2: Neighbourhood Environment (Problems + Safety)** | **65.0%** (`0.650`) | 0.626 |
| **Bundle 3: Civic & Social Capital (Mutual Aid + Civic Action + Welcoming Places)** | **52.0%** (`0.520`) | 0.468 |
| **Bundle 4: Personal Connection (Never Lonely Share)** | **26.6%** (`0.266`) | 0.242 |
| **Combined Social & Environmental Bundles (Without Ownership)** | **77.0%** (`0.770`) | 0.714 |
| **Full Model (All Social/Environmental Bundles + Asset Ownership)** | **78.2%** (`0.782`) | 0.719 |

### 6c. Composite Index & Moderation Regression (`R² = 0.820`, Adjusted `R² = 0.785`)
Because individual civic and safety indicators move together (`multicollinearity`), combining *Mutual Aid + Civic Action + Welcoming Places + Safety* into a single **Composite Social Capital Index** and adding an **Asset Ownership × Neighbourhood Problems** moderation term isolates each pillar's independent weight (`z-scored β`):

| Model Predictor | Standardized `β` | `t`-Statistic | `p`-Value | Statistical Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| **Neighbourhood Problems (Environmental Stressor)** | **-0.729** | -4.973 | **< 0.0001** | **Dominant independent negative driver** |
| **Moderation Term (`Asset Ownership × Neighbourhood Problems`)** | **-0.497** | -2.663 | **0.0131** | **Significant negative interaction** |
| **Composite Social Capital Index** | **+0.270** | +2.504 | **0.0189** | **Significant independent positive driver** |
| **Social Isolation (`Never Lonely Share`)** | +0.148 | +1.505 | 0.1445 | Positive direction; attenuated in joint model |
| **Community Ownership: Asset Count (Direct Main Effect)** | -0.320 | -1.627 | 0.1157 | Non-significant standalone main effect |

### Key Analytical Takeaways
1. **Neighbourhood Disorder and Social Capital Drive Belonging (`77.0%` Variance Explained Without Ownership):** Environmental stressors (`β = -0.729, p < 0.0001`) and composite civic/social capital (`β = +0.270, p = 0.0189`) account for nearly all explainable variation across Scottish councils. Adding community asset count adds just **+1.2 percentage points** (`ΔR² = +0.012`) to the combined social/environmental model.
2. **Community Assets Reinforce Civic Spaces—Not Personal Isolation:** Community ownership correlates positively with civic action (`ρ = +0.453`), welcoming spaces (`ρ = +0.374`), and mutual aid (`ρ = +0.487`), confirming its role in sustaining local civic infrastructure. However, it shows **zero correlation with personal loneliness (`ρ = -0.050, p = 0.7865`)**.
3. **Conditional Moderation (`β = -0.497, p = 0.0131`):** The significant interaction between asset count and neighbourhood problems lifts model fit to **82.0% (`R² = 0.820`)** and reveals that community assets do not insulate councils against local disorder; rather, community ownership only coincides with high belonging where everyday neighbourhood problems are already low.

---

## 7. Socio-Economic Equity Gaps & Statistical Disclosure (`[u]`) Blind Spots
Cross-tabulating belonging by **Housing Tenure (`Sheet 25`)**, **SIMD Deprivation (`Sheet 24`)**, and **Disability (`Sheet 26`)** across ownership quartiles reveals whether high community ownership distributes social cohesion equitably:

| Equity Dimension | Q1 Gap (Low Assets) | Q2 Gap | Q3 Gap | Q4 Gap (High Assets) | Councils Suppressed (`[u]`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tenure: Social Rented vs. Owner-Occupied** | -11.8 pp (`23.3%` vs `36.0%`) | -11.8 pp | -5.2 pp | **-19.0 pp** (`26.6%` vs `50.1%`) | 11 / 32 (5 of 8 in Q4) |
| **Tenure: Private Rented vs. Owner-Occupied** | `[u]` Suppressed | `[u]` Suppressed | -10.8 pp | **`[u]` Suppressed** | **29 / 32 (8 of 8 in Q4)** |
| **SIMD: Quintile 1 (Most Deprived) vs. Q5** | -14.3 pp | `[u]` Suppressed | -8.4 pp | **`[u]` Suppressed** | **27 / 32 (8 of 8 in Q4)** |
| **Disability: Disabled vs. Non-Disabled** | +1.5 pp (`32.3%` vs `31.5%`) | -0.8 pp | -1.8 pp | +3.0 pp (`48.4%` vs `45.3%`) | 1 / 32 |
| **Age Cohort: Young Adults (`25–34`) vs. Older Adults (`75+`)** | `[u]` Suppressed | **-31.2 pp** (`28.1%` vs `54.0%`) | **-24.6 pp** (`23.7%` vs `48.3%`) | **`[u]` Suppressed** | **27 / 32 (8 of 8 in Q1 & Q4)** |


### Key Analytical & Governance Takeaways
1. **Homeowner Gains Outpace Social Renters in Q4 Councils:** In top-quartile ownership councils (`Q4`), "very strong" belonging among **owner-occupiers** surges to **50.1%** (up from `36.0%` in Q1), whereas **social renters** remain at **26.6%** (up only slightly from `23.3%` in Q1). Consequently, the belonging gap between social renters and homeowners **widens to -19.0 percentage points** in Q4—and reaches **-18.2 pp in Highland** (`24.8%` vs. `43.0%` council average) and **-15.5 pp in Dumfries and Galloway** (`23.1%` vs. `38.6%`). High aggregate asset ownership does not automatically bridge tenure-based social divides.
2. **Subgroup Visibility Is Redacted Where Needed Most:** Because unweighted subgroup bases fall below reliability thresholds (`n < 50`), **SIMD Quintile 1 (20% most deprived)** is suppressed (`[u]`) in **27 of 32 councils** and **Private Rented** in **29 of 32 councils**—including **100% of Q4 high-ownership councils (`8/8`)**. Furthermore, cross-sectional public tables do not publish multi-variable intersections (e.g., *disabled women living in deprived areas within high-ownership councils*).
3. **Localized Disability Divergence:** While aggregate disability belonging tracks closely to non-disabled averages across quartiles (`-1.8 pp` to `+3.0 pp`), council-level inspection exposes sharp local divergence—notably in **Highland** (`246` assets), where disabled residents trail the council average by **-8.6 percentage points** (`34.4%` vs. `43.0%`).
4. **Underlying Sample Coverage Floor (`0.212%` of Scottish Adults) & Item Non-Response Anomaly:** Auditing the unweighted `Base` rows in `Sheet 21` confirms that the SHS 2025 module rests on **9,720 random adults** nationally (**0.2122%** of Scotland’s ~4.58M `16+` population), with **25 of 32 councils** clustered near a minimum sample floor of **220–250 respondents** (versus **820** in *Glasgow City* and **740** in *City of Edinburgh*). Slicing a 220–240 person sample into demographic subgroups immediately drops cell counts below the 50-respondent confidentiality floor, explaining the high `[u]` suppression rate. Additionally, while `"Don't know"` item non-response averages **1.3%** nationally, **Angus** exhibits an anomalous **11.8%** `"Don't know"` rate (`n = 230`), artificially depressing its combined belonging share (`68.0%`).

