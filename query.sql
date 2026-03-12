-- Total rows
SELECT COUNT(*) AS total_rows
FROM read_csv_auto('Data.csv');

-- Rows with DONE status
SELECT *
FROM read_csv_auto('Data.csv')
WHERE SCRAPING_STATUS = 'DONE';

-- Count by status
SELECT SCRAPING_STATUS, COUNT(*) AS total
FROM read_csv_auto('Data.csv')
GROUP BY SCRAPING_STATUS;

DESCRIBE SELECT * FROM read_csv_auto('Data.csv');