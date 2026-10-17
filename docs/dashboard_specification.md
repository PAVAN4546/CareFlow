# CareFlow Dashboard Specification

## Page 1: Executive Overview
- Total unique patients
- Total events
- Average patient journey duration
- Re-triage rate
- Patient volume over time
- Department breakdown

## Page 2: Patient Journey
- Directly-follows process graph
- Transition counts
- Common patient pathways
- Re-triage identification

## Page 3: Bottleneck Analysis
- Average elapsed time between activities
- Median elapsed time between activities
- Most frequent transitions
- Repeated activity analysis
- Paperwork-related re-triage analysis

## Page 4: Conformance Analysis
- Conforming versus non-conforming cases
- Deviation reasons
- Unexpected activity sequences
- Case-level drill-through

## Data and Privacy
- Use synthetic patient data only.
- Validate KPI calculations against Python and SQL outputs.
- Do not interpret elapsed time between event timestamps as measured waiting time.
- Document simulation assumptions and limitations.
## Initial Power BI Visual Design

### Page 1: Executive Overview
- KPI cards: unique patients, total events, average journey duration, and re-triage rate.
- Line chart: patient cases by start date.
- Bar chart: event count by department.
- Bar chart: event count by activity.
- Slicers: date, department, and activity.

### Page 2: Patient Journey
- Process-flow visual showing activity transitions and transition counts.
- Bar chart: most frequent directly-follows transitions.
- Table: common activity sequences by patient case.
- Table: patient cases containing Re-Triage.
- Slicers: department, date, and activity.

### Page 3: Bottleneck Analysis
- Bar chart: average and median elapsed time between consecutive activities.
- Table: activity transitions ranked by elapsed time.
- Bar chart: repeated activities by case.
- Table: Re-Triage cases grouped by Paperwork_Status.
- Clearly label timestamp differences as elapsed time, not verified waiting time.

### Page 4: Conformance Analysis
- KPI cards: conforming and non-conforming cases, once the expected pathway rules are defined.
- Bar chart: deviation categories.
- Table: unexpected activity sequences and affected case IDs.
- Case-level drill-through showing the ordered activities and timestamps.
- Document the expected pathway and deviation rules before reporting conformance results.

## KPI Definitions

1. **Unique patients/cases:** Distinct count of Case_ID.
2. **Total events:** Count of Event_ID after validation.
3. **Average patient journey duration:** For each Case_ID, calculate the difference between its maximum and minimum valid Timestamp; then average across cases. State the unit and handling of invalid timestamps.
4. **Re-triage rate:** Distinct cases containing at least one Re-Triage event divided by all valid distinct cases, multiplied by 100.
5. **Patient volume over time:** Count distinct cases by their first event date.
6. **Activity distribution:** Count events grouped by Activity_Name.
7. **Elapsed time between activities:** Difference between consecutive event timestamps within each Case_ID, after sorting chronologically. Do not label this as actual waiting time.
8. **Conformance rate:** Calculate only after the expected pathway and deviation rules have been agreed and documented.

## Data Preparation and Validation
- Confirm data types for all seven agreed columns.
- Sort events by Case_ID and Timestamp for journey analysis.
- Validate that Event_ID is unique and required fields are present.
- Treat missing Doctor_ID values according to activity context; do not automatically classify them as errors.
- Validate Power BI KPI calculations against Python and SQL results when those outputs are available.
- Use synthetic data only and document simulation assumptions.
- Do not publish placeholder values as actual project findings.

## Implementation Status
- This document specifies the planned dashboard design and KPI definitions.
- Visuals and calculations remain pending implementation and validation in Power BI.
