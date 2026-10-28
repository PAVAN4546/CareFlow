select *
from {{ ref('mart_careflow_kpis') }}
where
    total_patients < 0
    or total_events < 0
    or retriage_events < 0
    or patients_with_retriage < 0
    or registration_events < 0
    or doctor_consultation_events < 0
    or discharge_events < 0
    or patients_with_retriage > total_patients
    or retriage_events < patients_with_retriage
    or retriage_rate_pct != round(
        safe_divide(patients_with_retriage, total_patients) * 100,
        2
    )
