{{ config(materialized='table') }}

SELECT
    activity_name,
    COUNT(*) AS total_events,
    COUNT(DISTINCT case_id) AS unique_patients
FROM {{ ref('stg_patient_events') }}
GROUP BY activity_name
