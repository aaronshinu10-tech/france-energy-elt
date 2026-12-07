{{ config(materialized='table') }}

WITH base AS (
    SELECT
        region_code,
        recorded_at,
        recorded_date,
        consumption_mw,
        nuclear_mw,
        thermal_mw,
        (wind_mw + solar_mw + hydro_mw) AS renewable_mw,
        CASE 
            WHEN consumption_mw > 0 
            THEN ROUND(((wind_mw + solar_mw + hydro_mw) / consumption_mw) * 100, 2)
            ELSE 0 
        END AS renewable_share_pct
    FROM {{ ref('stg_energy') }}
)

SELECT
    *,
    ROUND(
        AVG(consumption_mw) OVER (
            PARTITION BY region_code 
            ORDER BY recorded_at 
            ROWS BETWEEN 3 PRECEDING AND CURRENT ROW
        ), 2
    ) AS rolling_avg_consumption_mw
FROM base