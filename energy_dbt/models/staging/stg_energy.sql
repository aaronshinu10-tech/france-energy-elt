SELECT
    code_insee_region::TEXT AS region_code,
    libelle_region::TEXT AS region_name,
    date_heure::TIMESTAMP AS recorded_at,
    DATE(date_heure::TIMESTAMP) AS recorded_date,
    COALESCE(consommation::NUMERIC, 0) AS consumption_mw,
    COALESCE(nucleaire::NUMERIC, 0) AS nuclear_mw,
    COALESCE(eolien::NUMERIC, 0) AS wind_mw,
    COALESCE(solaire::NUMERIC, 0) AS solar_mw,
    COALESCE(hydraulique::NUMERIC, 0) AS hydro_mw,
    COALESCE(thermique::NUMERIC, 0) AS thermal_mw
FROM {{ source('french_energy_source', 'french_energy_raw') }}
WHERE code_insee_region IS NOT NULL