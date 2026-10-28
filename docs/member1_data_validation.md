# Member 1 — Data Validation Results

## Validation Summary

- Dataset: data/raw/patient_events.csv
- Total events: 5,952
- Unique patient cases: 1,000
- Unique event IDs: 5,952
- Duplicate event IDs: 0
- Missing required columns: None
- Automated tests: 27 passed

## Activity Counts

| Activity | Events |
|---|---:|
| Doctor Consultation | 1,245 |
| Registration | 1,000 |
| Triage | 1,000 |
| Treatment | 1,000 |
| Discharge | 1,000 |
| Lab Test | 367 |
| Re-Triage | 245 |
| X-Ray | 95 |

## Doctor ID Quality

- Missing Doctor_ID values: 3,462
- Doctor Consultation events missing Doctor_ID: 0
- Missing Doctor_ID values in other activities require review against the activity rules.

## Report Generation

- Report script: python/data_quality_report.py
- Output: outputs/data_quality_summary.csv
- Metrics generated: 33

The dataset validation and automated tests passed. Missing Doctor_ID values should not be filled with invented IDs; their acceptability depends on the activity-specific data rules.
