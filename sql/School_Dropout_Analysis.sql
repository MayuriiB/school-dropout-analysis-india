CREATE DATABASE IF NOT EXISTS school_dropout_analysis;
USE school_dropout_analysis;
SELECT DATABASE();
CREATE TABLE IF NOT EXISTS dropout_rates (
    state_ut VARCHAR(100),
    primary_2022_23 DECIMAL(5,2),
    upper_primary_2022_23 DECIMAL(5,2),
    secondary_2022_23 DECIMAL(5,2),
    primary_2023_24 DECIMAL(5,2),
    upper_primary_2023_24 DECIMAL(5,2),
    secondary_2023_24 DECIMAL(5,2)
);
DESCRIBE dropout_rates;
SELECT COUNT(*) FROM dropout_rates;
CREATE TABLE IF NOT EXISTS gender_dropout (
    state_ut VARCHAR(100),
    primary_boys DECIMAL(5,2),
    primary_girls DECIMAL(5,2),
    primary_total DECIMAL(5,2),
    upper_primary_boys DECIMAL(5,2),
    upper_primary_girls DECIMAL(5,2),
    upper_primary_total DECIMAL(5,2),
    secondary_boys DECIMAL(5,2),
    secondary_girls DECIMAL(5,2),
    secondary_total DECIMAL(5,2)
);
Show tables;
SELECT COUNT(*) FROM gender_dropout;
-- QUERY 1: JOIN Analysis – Secondary Dropout and Gender Gap
SELECT
    d.state_ut,
    d.secondary_2023_24,
    g.secondary_boys,
    g.secondary_girls,
    (g.secondary_boys - g.secondary_girls) AS secondary_gender_gap
FROM dropout_rates d
INNER JOIN gender_dropout g
    ON d.state_ut = g.state_ut
WHERE d.state_ut <> 'India'
ORDER BY secondary_gender_gap DESC;
-- QUERY 2: Identify States with High Secondary Dropout and Gender Gaps

SELECT
    d.state_ut,
    d.secondary_2023_24,
    g.secondary_boys,
    g.secondary_girls,
    (g.secondary_boys - g.secondary_girls) AS gender_gap
FROM dropout_rates d
INNER JOIN gender_dropout g
    ON d.state_ut = g.state_ut
WHERE d.state_ut <> 'India'
  AND d.secondary_2023_24 > 14.1
  AND (g.secondary_boys - g.secondary_girls) > 3.14
ORDER BY d.secondary_2023_24 DESC;
-- QUERY 3: Compare Average Dropout Rates Across Education Levels
SELECT
    AVG(primary_2023_24) AS avg_primary_dropout,
    AVG(upper_primary_2023_24) AS avg_upper_primary_dropout,
    AVG(secondary_2023_24) AS avg_secondary_dropout
FROM dropout_rates
WHERE state_ut <> 'India';
-- QUERY 4: Rank States by Secondary Dropout Rate

SELECT
    state_ut,
    secondary_2023_24
FROM dropout_rates
WHERE state_ut <> 'India'
ORDER BY secondary_2023_24 DESC
LIMIT 10;
-- QUERY 5: Compare Gender Gaps Across Education Levels

SELECT
    state_ut,
    (primary_boys - primary_girls) AS primary_gender_gap,
    (upper_primary_boys - upper_primary_girls) AS upper_primary_gender_gap,
    (secondary_boys - secondary_girls) AS secondary_gender_gap
FROM gender_dropout
WHERE state_ut <> 'India'
ORDER BY secondary_gender_gap DESC;
-- QUERY 6: Identify States for Further Policy Investigation

SELECT
    d.state_ut,
    d.secondary_2023_24,
    g.secondary_gender_gap
FROM dropout_rates d
INNER JOIN (
    SELECT
        state_ut,
        (secondary_boys - secondary_girls) AS secondary_gender_gap
    FROM gender_dropout
) g
    ON d.state_ut = g.state_ut
WHERE d.state_ut <> 'India'
  AND d.secondary_2023_24 > 14.1
  AND g.secondary_gender_gap > 0
ORDER BY d.secondary_2023_24 DESC;
-- FINAL CHECK: Verify Imported Records

SELECT COUNT(*) AS dropout_records
FROM dropout_rates;

SELECT COUNT(*) AS gender_records
FROM gender_dropout;