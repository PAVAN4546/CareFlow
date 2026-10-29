# CareFlow Member 2 - dbt Validation Report

## Project
- dbt project: careflow
- Adapter: BigQuery
- Analytics dataset: careflow_analytics

## Validation Results
- dbt models discovered: 5
- Data tests: 27 passed
- Total build operations: 32
- Build errors: 0
- Skipped operations: 0

## Models
1. stg_patient_events
2. int_patient_journeys
3. int_retriage_analysis
4. mart_activity_summary
5. mart_careflow_kpis

## Commands Verified
- dbt debug --project-dir .\dbt
- dbt parse --project-dir .\dbt
- dbt compile --project-dir .\dbt
- dbt build --project-dir .\dbt

## Outcome
The dbt build completed successfully against the configured
BigQuery project. The models and their associated tests passed.

Note: The project uses synthetic CareFlow event data.
