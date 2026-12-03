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

## 6. Competing Structural Drivers: Local Environment vs. Asset Counts
Benchmarking **Community Asset Count** head-to-head against immediate environmental and social levers (`Sheets 28, 31, 47`) clarifies what actually shapes belonging across Scottish municipalities:

| Explanatory Lever | Source Sheet | Pearson `r` | Spearman `ρ` | `p`-Value | Direction & Relative Strength |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Neighbourhood Problems (Noise, Vandalism, ASB)** | Sheet 31 (`All`) | -0.773 | **-0.784** | **< 0.0001** | **Strongest predictor (Negative)** |
| **Neighbourhood Mutual Aid Agreement** | Sheet 28 (`All`) | +0.628 | **+0.726** | **< 0.0001** | **2nd strongest predictor (Positive)** |

| **Community Ownership: Asset Count (All 32)** | Table 12a | +0.410 | **+0.558** | **0.0009** | Moderate positive (Rural-anchored) |
| **Social Isolation: Never Lonely Share** | Sheet 47 (`All`) | +0.516 | **+0.408** | **0.0203** | Moderate positive |
| **Community Ownership: Asset Count (Excl. H&I, `n=26`)** | Table 12a | +0.286 | **+0.285** | **0.1580** | **Weak / Non-significant** |

### Key Analytical Takeaways
* **Everyday Neighbourhood Conditions Dominate:** The prevalence of local environmental stressors—noisy neighbours, vandalism, and anti-social behaviour (`ρ = -0.784`)—and everyday interpersonal trust (`ρ = +0.726`) explain vastly more variance in community belonging than council-level asset ownership (`ρ = +0.558` nationally; `ρ = +0.285` on the mainland).
* **Conditional Role of Community Ownership:** Community asset ownership is best understood as a **secondary institutional enabler** rather than a standalone primary driver. Where community-owned halls, shops, or land parcels exist, they likely reinforce local mutual aid—but they cannot substitute for safe, disorder-free neighbourhoods or overcome urban isolation at scale.

---

## 7. Socio-Economic Equity Gaps & Statistical Disclosure (`[u]`) Blind Spots
Cross-tabulating belonging by **Housing Tenure (`Sheet 25`)**, **SIMD Deprivation (`Sheet 24`)**, and **Disability (`Sheet 26`)** across ownership quartiles reveals whether high community ownership distributes social cohesion equitably:

| Equity Dimension | Q1 Gap (Low Assets) | Q2 Gap | Q3 Gap | Q4 Gap (High Assets) | Councils Suppressed (`[u]`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tenure: Social Rented vs. Owner-Occupied** | -11.8 pp (`23.3%` vs `36.0%`) | -11.8 pp | -5.2 pp | **-19.0 pp** (`26.6%` vs `50.1%`) | 11 / 32 (5 of 8 in Q4) |
| **Tenure: Private Rented vs. Owner-Occupied** | `[u]` Suppressed | `[u]` Suppressed | -10.8 pp | **`[u]` Suppressed** | **29 / 32 (8 of 8 in Q4)** |
| **SIMD: Quintile 1 (Most Deprived) vs. Q5** | -14.3 pp | `[u]` Suppressed | -8.4 pp | **`[u]` Suppressed** | **27 / 32 (8 of 8 in Q4)** |
| **Disability: Disabled vs. Non-Disabled** | +1.5 pp (`32.3%` vs `31.5%`) | -0.8 pp | -1.8 pp | +3.0 pp (`48.4%` vs `45.3%`) | 1 / 32 |

### Key Analytical & Governance Takeaways
1. **Homeowner Gains Outpace Social Renters in Q4 Councils:** In top-quartile ownership councils (`Q4`), "very strong" belonging among **owner-occupiers** surges to **50.1%** (up from `36.0%` in Q1), whereas **social renters** remain at **26.6%** (up only slightly from `23.3%` in Q1). Consequently, the belonging gap between social renters and homeowners **widens to -19.0 percentage points** in Q4—and reaches **-18.2 pp in Highland** (`24.8%` vs. `43.0%` council average) and **-15.5 pp in Dumfries and Galloway** (`23.1%` vs. `38.6%`). High aggregate asset ownership does not automatically bridge tenure-based social divides.
2. **Subgroup Visibility Is Redacted Where Needed Most:** Because unweighted subgroup bases fall below reliability thresholds (`n < 50`), **SIMD Quintile 1 (20% most deprived)** is suppressed (`[u]`) in **27 of 32 councils** and **Private Rented** in **29 of 32 councils**—including **100% of Q4 high-ownership councils (`8/8`)**. Furthermore, cross-sectional public tables do not publish multi-variable intersections (e.g., *disabled women living in deprived areas within high-ownership councils*).
3. **Localized Disability Divergence:** While aggregate disability belonging tracks closely to non-disabled averages across quartiles (`-1.8 pp` to `+3.0 pp`), council-level inspection exposes sharp local divergence—notably in **Highland** (`246` assets), where disabled residents trail the council average by **-8.6 percentage points** (`34.4%` vs. `43.0%`).
