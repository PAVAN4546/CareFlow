\# CareFlow Metric Definitions



\## Dataset Metrics



\### Total Events

Total number of activity records in the event log.



\### Total Patient Cases

Distinct count of Case\_ID values.



\### Unique Event IDs

Distinct count of Event\_ID values.



\### Duplicate Event IDs

Number of repeated Event\_ID records.



\### Activity Counts

Number of recorded events for each Activity\_Name.



\### Re-Triage Events

Total number of records where Activity\_Name

equals Re-Triage.



\### Re-Triage Cases

Distinct number of Case\_ID values associated

with at least one Re-Triage event.



\### Missing Values

Number of missing or blank values in each column.



\### Doctor ID Completeness

Percentage of records with Doctor\_ID populated

for the relevant activity.



Formula:

(Records with Doctor\_ID / Total activity records) \* 100



\### Process Duration

Time difference between the first and last

activity timestamps for an individual patient case.



\### Waiting Time

Time difference between consecutive patient activities.



\## Current Dataset Baseline



\- Total patient cases: 1000

\- Total events: 5952

\- Unique Event IDs: 5952

\- Duplicate Event IDs: 0

\- Activity types: 8

\- Re-Triage events: 245



Note: These are the previously generated dataset

statistics. Regenerate reports when the dataset changes.

