SELECT * FROM public.books
LIMIT 100; 

SELECT COUNT(*) as book_rows_counter FROM books; 

CREATE TABLE summary AS 
SELECT year, 
COUNT(*) AS book_count, 
ROUND(AVG(CASE 
 WHEN price LIKE '$%' THEN CAST(REPLACE(price, '$', '') AS NUMERIC)

 WHEN price LIKE '€%' THEN CAST(REPLACE(price, '€', '') AS NUMERIC) * 1.2 END), 2) AS avg_price_usd
FROM books
GROUP BY year;

SELECT * FROM summary 
ORDER BY avg_price_usd DESC;

SELECT COUNT(*) as summary_rows_counter FROM summary