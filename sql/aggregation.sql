-- Monthly totals
SELECT strftime('%Y-%m', date) AS month, SUM(new_cases)
FROM covid_daily
GROUP BY month;


SELECT strftime('%Y-%m', date) AS month, SUM(new_deaths)
FROM covid_daily
GROUP BY month;