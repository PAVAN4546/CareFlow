# CareFlow Metric Definitions

## Verified KPI Mart

Source relation: careflow_analytics.mart_careflow_kpis

| Metric | Verified value | Definition / interpretation |
|---|---:|---|
| Total patients | 1,000 | Patient cases represented in the KPI mart |
| Total events | 5,952 | Total recorded patient events |
| Re-triage events | 245 | Events classified as Re-Triage |
| Patients with re-triage | 245 | Patients counted by the KPI mart as having re-triage |
| Registration events | 1,000 | Events classified as Registration |
| Doctor consultation events | 1,245 | Events classified as Doctor Consultation |
| Discharge events | 1,000 | Events classified as Discharge |

## Derived KPI

Re-triage rate: 24.50%

Calculation: patients with re-triage / total patients * 100

Using the verified results: 245 / 1,000 * 100 = 24.50%.

## Interpretation Notes

- These results come from the current synthetic CareFlow event dataset.
- Event counts and patient counts are different measures, even when their values happen to match.
- Re-triage rate describes the share of represented patient cases with re-triage; it does not establish the cause of re-triage.
- Event-log counts alone do not establish real-world hospital waiting times.
- Revalidate these values after changing the source data or dbt models.
