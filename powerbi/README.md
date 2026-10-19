\# CareFlow Power BI Dashboard



\## Objective

Visualize synthetic emergency department patient journeys and identify potential process bottlenecks.



\## Planned Dashboard Pages

1\. Executive Overview — patient count, event count, and re-triage KPIs.

2\. Patient Journey — activity sequences and activity transitions.

3\. Bottleneck Analysis — elapsed time between activities and repeated activities.

4\. Conformance Analysis — process deviations after defining expected pathways.



\## Initial Synthetic Dataset KPIs

\- Unique patients: 1,000

\- Total events: 5,952

\- Re-triage events: 245

\- Patients with re-triage: 245



These figures must be validated against the final dataset and analytical models.



\## Data Source

BigQuery dataset: `careflow\_analytics`



\## Current Limitation

BigQuery access permissions may be required before connecting Power BI to the shared dataset.



\## Important Note

All project data is synthetic. Elapsed time between recorded activities should not be described as actual patient waiting time.



