# \# CareFlow Dashboard Specification

#

# \## 1. Project Overview

#

# \*\*Project:\*\* CareFlow â€” Clinical Pathway Process Mining

# \*\*Domain:\*\* Healthcare Operations and Process Analytics

# \*\*Dashboard Platform:\*\* Microsoft Power BI

# \*\*Dataset:\*\* Synthetic patient event data

#

# The dashboard is designed to analyze Emergency Department patient journeys, activity distributions, process transitions, Re-Triage patterns, and potential bottlenecks.

#

# This specification preserves the original dashboard requirements and records their current implementation status.

#

# \---

#

# \## 2. Dashboard Requirements and Implementation

#

# \### Page 1 â€” Executive Overview

#

# \*\*Original requirements:\*\*

# \- Total unique patients.

# \- Total events.

# \- Average patient journey duration.

# \- Re-Triage rate.

# \- Patient volume over time.

# \- Department breakdown.

#

# \*\*Initial visual design:\*\*

# \- KPI cards for unique patients, total events, average journey duration, and Re-Triage rate.

# \- Line chart for patient cases by start date.

# \- Bar chart for event count by department.

# \- Bar chart for event count by activity.

# \- Date, department, and activity slicers.

#

# \*\*Current implementation:\*\*

#

# \- Total Patients KPI.

# \- Total Events KPI.

# \- Re-Triage Events KPI.

# \- Re-Triage Rate KPI.

# \- Average Journey Duration KPI.

# \- Activity distribution and patient summary visuals.

#

# \*\*Remaining verification:\*\*

# \- Confirm patient volume trend.

# \- Confirm department breakdown.

# \- Review available slicers and their interactions.

#

# \### Page 2 â€” Patient Journey

#

# \*\*Original requirements:\*\*

# \- Directly-follows process graph.

# \- Transition counts.

# \- Common patient pathways.

# \- Re-Triage identification.

#

# \*\*Initial visual design:\*\*

# \- Process-flow visual showing activity transitions and transition counts.

# \- Bar chart for most frequent directly-follows transitions.

# \- Table of common activity sequences by patient case.

# \- Table of patient cases containing Re-Triage.

# \- Department, date, and activity slicers.

#

# \*\*Current implementation:\*\*

# \- Patient case selector.

# \- Patient Activity Sequence visual.

# \- Patient event details table.

# \- Patient Re-Triage Status.

#

# \*\*Remaining verification:\*\*

# \- Confirm chronological event ordering.

# \- Verify patient-level filtering.

# \- Confirm whether the original directly-follows process graph and common pathway table are required in the final report.

#

# \### Page 3 â€” Bottleneck Analysis

#

# \*\*Original requirements:\*\*

# \- Average elapsed time between activities.

# \- Median elapsed time between activities.

# \- Most frequent transitions.

# \- Repeated activity analysis.

# \- Paperwork-related Re-Triage analysis.

#

# \*\*Initial visual design:\*\*

# \- Bar chart for average and median elapsed time between consecutive activities.

# \- Table of transitions ranked by elapsed time.

# \- Bar chart for repeated activities by case.

# \- Table of Re-Triage cases grouped by Paperwork\_Status.

#

# \*\*Current implementation:\*\*

# \- Recorded Transitions KPI.

# \- Unique Transition Types KPI.

# \- Re-Triage Transition Types KPI.

# \- Total Patient Cases KPI.

# \- Top 5 Process Bottlenecks by P90 elapsed time.

# \- Re-Triage Transition Patterns.

# \- Patient Process Flow â€” Transition Frequency.

# \- Average Elapsed Time Between Activities.

#

# \*\*Remaining verification:\*\*

# \- Confirm whether median elapsed time is required in the final report.

# \- Confirm repeated activity analysis.

# \- Confirm paperwork-related Re-Triage analysis.

# \- Review all chart labels and filter interactions.

#

# \*\*Interpretation requirement:\*\* Timestamp differences must be described as elapsed time between recorded events, not verified hospital waiting time.

#

# \### Page 4 â€” Process Discovery

#

# \*\*Original requirements:\*\*

# \- Conforming versus non-conforming cases.

# \- Deviation reasons.

# \- Unexpected activity sequences.

# \- Case-level drill-through.

#

# \*\*Initial visual design:\*\*

# \- KPI cards for conforming and non-conforming cases.

# \- Bar chart for deviation categories.

# \- Table of unexpected activity sequences and affected case IDs.

# \- Case-level drill-through showing ordered activities and timestamps.

# \- Documented expected pathway and deviation rules.

#

# \*\*Current implementation:\*\*

# The report page has been renamed to \*\*Process Discovery\*\*.

#

# Current features:

# \- Start Activities KPI.

# \- End Activities KPI.

# \- Cases Started KPI.

# \- Cases Completed KPI.

# \- Start Activity Summary.

# \- End Activity Summary.

# \- Process Discovery Summary.

#

# PM4Py discovery results are used to identify start activities, end activities, and directly-follows transitions.

#

# \*\*Important:\*\* Formal conformance analysis is not currently implemented. It requires an agreed expected pathway and documented deviation rules. Do not report conforming or non-conforming case counts until those rules are defined and implemented.

#

# \---

#

# \## 3. Data and Privacy Requirements

#

# \- Use synthetic patient data only.

# \- Do not use identifiable real patient records.

# \- Validate KPI calculations against Python and SQL outputs.

# \- Do not interpret elapsed time between event timestamps as measured waiting time.

# \- Document simulation assumptions and limitations.

# \- Do not publish placeholder values as actual project findings.

#

# \---

#

# \## 4. KPI Definitions

#

# 1\. \*\*Unique patients/cases:\*\* Distinct count of `Case\_ID`.

# 2\. \*\*Total events:\*\* Count of `Event\_ID` after validation.

# 3\. \*\*Average patient journey duration:\*\* For each `Case\_ID`, calculate the difference between its maximum and minimum valid `Timestamp`; then average across cases. State the unit and handling of invalid timestamps.

# 4\. \*\*Re-Triage rate:\*\* Distinct cases containing at least one Re-Triage event divided by all valid distinct cases, multiplied by 100.

# 5\. \*\*Patient volume over time:\*\* Count distinct cases by their first event date.

# 6\. \*\*Activity distribution:\*\* Count events grouped by `Activity\_Name`.

# 7\. \*\*Elapsed time between activities:\*\* Difference between consecutive event timestamps within each `Case\_ID`, after chronological sorting. Do not label this as actual waiting time.

# 8\. \*\*Conformance rate:\*\* Calculate only after the expected pathway and deviation rules have been agreed and documented.

# 9\. \*\*Transition frequency:\*\* Count consecutive activity pairs grouped by source and destination activities.

# 10\. \*\*P90 elapsed time:\*\* The 90th percentile of recorded elapsed intervals for a transition type.

#

# \---

#

# \## 5. Data Preparation and Validation

#

# \- Confirm data types for all seven agreed columns.

# \- Sort events by `Case\_ID` and `Timestamp` for journey analysis.

# \- Validate that `Event\_ID` is unique and required fields are present.

# \- Treat missing `Doctor\_ID` values according to activity context; do not automatically classify them as errors.

# \- Validate Power BI KPI calculations against Python and SQL results when those outputs are available.

# \- Use synthetic data only and document simulation assumptions.

# \- Confirm that event totals and patient counts agree across data processing stages.

# \- Validate generated Power BI export datasets before refreshing the report.

# \- Do not publish placeholder values as actual project findings.

#

# \---

#

# \## 6. Implementation Status

#

# The current Power BI report contains four pages:

#

# 1\. Executive Overview

# 2\. Patient Journey

# 3\. Bottleneck Analysis

# 4\. Process Discovery

#

# The bottleneck analysis and PM4Py process discovery scripts have been executed successfully against the current synthetic dataset.

#

# The current dataset contains:

# \- 1,000 patient cases.

# \- 5,952 events.

# \- 8 activity categories.

# \- 4,952 recorded consecutive-event transitions.

# \- 12 unique transition types.

#

# The original project requirements remain relevant even where the current dashboard uses a different visual design or analytical approach.

#

# Features not present in the current report must remain identified as pending or not implemented rather than being described as completed.

#

# \---

#

# \## 7. Known Limitations

#

# \- All patient records are synthetic.

# \- Elapsed intervals are not verified hospital waiting times.

# \- Transition patterns do not establish operational causality.

# \- Formal conformance analysis requires a defined reference process.

# \- PM4Py process visualization requires Graphviz for SVG generation.

# \- Final Power BI visual interaction and cross-platform KPI validation must be completed before project handover.

#

# \---

#

# \*\*Project:\*\* CareFlow â€” Clinical Pathway Process Mining

# \*\*Module:\*\* Dashboard Requirements and Implementation

# \*\*Team:\*\* Four-member collaborative project
