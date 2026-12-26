SELECT
  b.booking_id,
  b.trek_name,
  t.region,
  t.duration_days,
  b.revenue_npr
FROM bookings AS b
JOIN treks AS t
  ON b.trek_name = t.trek_name
WHERE b.status = 'Completed'
ORDER BY b.revenue_npr DESC
LIMIT 5;