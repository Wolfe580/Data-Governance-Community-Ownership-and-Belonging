-- ============================================================================
-- DATA GOVERNANCE & QUALITY VALIDATION SUITE (DuckDB SQL)
-- Modeled on DMBOK & SAP Information Steward Validation Dimensions:
--   1. Referential Integrity
--   2. Domain & Business Rule Validity
--   3. Completeness & Statistical Disclosure Suppression ([u]) Profiling
--   4. Cross-Release Freshness & Baseline Drift
-- ============================================================================

-- Loading silver layer tables as views
CREATE OR REPLACE VIEW dim_la AS
SELECT * FROM read_csv_auto('data/processed/dim_local_authority.csv');

CREATE OR REPLACE VIEW ownership_2025 AS
SELECT * FROM read_csv_auto('data/processed/silver_ownership_2025_council.csv');

CREATE OR REPLACE VIEW shs_all AS
SELECT '01_neighbourhood_rating' AS domain, * FROM read_csv_auto('data/processed/silver_shs_01_neighbourhood_rating.csv')
UNION ALL
SELECT '02_neighbourhood_strengths', * FROM read_csv_auto('data/processed/silver_shs_02_neighbourhood_strengths.csv')
UNION ALL
SELECT '03_community_belonging', * FROM read_csv_auto('data/processed/silver_shs_03_community_belonging.csv')
UNION ALL
SELECT '04_mutual_aid', * FROM read_csv_auto('data/processed/silver_shs_04_mutual_aid.csv')
UNION ALL
SELECT '05_neighbourhood_problems', * FROM read_csv_auto('data/processed/silver_shs_05_neighbourhood_problems.csv')
UNION ALL
SELECT '06_perceived_safety', * FROM read_csv_auto('data/processed/silver_shs_06_perceived_safety.csv')
UNION ALL
SELECT '07_social_contact', * FROM read_csv_auto('data/processed/silver_shs_07_social_contact.csv')
UNION ALL
SELECT '08_loneliness', * FROM read_csv_auto('data/processed/silver_shs_08_loneliness.csv');

CREATE OR REPLACE VIEW legacy_ownership_assets AS
SELECT * FROM read_csv_auto('data/rawdata/Community-ownership-number-of-land-parcel-assets.csv');

CREATE OR REPLACE VIEW legacy_belonging AS
SELECT * FROM read_csv_auto('data/rawdata/Community-belonging-SHS.csv');


-- ----------------------------------------------------------------------------
-- RULE 1: REFERENTIAL INTEGRITY & GEOGRAPHY COVERAGE
-- Assert all 33 canonical geographies exist in Ownership & every SHS domain
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE audit_rule_summary AS
SELECT
    'RI-01' AS rule_id,
    'Referential Integrity' AS dimension,
    'Ownership 2025 covers all 33 canonical geographies (32 Councils + Scotland)' AS rule_description,
    COUNT(*) AS records_checked,
    SUM(CASE WHEN o.geography_code IS NULL THEN 1 ELSE 0 END) AS failed_records,
    CASE WHEN SUM(CASE WHEN o.geography_code IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END AS status
FROM dim_la d
LEFT JOIN ownership_2025 o ON d.geography_code = o.geography_code

UNION ALL

SELECT
    'RI-02',
    'Referential Integrity',
    'Zero orphaned geography_code keys in SHS 2025 Silver tables',
    COUNT(*),
    SUM(CASE WHEN d.geography_code IS NULL THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN d.geography_code IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM shs_all s
LEFT JOIN dim_la d ON s.geography_code = d.geography_code

UNION ALL

-- ----------------------------------------------------------------------------
-- RULE 2: DOMAIN & BUSINESS LOGIC VALIDITY
-- ----------------------------------------------------------------------------
SELECT
    'DM-01',
    'Domain Validity',
    'Asset count >= Community Group count in every Local Authority',
    COUNT(*),
    SUM(CASE WHEN asset_count < group_count THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN asset_count < group_count THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM ownership_2025

UNION ALL

SELECT
    'DM-02',
    'Domain Validity',
    'Percentage of community-owned land area falls within valid bounds (0% to 100%)',
    COUNT(*),
    SUM(CASE WHEN pct_land_area < 0 OR pct_land_area > 1 THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN pct_land_area < 0 OR pct_land_area > 1 THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM ownership_2025

UNION ALL

SELECT
    'DM-03',
    'Domain Validity',
    'SHS 2025 survey proportions fall within [0, 1] (excluding Base sample counts)',
    COUNT(*),
    SUM(CASE WHEN numeric_value < 0 OR numeric_value > 1 THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN numeric_value < 0 OR numeric_value > 1 THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM shs_all
WHERE is_suppressed = FALSE
  AND LOWER(breakdown_category) != 'base'
  AND LOWER(indicator_item) NOT LIKE 'base%'

UNION ALL

-- ----------------------------------------------------------------------------
-- RULE 3: COMPLETENESS & UNEXPLAINED NULLS
-- Every non-suppressed SHS cell must parse to a valid numeric value
-- ----------------------------------------------------------------------------
SELECT
    'CM-01',
    'Completeness',
    'Zero unparsed/unexplained NULLs in non-suppressed SHS 2025 cells',
    COUNT(*),
    SUM(CASE WHEN is_suppressed = FALSE AND numeric_value IS NULL THEN 1 ELSE 0 END),
    CASE WHEN SUM(CASE WHEN is_suppressed = FALSE AND numeric_value IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM shs_all

UNION ALL

-- ----------------------------------------------------------------------------
-- RULE 4: TIMELINESS / PORTAL FRESHNESS LAG
-- Compare data.gov.scot CSV max reference year against 2025 departmental release
-- ----------------------------------------------------------------------------
SELECT
    'TM-01',
    'Timeliness & Freshness',
    'data.gov.scot Belonging CSV aligns with latest 2025 departmental release',
    1,
    CASE WHEN MAX(DateCode) < 2025 THEN 1 ELSE 0 END,
    CASE WHEN MAX(DateCode) < 2025 THEN 'WARN (Lag: ' || CAST(2025 - MAX(DateCode) AS VARCHAR) || ' yrs)' ELSE 'PASS' END
FROM legacy_belonging

UNION ALL

SELECT
    'TM-02',
    'Timeliness & Freshness',
    'data.gov.scot Ownership CSV aligns with latest 2025 departmental release',
    1,
    CASE WHEN MAX(DateCode) < 2025 THEN 1 ELSE 0 END,
    CASE WHEN MAX(DateCode) < 2025 THEN 'WARN (Lag: ' || CAST(2025 - MAX(DateCode) AS VARCHAR) || ' yrs)' ELSE 'PASS' END
FROM legacy_ownership_assets;


-- ----------------------------------------------------------------------------
-- DIAGNOSTIC VIEW A: STATISTICAL DISCLOSURE SUPPRESSION ([u]) BY SHS DOMAIN
-- Quantifies where small sample sizes obscure subgroup visibility
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE audit_suppression_by_domain AS
SELECT
    domain,
    COUNT(*) AS total_cells,
    SUM(CASE WHEN is_suppressed THEN 1 ELSE 0 END) AS suppressed_cells,
    ROUND(100.0 * SUM(CASE WHEN is_suppressed THEN 1 ELSE 0 END) / COUNT(*), 2) AS suppression_pct
FROM shs_all
GROUP BY domain
ORDER BY suppression_pct DESC;


-- ----------------------------------------------------------------------------
-- DIAGNOSTIC VIEW B: COUNCILS WITH HIGHEST SUBGROUP SUPPRESSION BLIND SPOTS
-- ----------------------------------------------------------------------------
CREATE OR REPLACE TABLE audit_suppression_by_council AS
SELECT
    geography_code,
    geography_name,
    COUNT(*) AS total_cells,
    SUM(CASE WHEN is_suppressed THEN 1 ELSE 0 END) AS suppressed_cells,
    ROUND(100.0 * SUM(CASE WHEN is_suppressed THEN 1 ELSE 0 END) / COUNT(*), 2) AS suppression_pct
FROM shs_all
WHERE geography_type = 'Council Areas'
GROUP BY geography_code, geography_name
ORDER BY suppression_pct DESC
LIMIT 10;
