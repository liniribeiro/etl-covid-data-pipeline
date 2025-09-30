-- Row count
SELECT COUNT(*) FROM covid_daily;

-- Check for nulls
SELECT COUNT(*) FROM covid_daily WHERE new_cases IS NULL;

-- Check duplicates
SELECT country, date, COUNT(*)
FROM covid_daily
GROUP BY country, date
HAVING COUNT(*) > 1;


-- Check if we have data from dates bigger than today
SELECT * FROM covid_daily WHERE date > CURRENT_DATE;
