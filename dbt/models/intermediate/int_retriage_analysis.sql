with patient_events as (

    select
        event_id,
        case_id,
        activity_name,
        event_timestamp,
        department,
        paperwork_status,
        event_sequence,
        previous_activity,
        lag(paperwork_status) over (
            partition by case_id
            order by event_timestamp, event_id
        ) as previous_paperwork_status,
        lag(event_timestamp) over (
            partition by case_id
            order by event_timestamp, event_id
        ) as previous_event_timestamp

    from {{ ref('int_patient_journeys') }}

),

retriage_events as (

    select
        event_id,
        case_id,
        activity_name,
        event_timestamp,
        department,
        paperwork_status,
        event_sequence,
        previous_activity,
        previous_paperwork_status,
        previous_event_timestamp,

        timestamp_diff(
            event_timestamp,
            previous_event_timestamp,
            minute
        ) as minutes_since_previous_event

    from patient_events
    where lower(trim(activity_name)) = 're-triage'

)

select *
from retriage_events