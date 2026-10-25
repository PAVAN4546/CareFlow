# CareFlow Dashboard Specification

## Page 1: Executive Overview
- Total Patients
- Total Events
- Re-triage Events
- Re-triage Rate
- Events by Activity

## Page 2: Patient Journey
- Activity sequence by patient case
- First and last recorded activity
- Journey duration in minutes

## Page 3: Bottleneck Analysis
- Events by department
- Re-triage frequency
- Time between consecutive events

## Page 4: Conformance Analysis
- Patient activity sequences
- Missing or unexpected activities
- Re-triage cases

## Data Source
Synthetic dataset: data/raw/patient_events.csv

## Limitations
All data is simulated. Time between events is not necessarily equivalent to actual hospital waiting time.
