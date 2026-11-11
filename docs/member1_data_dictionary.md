# CareFlow – Data Dictionary

## Dataset Overview
- Patient cases: 1,000
- Total events: 5,952
- Unique event IDs: 5,952
- Duplicate event IDs: 0
- Activities: 8

## Dataset Fields
| Field | Description |
|---|---|
| Event_ID | Unique event identifier |
| Case_ID | Patient case identifier |
| Activity_Name | Recorded patient activity |
| Timestamp | Event timestamp |
| Department | Department associated with the event |
| Doctor_ID | Doctor identifier where applicable |
| Paperwork_Status | Paperwork status recorded for the event |

## Data Quality
- Required columns are validated.
- Duplicate event IDs are checked.
- Missing values are reviewed.
- Timestamp and event-log consistency are validated.
- Doctor_ID missing values must be interpreted according to activity requirements.

## Reproducibility
The dataset is synthetically generated for the CareFlow project. Use the project's data generation module and validation scripts to reproduce and verify it.

## Important
This dataset is simulated and does not contain actual hospital patient records.
