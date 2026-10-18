with patient_summary as (

    select
        count(distinct case_id) as total_patients,
        count(*) as total_events
    from {{ ref('int_patient_journeys') }}

),

retriage_summary as (

    select
        count(*) as retriage_events,
        count(distinct case_id) as patients_with_retriage
    from {{ ref('int_retriage_analysis') }}

),

activity_summary as (

    select
        countif(
            lower(trim(activity_name)) = 'discharge'
        ) as discharge_events,
        countif(
            lower(trim(activity_name)) = 'doctor consultation'
        ) as doctor_consultation_events,
        countif(
            lower(trim(activity_name)) = 'registration'
        ) as registration_events
    from {{ ref('int_patient_journeys') }}

)

select
    p.total_patients,
    p.total_events,
    r.retriage_events,
    r.patients_with_retriage,
    a.registration_events,
    a.doctor_consultation_events,
    a.discharge_events
from patient_summary p
cross join retriage_summary r
cross join activity_summary a