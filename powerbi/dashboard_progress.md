# CareFlow Power BI Dashboard Progress

## Project
CareFlow: Clinical Pathway Process Mining

## Work Completed
- Added the Power BI dashboard plan and DAX measures.
- Added the dashboard specification to the shared repository.
- Connected the synthetic patient event CSV to Power BI Desktop.
- Verified that the dataset contains 5,952 event rows and 1,000 unique patient cases.
- Displayed the Total Patients and Total Events measures on the report canvas.

## Existing KPI Measures
- Total Patients
- Total Events
- Re-triage Rate

## Dashboard Pages Planned
1. Executive Overview
2. Patient Journey
3. Bottleneck Analysis
4. Conformance Analysis

## Next Steps
- Format KPI cards to display complete numbers and align them neatly.
- Add a re-triage events KPI.
- Build activity and patient journey visuals.
- Validate dashboard figures against the BigQuery/dbt outputs.
- Save and review the Power BI report before sharing it.

## Data Limitations
The dataset is simulated for project development. Elapsed time between recorded events should not automatically be interpreted as actual hospital waiting time.

## Latest KPI Validation — 23 October 2026
- Total event records verified from the CSV: 5,952.
- Unique patient cases verified: 1,000.
- Re-triage events verified: 245.
- Re-triage events per patient case: 24.5%.
- Validation method: PowerShell calculations against data/raw/patient_events.csv.
- Interpretation note: 24.5% is the number of re-triage events divided by unique patient cases; it is not the percentage of patients who experienced re-triage.
- Integration status: BigQuery/dbt and process-mining outputs still require verification before final dashboard integration.

## KPI and Integration Verification — 25 October 2026

### Verified Local Dataset
- Total event rows: 5,952.
- Unique patient cases: 1,000.
- Re-triage events: 245.
- Unique patients with re-triage: 245.
- Patients with re-triage: 24.5%.
- Doctor Consultation events: 1,245.
- Lab Test events: 367.
- X-Ray events: 95.

### KPI Definitions
- Total Patients: distinct count of Case_ID.
- Total Events: count of event rows.
- Re-triage Events: count of events named Re-Triage.
- Patients With Re-Triage: distinct patient count among Re-Triage events.
- Patients With Re-Triage %: patients with re-triage divided by total patients.
- Re-triage Events per 100 Patients: re-triage event count divided by total patients, multiplied by 100.

### Integration Status
- The dbt KPI SQL model defines total patients, total events, re-triage events, patients with re-triage, registration events, doctor consultation events, and discharge events.
- Local dataset values have been checked using Python.
- dbt execution and comparison of its actual output with Power BI remain pending.
- Process-mining outputs must be checked on the Member 3 branch before claiming full integration.
- The dataset is synthetic. Event intervals must not automatically be interpreted as actual hospital waiting times.

## Power BI Validation — 25 October 2026

### Executive Overview
- Verified Total Patients: 1,000.
- Verified Total Events: 5,952.
- Verified Re-triage Events: 245.
- Verified Re-triage Rate: 24.50%.
- Added the patient re-triage comparison visual.

### Patient Journey
- Added Paperwork_Status to the patient event table.
- Added the Patient Re-Triage Status card.
- Verified that CASE_00002 displays No Re-Triage.
- Verified that CASE_00007 displays Re-Triage Occurred.
- Verified that the patient selector updates the displayed events and status.

### Remaining Validation
- Verify the clipped data label on the patient re-triage comparison chart.
- Compare Power BI KPIs against executed dbt model output.
- Validate process-mining outputs against Member 3's implementation.
- Continue treating the dataset as synthetic; event intervals are not automatically actual hospital waiting times.