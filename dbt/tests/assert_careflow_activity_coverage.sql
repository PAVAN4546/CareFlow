with expected_activities as (
    select activity_name
    from unnest([
        'Registration',
        'Triage',
        'Doctor Consultation',
        'Lab Test',
        'X-Ray',
        'Treatment',
        'Re-Triage',
        'Discharge'
    ]) as activity_name
)

select
    expected.activity_name as missing_activity
from expected_activities as expected
left join {{ ref('mart_activity_summary') }} as actual
    on lower(trim(expected.activity_name)) = lower(trim(actual.activity_name))
where actual.activity_name is null
