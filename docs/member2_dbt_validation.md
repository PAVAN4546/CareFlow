# CareFlow Member 2 - dbt Validation Report

## Project
- dbt project: careflow
- Adapter: BigQuery
- Analytics dataset: careflow_analytics

## Final Validation Results
- dbt models discovered: 6
- Data tests: 40 passed
- Data test failures: 0
- Models successfully executed: 6
- Model execution errors: 0
- Skipped operations: 0

## Models
1. stg_patient_events
2. int_patient_journeys
3. int_retriage_analysis
4. mart_activity_summary
5. mart_daily_activity_trend
6. mart_careflow_kpis

## Commands Verified
- dbt debug --project-dir .\dbt
- dbt compile --project-dir .\dbt
- dbt test --project-dir .\dbt
- dbt run --project-dir .\dbt

## BigQuery Execution
- Staging and intermediate models created successfully.
- Three analytical tables created successfully.
- mart_daily_activity_trend contains 31 rows.
- All six models completed without errors.

## Outcome
The dbt project successfully connected to BigQuery, compiled,
passed all 40 data tests, and executed all six models.

Note: The project uses synthetic CareFlow event data.
