
-- Question: Which dark-store clusters have the weakest SLA in each city?

WITH cluster_sla AS (
    SELECT
        city,
        cluster,
        COUNT(*) AS total_orders,

        SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END)
            AS late_orders,

        ROUND(
            100.0 * SUM(
                CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END
            ) / COUNT(*), 2
        ) AS sla_compliance

    FROM orders_clean
    WHERE status = 'delivered'
    GROUP BY city, cluster
),

ranked_clusters AS (
    SELECT *,
        DENSE_RANK() OVER (
            PARTITION BY city
            ORDER BY sla_compliance ASC
        ) AS cluster_rank
    FROM cluster_sla
)

SELECT *
FROM ranked_clusters
ORDER BY city, cluster_rank;
