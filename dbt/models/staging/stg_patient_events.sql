select
    cast(Event_ID as string) as event_id,
    cast(Case_ID as string) as case_id,
    cast(Activity_Name as string) as activity_name,
    safe_cast(Timestamp as timestamp) as event_timestamp,
    cast(Department as string) as department,
    cast(Doctor_ID as string) as doctor_id,
    cast(Paperwork_Status as string) as paperwork_status
from {{ source('careflow_raw', 'patient_events') }}
