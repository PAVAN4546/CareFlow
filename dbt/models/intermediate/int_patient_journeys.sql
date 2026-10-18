with patient_events as (

    select
        event_id,
        case_id,
        activity_name,
        event_timestamp,
        department,
        doctor_id,
        paperwork_status
    from {{ ref('stg_patient_events') }}

),

ordered_events as (

    select
        *,
        row_number() over (
            partition by case_id
            order by event_timestamp, event_id
        ) as event_sequence,

        lag(activity_name) over (
            partition by case_id
            order by event_timestamp, event_id
        ) as previous_activity,

        lead(activity_name) over (
            partition by case_id
            order by event_timestamp, event_id
        ) as next_activity

    from patient_events

)

select *
from ordered_events