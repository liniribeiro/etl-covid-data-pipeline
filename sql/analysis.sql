-- Top 10 countries by deaths
SELECT country, MAX(total_deaths) AS total_deaths
FROM covid_daily
GROUP BY country
ORDER BY total_deaths DESC
LIMIT 10;