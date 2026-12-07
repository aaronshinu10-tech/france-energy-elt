{{ config(materialized='table') }}

SELECT DISTINCT
    region_code,
    region_name
FROM {{ ref('stg_energy') }}