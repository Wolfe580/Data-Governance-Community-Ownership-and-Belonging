-- ============================================================================
-- GOLD LAYER ANALYTICAL SYNTHESIS (DuckDB SQL)
-- Joins governed Silver tables across 32 Scottish Local Authorities to integrate
-- Community Ownership (2025) with ALL 8 SHS 2025 Cohesion Domains:
--   01. Neighbourhood Rating (Sheet 6)
--   02. Neighbourhood Strengths: Civic Action, Welcoming Spaces, Kindness (Sheet 11)
--   03. Community Belonging (Sheets 21, 22, 24, 25, 26)
--   04. Mutual Aid & Trust (Sheet 28)
--   05. Neighbourhood Problems (Sheet 31)
--   06. Perceived Safety After Dark (Sheet 38)
--   07. Social Contact Frequency (Sheet 44)
--   08. Loneliness (Sheet 47)
--
-- Analytical Hypotheses & Governance Tests Executed:
--   1. Positive, inverse, and null hypotheses (ownership vs. cohesion & confounding)
--   2. Macro-regional stratification & cross-regional overlap
--   3. Competing structural drivers & multivariate factor interactions
--   4. Subgroup equity gaps (Top 5 Councils + Q1-Q4 Quartiles across Tenure,
--      SIMD Deprivation, Disability, and Age Cohorts)
-- ============================================================================

CREATE OR REPLACE VIEW ownership_councils AS
SELECT *
FROM read_csv_auto('data/processed/silver_ownership_2025_council.csv')
WHERE geography_type = 'Council Areas';

CREATE OR REPLACE VIEW shs_rating AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_01_neighbourhood_rating.csv');

CREATE OR REPLACE VIEW shs_strengths AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_02_neighbourhood_strengths.csv');

CREATE OR REPLACE VIEW shs_belonging AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_03_community_belonging.csv');

CREATE OR REPLACE VIEW shs_mutual_aid AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_04_mutual_aid.csv');

CREATE OR REPLACE VIEW shs_problems AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_05_neighbourhood_problems.csv');

CREATE OR REPLACE VIEW shs_safety AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_06_perceived_safety.csv');

CREATE OR REPLACE VIEW shs_contact AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_07_social_contact.csv');

CREATE OR REPLACE VIEW shs_loneliness AS
SELECT * FROM read_csv_auto('data/processed/silver_shs_08_loneliness.csv');


-- ----------------------------------------------------------------------------
-- GOLD VIEW 1: MASTER 32-COUNCIL TABLE ACROSS ALL 8 SHS COHESION DOMAINS
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_council_summary AS
WITH belonging_all AS (
    SELECT
        geography_code,
        MAX(CASE WHEN LOWER(indicator_item) = 'very strongly' THEN numeric_value END) AS belonging_very_strongly,
        MAX(CASE WHEN LOWER(indicator_item) = 'fairly strongly' THEN numeric_value END) AS belonging_fairly_strongly,
        ROUND(
            COALESCE(MAX(CASE WHEN LOWER(indicator_item) = 'very strongly' THEN numeric_value END), 0) +
            COALESCE(MAX(CASE WHEN LOWER(indicator_item) = 'fairly strongly' THEN numeric_value END), 0),
            3
        ) AS belonging_combined_strong
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '21'
      AND LOWER(breakdown_category) = 'all'
    GROUP BY geography_code
),
rating_all AS (
    SELECT
        geography_code,
        MAX(CASE WHEN LOWER(indicator_item) = 'very/fairly good' THEN numeric_value END) AS neighbourhood_good_pct
    FROM shs_rating
    WHERE CAST(sheet_id AS VARCHAR) = '6'
      AND LOWER(breakdown_category) = 'all'
    GROUP BY geography_code
),
strengths_all AS (
    SELECT
        geography_code,
        ROUND(SUM(CASE WHEN LOWER(indicator_item) LIKE '%local people take action%'
                        AND LOWER(breakdown_category) IN ('strongly agree', 'tend to agree')
                       THEN numeric_value END), 3) AS civic_action_agree_pct,
        ROUND(SUM(CASE WHEN LOWER(indicator_item) LIKE '%welcoming places%'
                        AND LOWER(breakdown_category) IN ('strongly agree', 'tend to agree')
                       THEN numeric_value END), 3) AS welcoming_places_agree_pct,
        ROUND(SUM(CASE WHEN LOWER(indicator_item) LIKE '%kind to each other%'
                        AND LOWER(breakdown_category) IN ('strongly agree', 'tend to agree')
                       THEN numeric_value END), 3) AS neighbourhood_kindness_pct
    FROM shs_strengths
    WHERE CAST(sheet_id AS VARCHAR) = '11'
    GROUP BY geography_code
),
mutual_aid_all AS (
    SELECT
        geography_code,
        ROUND(AVG(numeric_value), 3) AS avg_mutual_aid_agreement
    FROM shs_mutual_aid
    WHERE CAST(sheet_id AS VARCHAR) = '28'
      AND LOWER(breakdown_category) = 'all'
      AND LOWER(indicator_item) NOT LIKE 'base%'
      AND is_suppressed = FALSE
    GROUP BY geography_code
),
problems_all AS (
    SELECT
        geography_code,
        ROUND(AVG(numeric_value), 3) AS avg_neighbourhood_problems_pct
    FROM shs_problems
    WHERE CAST(sheet_id AS VARCHAR) = '31'
      AND LOWER(breakdown_category) = 'all'
      AND LOWER(indicator_item) NOT LIKE 'base%'
      AND is_suppressed = FALSE
    GROUP BY geography_code
),
safety_all AS (
    SELECT
        geography_code,
        MAX(CASE WHEN LOWER(indicator_item) = 'all' THEN numeric_value END) AS safe_after_dark_pct
    FROM shs_safety
    WHERE CAST(sheet_id AS VARCHAR) = '38'
      AND LOWER(breakdown_category) LIKE 'very/ fairly safe%'
    GROUP BY geography_code
),
contact_all AS (
    SELECT
        geography_code,
        MAX(CASE WHEN LOWER(breakdown_category) LIKE 'at least once a week%' THEN numeric_value END) AS weekly_social_contact_pct
    FROM shs_contact
    WHERE CAST(sheet_id AS VARCHAR) = '44'
      AND LOWER(indicator_item) = 'all'
    GROUP BY geography_code
),
loneliness_all AS (
    SELECT
        geography_code,
        MAX(CASE WHEN LOWER(breakdown_category) LIKE 'none or almost none%' THEN numeric_value END) AS never_lonely_pct
    FROM shs_loneliness
    WHERE CAST(sheet_id AS VARCHAR) = '47'
      AND LOWER(indicator_item) = 'all'
    GROUP BY geography_code
)
SELECT
    o.geography_code,
    o.geography_name,
    CASE
        WHEN o.geography_name IN ('Highland', 'Na h-Eileanan Siar', 'Orkney Islands', 'Shetland Islands', 'Argyll and Bute', 'Moray')
            THEN 'Highlands & Islands'
        WHEN o.geography_name IN ('Aberdeen City', 'Aberdeenshire', 'Angus', 'Dundee City', 'Perth and Kinross')
            THEN 'North East & Tayside'
        WHEN o.geography_name IN ('City of Edinburgh', 'East Lothian', 'Falkirk', 'Fife', 'Midlothian', 'Stirling', 'West Lothian', 'Clackmannanshire')
            THEN 'East Central & Forth Valley'
        WHEN o.geography_name IN ('East Ayrshire', 'East Dunbartonshire', 'East Renfrewshire', 'Glasgow City', 'Inverclyde', 'North Ayrshire', 'North Lanarkshire', 'Renfrewshire', 'South Ayrshire', 'South Lanarkshire', 'West Dunbartonshire')
            THEN 'West Central (Former Strathclyde)'
        ELSE 'South of Scotland (Borders & D&G)'
    END AS macro_region,
    o.asset_count,
    o.group_count,
    ROUND(o.area_hectares, 1) AS area_hectares,
    ROUND(o.pct_land_area * 100, 3) AS pct_land_area,
    NTILE(4) OVER (ORDER BY o.asset_count ASC) AS asset_count_quartile,
    b.belonging_very_strongly,
    b.belonging_combined_strong,
    r.neighbourhood_good_pct,
    st.civic_action_agree_pct,
    st.welcoming_places_agree_pct,
    st.neighbourhood_kindness_pct,
    m.avg_mutual_aid_agreement,
    p.avg_neighbourhood_problems_pct,
    sf.safe_after_dark_pct,
    c.weekly_social_contact_pct,
    l.never_lonely_pct
FROM ownership_councils o
LEFT JOIN belonging_all b ON o.geography_code = b.geography_code
LEFT JOIN rating_all r ON o.geography_code = r.geography_code
LEFT JOIN strengths_all st ON o.geography_code = st.geography_code
LEFT JOIN mutual_aid_all m ON o.geography_code = m.geography_code
LEFT JOIN problems_all p ON o.geography_code = p.geography_code
LEFT JOIN safety_all sf ON o.geography_code = sf.geography_code
LEFT JOIN contact_all c ON o.geography_code = c.geography_code
LEFT JOIN loneliness_all l ON o.geography_code = l.geography_code
ORDER BY o.asset_count DESC;


-- ----------------------------------------------------------------------------
-- GOLD VIEW 2: ALL 8 COHESION DOMAINS BY OWNERSHIP QUARTILE (Q1 -> Q4)
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_ownership_tier_comparison AS
SELECT
    asset_count_quartile AS ownership_quartile,
    CASE asset_count_quartile
        WHEN 1 THEN 'Q1 (Lowest Assets)'
        WHEN 2 THEN 'Q2 (Lower-Mid)'
        WHEN 3 THEN 'Q3 (Upper-Mid)'
        WHEN 4 THEN 'Q4 (Highest Assets)'
    END AS tier_label,
    COUNT(*) AS councils_in_tier,
    MIN(asset_count) || ' - ' || MAX(asset_count) AS asset_count_range,
    ROUND(AVG(belonging_very_strongly) * 100, 1) AS very_strong_belonging_pct,
    ROUND(AVG(neighbourhood_good_pct) * 100, 1) AS good_rating_pct,
    ROUND(AVG(civic_action_agree_pct) * 100, 1) AS civic_action_pct,
    ROUND(AVG(welcoming_places_agree_pct) * 100, 1) AS welcoming_places_pct,
    ROUND(AVG(avg_mutual_aid_agreement) * 100, 1) AS mutual_aid_pct,
    ROUND(AVG(avg_neighbourhood_problems_pct) * 100, 1) AS problems_pct,
    ROUND(AVG(safe_after_dark_pct) * 100, 1) AS safe_after_dark_pct,
    ROUND(AVG(weekly_social_contact_pct) * 100, 1) AS weekly_contact_pct,
    ROUND(AVG(never_lonely_pct) * 100, 1) AS never_lonely_pct
FROM gold_council_summary
GROUP BY asset_count_quartile
ORDER BY asset_count_quartile;


-- ----------------------------------------------------------------------------
-- GOLD VIEW 3: MACRO-REGIONAL STRATIFICATION
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_regional_summary AS
SELECT
    macro_region,
    COUNT(*) AS council_count,
    SUM(asset_count) AS total_assets,
    ROUND(AVG(asset_count), 1) AS avg_assets_per_council,
    ROUND(AVG(belonging_very_strongly) * 100, 1) AS avg_very_strong_belonging_pct,
    ROUND(AVG(civic_action_agree_pct) * 100, 1) AS avg_civic_action_pct,
    ROUND(AVG(avg_mutual_aid_agreement) * 100, 1) AS avg_mutual_aid_pct,
    ROUND(AVG(avg_neighbourhood_problems_pct) * 100, 1) AS avg_problems_pct
FROM gold_council_summary
GROUP BY macro_region
ORDER BY avg_very_strong_belonging_pct DESC;

-- ----------------------------------------------------------------------------
-- GOLD VIEW 4: QUADRANT & INVERSE CASE ANALYSIS (MEDIAN SPLIT)
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_quadrant_outliers AS
WITH medians AS (
    SELECT
        MEDIAN(asset_count) AS med_assets,
        MEDIAN(belonging_very_strongly) AS med_very_strong
    FROM gold_council_summary
)
SELECT
    g.geography_name,
    g.macro_region,
    g.asset_count,
    ROUND(g.belonging_very_strongly * 100, 1) AS very_strong_belonging_pct,
    ROUND(g.belonging_combined_strong * 100, 1) AS combined_belonging_pct,
    CASE
        WHEN g.asset_count >= m.med_assets AND g.belonging_very_strongly >= m.med_very_strong
            THEN 'Aligned High (High Ownership + High Belonging)'
        WHEN g.asset_count < m.med_assets AND g.belonging_very_strongly < m.med_very_strong
            THEN 'Aligned Low (Low Ownership + Low Belonging)'
        WHEN g.asset_count < m.med_assets AND g.belonging_very_strongly >= m.med_very_strong
            THEN 'Inverse A: Low Ownership + High Belonging'
        ELSE 'Inverse B: High Ownership + Low Belonging'
    END AS hypothesis_quadrant
FROM gold_council_summary g
CROSS JOIN medians m
ORDER BY hypothesis_quadrant, g.asset_count DESC;


-- ----------------------------------------------------------------------------
-- GOLD VIEW 5: SOCIO-ECONOMIC & GENERATIONAL EQUITY GAPS BY QUARTILE (Q1 -> Q4)
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_quartile_equity_gaps AS
WITH subgroup_slices AS (
    SELECT
        geography_code,
        'Tenure: Social Rented vs Owner-Occupied' AS dimension,
        MAX(CASE WHEN LOWER(breakdown_category) = 'owner occupied' THEN numeric_value END) AS advantaged_val,
        MAX(CASE WHEN LOWER(breakdown_category) = 'social rented' THEN numeric_value END) AS disadvantaged_val,
        MAX(CASE WHEN LOWER(breakdown_category) = 'social rented' THEN is_suppressed END) AS is_suppressed
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '25' AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code

    UNION ALL

    SELECT
        geography_code,
        'Tenure: Private Rented vs Owner-Occupied',
        MAX(CASE WHEN LOWER(breakdown_category) = 'owner occupied' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'private rented' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'private rented' THEN is_suppressed END)
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '25' AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code

    UNION ALL

    SELECT
        geography_code,
        'SIMD Deprivation: Q1 Most vs Q5 Least Deprived',
        MAX(CASE WHEN LOWER(breakdown_category) LIKE 'quintile 5%' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) LIKE 'quintile 1%' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) LIKE 'quintile 1%' THEN is_suppressed END)
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '24' AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code

    UNION ALL

    SELECT
        geography_code,
        'Disability: Disabled vs Non-Disabled',
        MAX(CASE WHEN LOWER(breakdown_category) = 'non disabled' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'disabled' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'disabled' THEN is_suppressed END)
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '26' AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code

    UNION ALL

    SELECT
        geography_code,
        'Age Cohort: Young Adults (25-34) vs Older Adults (75+)',
        MAX(CASE WHEN LOWER(breakdown_category) = '75 and over' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = '25 to 34' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = '25 to 34' THEN is_suppressed END)
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '22' AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code
)
SELECT
    g.asset_count_quartile AS ownership_quartile,
    CASE g.asset_count_quartile
        WHEN 1 THEN 'Q1 (Lowest Assets)'
        WHEN 2 THEN 'Q2 (Lower-Mid)'
        WHEN 3 THEN 'Q3 (Upper-Mid)'
        WHEN 4 THEN 'Q4 (Highest Assets)'
    END AS tier_label,
    s.dimension AS equity_comparison,
    COUNT(*) AS total_councils,
    SUM(CASE WHEN s.is_suppressed OR s.disadvantaged_val IS NULL OR s.advantaged_val IS NULL THEN 1 ELSE 0 END) AS suppressed_councils,
    ROUND(AVG(s.advantaged_val) * 100, 1) AS avg_advantaged_belonging_pct,
    ROUND(AVG(s.disadvantaged_val) * 100, 1) AS avg_disadvantaged_belonging_pct,
    ROUND(AVG(s.disadvantaged_val - s.advantaged_val) * 100, 1) AS avg_equity_gap_pp
FROM gold_council_summary g
JOIN subgroup_slices s ON g.geography_code = s.geography_code
GROUP BY g.asset_count_quartile, s.dimension
ORDER BY s.dimension, g.asset_count_quartile;

-- ----------------------------------------------------------------------------
-- GOLD VIEW 6: SUBGROUP ESTRANGEMENT GAPS IN TOP 5 OWNERSHIP COUNCILS
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_subgroup_equity_gaps AS
WITH top_councils AS (
    SELECT geography_code, geography_name, asset_count
    FROM ownership_councils
    ORDER BY asset_count DESC
    LIMIT 5
),
subgroup_extract AS (
    SELECT
        geography_code,
        'SIMD Quintile 1 (20% Most Deprived)' AS subgroup,
        MAX(CASE WHEN LOWER(breakdown_category) LIKE 'quintile 1%' THEN numeric_value END) AS subgroup_val,
        MAX(CASE WHEN LOWER(breakdown_category) LIKE 'quintile 1%' THEN is_suppressed END) AS is_suppressed,
        MAX(CASE WHEN LOWER(breakdown_category) = 'all' THEN numeric_value END) AS council_all_val
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '24'
      AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code

    UNION ALL

    SELECT
        geography_code,
        'Tenure: Social Rented',
        MAX(CASE WHEN LOWER(breakdown_category) = 'social rented' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'social rented' THEN is_suppressed END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'all' THEN numeric_value END)
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '25'
      AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code

    UNION ALL

    SELECT
        geography_code,
        'Tenure: Private Rented',
        MAX(CASE WHEN LOWER(breakdown_category) = 'private rented' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'private rented' THEN is_suppressed END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'all' THEN numeric_value END)
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '25'
      AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code

    UNION ALL

    SELECT
        geography_code,
        'Disability: Disabled',
        MAX(CASE WHEN LOWER(breakdown_category) = 'disabled' THEN numeric_value END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'disabled' THEN is_suppressed END),
        MAX(CASE WHEN LOWER(breakdown_category) = 'all' THEN numeric_value END)
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '26'
      AND LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code
)
SELECT
    t.geography_name,
    t.asset_count,
    s.subgroup,
    ROUND(s.council_all_val * 100, 1) AS council_all_very_strong_pct,
    CASE
        WHEN s.is_suppressed THEN '[u] Suppressed'
        WHEN s.subgroup_val IS NULL THEN 'N/A'
        ELSE CAST(ROUND(s.subgroup_val * 100, 1) AS VARCHAR) || '%'
    END AS subgroup_very_strong_pct,
    CASE
        WHEN s.is_suppressed OR s.subgroup_val IS NULL THEN 'Suppressed / Unknown'
        ELSE CAST(ROUND((s.subgroup_val - s.council_all_val) * 100, 1) AS VARCHAR) || ' pp'
    END AS gap_vs_council_avg
FROM top_councils t
JOIN subgroup_extract s ON t.geography_code = s.geography_code
ORDER BY t.asset_count DESC, s.subgroup;

-- ----------------------------------------------------------------------------
-- GOLD VIEW 7: ALL 32 COUNCILS SUBGROUP EQUITY & SUPPRESSION MATRIX
-- Shows subgroup belonging gaps (in percentage points vs council 'All' baseline)
-- across all 32 Local Authorities without Top-5 selection bias
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_subgroup_equity_gaps AS
WITH pivoted_subgroups AS (
    SELECT
        geography_code,
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '21' AND LOWER(breakdown_category) = 'all' THEN numeric_value END) AS all_val,
        -- Social Rented (Sheet 25)
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '25' AND LOWER(breakdown_category) = 'social rented' THEN numeric_value END) AS social_val,
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '25' AND LOWER(breakdown_category) = 'social rented' THEN is_suppressed END) AS social_supp,
        -- Private Rented (Sheet 25)
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '25' AND LOWER(breakdown_category) = 'private rented' THEN numeric_value END) AS private_val,
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '25' AND LOWER(breakdown_category) = 'private rented' THEN is_suppressed END) AS private_supp,
        -- SIMD Quintile 1: 20% Most Deprived (Sheet 24)
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '24' AND LOWER(breakdown_category) LIKE 'quintile 1%' THEN numeric_value END) AS simd_q1_val,
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '24' AND LOWER(breakdown_category) LIKE 'quintile 1%' THEN is_suppressed END) AS simd_q1_supp,
        -- Disabled (Sheet 26)
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '26' AND LOWER(breakdown_category) = 'disabled' THEN numeric_value END) AS disabled_val,
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '26' AND LOWER(breakdown_category) = 'disabled' THEN is_suppressed END) AS disabled_supp,
        -- Young Adults 25-34 (Sheet 22)
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '22' AND LOWER(breakdown_category) = '25 to 34' THEN numeric_value END) AS age_25_34_val,
        MAX(CASE WHEN CAST(sheet_id AS VARCHAR) = '22' AND LOWER(breakdown_category) = '25 to 34' THEN is_suppressed END) AS age_25_34_supp
    FROM shs_belonging
    WHERE LOWER(indicator_item) = 'very strongly'
    GROUP BY geography_code
)
SELECT
    g.geography_name,
    g.macro_region,
    g.asset_count,
    ROUND(p.all_val * 100, 1) AS all_very_strong_pct,
    CASE WHEN p.social_supp THEN '[u]' ELSE CAST(ROUND((p.social_val - p.all_val) * 100, 1) AS VARCHAR) || ' pp' END AS social_rented_gap,
    CASE WHEN p.private_supp THEN '[u]' ELSE CAST(ROUND((p.private_val - p.all_val) * 100, 1) AS VARCHAR) || ' pp' END AS private_rented_gap,
    CASE WHEN p.simd_q1_supp THEN '[u]' ELSE CAST(ROUND((p.simd_q1_val - p.all_val) * 100, 1) AS VARCHAR) || ' pp' END AS simd_q1_deprived_gap,
    CASE WHEN p.disabled_supp THEN '[u]' ELSE CAST(ROUND((p.disabled_val - p.all_val) * 100, 1) AS VARCHAR) || ' pp' END AS disabled_gap,
    CASE WHEN p.age_25_34_supp THEN '[u]' ELSE CAST(ROUND((p.age_25_34_val - p.all_val) * 100, 1) AS VARCHAR) || ' pp' END AS age_25_34_gap
FROM gold_council_summary g
JOIN pivoted_subgroups p ON g.geography_code = p.geography_code
ORDER BY g.asset_count DESC;

-- ----------------------------------------------------------------------------
-- GOLD VIEW 8: SURVEY SAMPLE COVERAGE & ITEM NON-RESPONSE AUDIT (SHEET 21)
-- Extracts unweighted respondent Base counts and 'Don't know' item non-response
-- across all 32 Local Authorities and Scotland total (~0.21% of 16+ population)
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE gold_sample_coverage_audit AS
WITH base_counts AS (
    SELECT
        geography_code,
        geography_name,
        geography_type,
        CAST(numeric_value AS INTEGER) AS unweighted_adult_sample
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '21'
      AND LOWER(indicator_item) LIKE 'base%'
      AND LOWER(breakdown_category) = 'all'
),
dont_know_rates AS (
    SELECT
        geography_code,
        ROUND(numeric_value * 100, 1) AS item_non_response_pct
    FROM shs_belonging
    WHERE CAST(sheet_id AS VARCHAR) = '21'
      AND LOWER(indicator_item) LIKE 'don%t know%'
      AND LOWER(breakdown_category) = 'all'
)
SELECT
    b.geography_code,
    b.geography_name,
    b.geography_type,
    b.unweighted_adult_sample,
    ROUND((b.unweighted_adult_sample / 4580000.0) * 100, 4) AS pct_of_scottish_adult_pop,
    COALESCE(d.item_non_response_pct, 0.0) AS item_dont_know_pct
FROM base_counts b
LEFT JOIN dont_know_rates d ON b.geography_code = d.geography_code
ORDER BY
    CASE WHEN b.geography_type = 'Country' THEN 0 ELSE 1 END,
    b.unweighted_adult_sample DESC;
