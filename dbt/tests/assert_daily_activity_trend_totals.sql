with source_totals as (

    select count(*) as source_events
    from {{ ref('stg_patient_events') }}

),

daily_totals as (

    select
        sum(total_events) as daily_events,

        sum(
            registration_events
            + triage_events
            + doctor_consultation_events
            + lab_test_events
            + x_ray_events
            + retriage_events
            + treatment_events
            + discharge_events
        ) as activity_events

    from {{ ref('mart_daily_activity_trend') }}

)

select
    source_events,
    daily_events,
    activity_events

from source_totals
cross join daily_totals

where source_events != daily_events
   or source_events != activity_events