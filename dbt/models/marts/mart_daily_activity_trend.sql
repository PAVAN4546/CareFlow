{{ config(materialized='table') }}

select
    date(event_timestamp) as activity_date,

    count(*) as total_events,

    count(distinct case_id) as unique_patients,

    countif(lower(trim(activity_name)) = 'registration')
        as registration_events,

    countif(lower(trim(activity_name)) = 'triage')
        as triage_events,

    countif(lower(trim(activity_name)) = 'doctor consultation')
        as doctor_consultation_events,

    countif(lower(trim(activity_name)) = 'lab test')
        as lab_test_events,

    countif(lower(trim(activity_name)) = 'x-ray')
        as x_ray_events,

    countif(lower(trim(activity_name)) = 're-triage')
        as retriage_events,

    countif(lower(trim(activity_name)) = 'treatment')
        as treatment_events,

    countif(lower(trim(activity_name)) = 'discharge')
        as discharge_events

from {{ ref('int_patient_journeys') }}

group by activity_date