
-- Question: Which day-part has the weakest delivery SLA?

SELECT
    CASE
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
            BETWEEN 7 AND 10 THEN 'Morning'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
            BETWEEN 11 AND 14 THEN 'Midday'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
            BETWEEN 15 AND 18 THEN 'Afternoon'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
            BETWEEN 19 AND 21 THEN 'Evening'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER)
            BETWEEN 22 AND 23 THEN 'Night'
    END AS day_part,

    COUNT(*) AS total_orders,

    SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END)
        AS late_orders,

    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS sla_compliance

FROM orders_clean
WHERE status = 'delivered'
GROUP BY day_part
ORDER BY sla_compliance;
