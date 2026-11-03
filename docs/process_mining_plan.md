CareFlow Process Mining Plan



Objective



Analyze synthetic emergency department patient event logs to understand patient journeys and identify potential process bottlenecks.



Input Data



File: "data/raw/patient\_events.csv"



Required columns:



\- Event\_ID

\- Case\_ID

\- Activity\_Name

\- Timestamp

\- Department

\- Doctor\_ID

\- Paperwork\_Status



Planned Analysis



1\. Activity frequency and event counts.

2\. Patient journey sequences ordered by timestamp.

3\. Activity-to-activity transition counts.

4\. Re-triage frequency and affected patient cases.

5\. Elapsed time between consecutive activities.



Planned Outputs



\- "outputs/activity\_counts.csv"

\- "outputs/patient\_journeys.csv"

\- "outputs/activity\_transitions.csv"

\- "outputs/retriage\_analysis.csv"



Validation



Check for missing required columns, invalid timestamps, duplicate event IDs, and correctly ordered patient events.



Power BI Integration



Provide CSV outputs for dashboard visualizations and KPI validation.



Limitations



The dataset is synthetic. Elapsed time between recorded activities is not necessarily actual patient waiting time.

