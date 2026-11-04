# CareFlow - Member 2 dbt Validation Report

Date: 30 October 2026
Branch: member2-dbt

## Validation Summary

- BigQuery raw source: careflow_raw.patient_events
- Total events: 5,952
- Unique patients: 1,000
- Activity types: 8
- dbt models: 5
- Data tests: 27

## Activity Summary

| Activity | Total Events |
|---|---:|
| Discharge | 1000 |
| Doctor Consultation | 1245 |
| Lab Test | 367 |
| Re-Triage | 245 |
| Registration | 1000 |
| Treatment | 1000 |
| Triage | 1000 |
| X-Ray | 95 |

## dbt Models Validated

1. stg_patient_events
2. int_patient_journeys
3. int_retriage_analysis
4. mart_activity_summary
5. mart_careflow_kpis

## Build Results

Command: dbt build --project-dir .\dbt

- PASS: 32
- WARN: 0
- ERROR: 0
- SKIP: 0
- Total: 32

All five models were built successfully and all 27 data tests passed.

## Git

Branch: member2-dbt
Validation completed successfully on 30 October 2026.
