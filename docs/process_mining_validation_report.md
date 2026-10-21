# Process Mining Validation Report

## Validation Date
2026-10-21

## Input Dataset
- File: `data/raw/patient_events.csv`
- Total events: 5,952
- Unique patient cases: 1,000
- Unique event IDs: 5,952
- Activity categories: 8

## Generated Outputs
- `outputs/activity_counts.csv`
- `outputs/activity_transitions.csv`
- `outputs/patient_journeys.csv`
- `outputs/retriage_analysis.csv`

## Re-Triage Analysis
The observed synthetic dataset contains 245 re-triage events:
- Following Doctor Consultation: 123
- Following Lab Test: 95
- Following X-Ray: 27

## Limitations
This project uses simulated patient-event data. The findings are intended for demonstrating process mining and must not be interpreted as real hospital performance measurements. Timestamp differences are not necessarily actual patient waiting times.

## Validation Status
The process-mining script ran and displayed re-triage analysis. The input dataset counts and presence of all four output files were verified. Detailed validation of each output file's contents remains to be completed.
