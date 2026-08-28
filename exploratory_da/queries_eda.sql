-- Check the Space X Table
SELECT *
FROM "spacex-tbl"
LIMIT 10;

-- Display the names of the unique launch sites
SELECT
    DISTINCT(Launch_Site)
FROM "spacex-tbl";

-- Display launch sites that has 'CCA' substring
SELECT *
FROM "spacex-tbl"
WHERE "Launch_Site" LIKE '%CCA%'
LIMIT 5;

-- Display the total payload mass carried by boosters launched by NASA (CRS)
SELECT
    SUM("PAYLOAD_MASS__KG_") AS total_payload_mass
FROM "spacex-tbl"
WHERE "Customer" = 'NASA (CRS)';

-- Avg payload mass with booster versions of F9 v1.1
SELECT
    AVG("PAYLOAD_MASS__KG_") AS avg_payload_mass
FROM "spacex-tbl"
WHERE "Booster_Version" = 'F9 v1.1';

-- List the date when the first succesful landing outcome in ground pad was acheived.
SELECT 
    MIN("Date") AS first_successful_landing
FROM "spacex-tbl"
WHERE "Landing_Outcome" = 'Success (ground pad)';

-- List the names of the boosters which have success in drone ship and 
-- have payload mass greater than 4000 but less than 6000

-- create a subquery
WITH weights AS (
    SELECT * 
    FROM "spacex-tbl"
    WHERE "PAYLOAD_MASS__KG_" BETWEEN 4000 AND 6000
)

SELECT
    "Booster_Version"
FROM weights
WHERE "Landing_Outcome" = 'Success (drone ship)';

-- List the total number of successful and failure mission outcomes
SELECT
    "Mission_Outcome",
    COUNT(*) AS total_count
FROM "spacex-tbl";

-- List all the booster_versions that have carried the maximum payload mass, 
-- using a subquery with a suitable aggregate function.
SELECT
    "Booster_Version"
FROM "spacex-tbl"
WHERE "PAYLOAD_MASS__KG_" = (
    SELECT MAX("PAYLOAD_MASS__KG_")
    FROM "spacex-tbl"
);

/*
    List the records which will display the month names, failure 
    landing_outcomes in drone ship ,booster versions, launch_site for the months in year 2015.
*/

WITH outcomes AS (
    SELECT
        SUBSTR("Date", 1, 4) AS years,
        SUBSTR("Date", 6, 2) AS months,
        s.Booster_Version,
        s.Launch_Site
    FROM "spacex-tbl" AS s
    WHERE "Landing_Outcome" = 'Failure (drone ship)'
)

SELECT
    o.years,
    CASE months 
        WHEN '01' THEN 'January'
        WHEN '04' THEN 'April'
    END AS month_names,
    o.Booster_Version,
    o.Launch_Site
FROM outcomes AS o
WHERE o.years = '2015';


/*
    Rank the count of landing outcomes (such as Failure (drone ship) or Success (ground pad)) 
    between the date 2010-06-04 and 2017-03-20, in descending order.
*/

SELECT
    s.Landing_Outcome,
    COUNT(s.Landing_Outcome) as outcome_count,
    DENSE_RANK() OVER(ORDER BY COUNT(s.Landing_Outcome) DESC) as count_rank
FROM "spacex-tbl" AS s
WHERE s.Date BETWEEN '2010-06-04' AND '2017-03-20'
GROUP BY s.Landing_Outcome;