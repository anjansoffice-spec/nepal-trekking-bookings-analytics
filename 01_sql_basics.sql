--completed bookings — minimum, maximum, average revenue, with aliases
SELECT 
MIN (revenue_npr) AS min_revenue,
MAX (revenue_npr) AS max_revenue,
AVG (revenue_npr) AS avg_revenue
FROM bookings
WHERE status = 'Completed';