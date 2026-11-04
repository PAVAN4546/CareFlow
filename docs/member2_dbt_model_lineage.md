# CareFlow – dbt Model Lineage

## Project Overview
The dbt pipeline transforms synthetic patient event data into analytical models for healthcare process analysis.

## Staging Models
- stg_patient_events: Standardizes the source patient event records.

## Intermediate Models
- int_patient_journeys: Organizes patient activity journeys.
- int_retriage_analysis: Identifies and analyzes Re-Triage activity.

## Mart Models
- mart_activity_summary: Summarizes activity-level metrics.
- mart_daily_activity_trend: Summarizes activity trends by date.
- mart_careflow_kpis: Provides consolidated project KPIs.

## Validation Results
- dbt models executed: 6
- dbt tests passed: 40
- Warnings: 0
- Errors: 0

## Analytical Purpose
The resulting models support dashboard reporting, activity analysis, patient journey analysis and Re-Triage monitoring.

## Important
All project patient event data is simulated. Analytical outputs should not be interpreted as actual hospital operational performance.
