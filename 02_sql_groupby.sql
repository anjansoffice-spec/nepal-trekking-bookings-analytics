--Q8 — Cancellation rate by channel: noo where use, show channel,total bookings , cancelled bookings,cancellation rate% sort by highest
SELECT 
booking_channel,
COUNT(*) AS total_bookings,
SUM(CASE WHEN status ='Cancelled' THEN 1 ELSE 0 END) AS cancelled_bookings,
ROUND
(100*SUM(CASE WHEN status = 'Cancelled' THEN 1 ELSE 0 END)/COUNT(*),2) AS cancelled_rate_percent
FROM bookings
GROUP BY booking_channel
ORDER BY cancelled_rate_percent DESC;