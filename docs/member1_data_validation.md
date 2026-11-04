# Member 1 — Data Validation Results

## Validation Summary

* Dataset: data/raw/patient\_events.csv
* Total events: 5,952
* Unique patient cases: 1,000
* Unique event IDs: 5,952
* Duplicate event IDs: 0
* Missing required columns: None
* Automated tests: 27 passed

## Activity Counts

|Activity|Events|
|-|-:|
|Doctor Consultation|1,245|
|Registration|1,000|
|Triage|1,000|
|Treatment|1,000|
|Discharge|1,000|
|Lab Test|367|
|Re-Triage|245|
|X-Ray|95|

## Doctor ID Quality

* Missing Doctor\_ID values: 3,462
* Doctor Consultation events missing Doctor\_ID: 0
* Missing Doctor\_ID values in other activities require review against the activity rules.

## Report Generation

* Report script: python/data\_quality\_report.py
* Output: outputs/data\_quality\_summary.csv
* Metrics generated: 33

The dataset validation and automated tests passed. Missing Doctor\_ID values should not be filled with invented IDs; their acceptability depends on the activity-specific data rules.

\## Final Data Validation Results — 03 November 2026



\### Dataset Summary

\- Total events: 5,952

\- Unique patient cases: 1,000

\- Unique event IDs: 5,952

\- Duplicate event IDs: 0

\- Activities: 8

\- Missing required columns: 0

\- Re-Triage events: 245



\### Data Quality

\- Data validation: PASSED

\- Doctor IDs during Doctor Consultation: 100% complete

\- Doctor IDs during Treatment: 100% complete

\- Doctor IDs during Re-Triage: 100% complete



\### Automated Testing

\- Total tests: 29

\- Passed: 29

\- Failed: 0



Two non-blocking timestamp-related warnings were observed during testing.

