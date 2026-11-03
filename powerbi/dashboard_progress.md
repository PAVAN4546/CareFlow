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

## Patient Journey Review — 26 October 2026

- Reviewed the patient event table and case selector.
- Confirmed the Patient Re-Triage Status card is displayed on the Patient Journey page.
- Patient-specific status validation for CASE_00002 and CASE_00007: pending reconfirmation.
- Reviewed table readability and visual alignment.
- BigQuery/dbt KPI comparison remains pending.
- Dataset is synthetic; event intervals are not necessarily actual hospital waiting times.

## Dashboard Validation Checklist

### 1. Executive Overview
- Confirm the Total Patients KPI displays 1,000 for the current dataset.
- Confirm the Total Events KPI displays 5,952 for the current dataset.
- Confirm the Re-Triage Events KPI displays 245 for the current dataset.
- Confirm the Re-Triage Rate KPI displays 24.50% for the current dataset.
- Check that KPI cards use consistent number formatting.
- Check that KPI titles are readable at normal report zoom.
- Verify that the activity chart includes the expected activity categories.
- Confirm chart labels are not clipped or hidden.
- Check that chart legends do not overlap the visual area.
- Confirm that the page title is consistent with the dashboard specification.

### 2. Patient Journey
- Confirm the case selector is visible and usable.
- Confirm the patient event table displays the selected case.
- Check that event timestamps are displayed in chronological order.
- Confirm activity names are readable in the event table.
- Check that department values are visible where available.
- Confirm that the Patient Re-Triage Status card is present.
- Test the status card with CASE_00002.
- Record the observed status for CASE_00002 after checking the data.
- Test the status card with CASE_00007.
- Record the observed status for CASE_00007 after checking the data.
- Do not mark either test as passed before verifying the result.
- Check that changing the case selector updates the relevant visuals.
- Verify that blank optional values do not make the table unreadable.
- Check table alignment and column widths.

### 3. Bottleneck Analysis
- Confirm the page contains the intended bottleneck visuals.
- Verify the activity categories shown against the available event data.
- Check the ordering of activities in charts and tables.
- Confirm titles describe the metric being displayed.
- Check that comparison charts use consistent units.
- Avoid labelling elapsed event intervals as confirmed hospital waiting times.
- Keep conclusions limited to what the synthetic data supports.
- Check that filters do not unexpectedly remove required categories.
- Confirm labels remain readable when the page is viewed at normal zoom.

### 4. Conformance Analysis
- Confirm the page contains the planned conformance visuals.
- Check that process deviations are described clearly.
- Verify that re-triage events are distinguished from other activities.
- Confirm that counts match the data used by the report.
- Avoid claiming a real hospital process has been validated.
- Document any unavailable process-mining outputs.
- Recheck visuals after changes to model relationships or filters.

### 5. Data and KPI Validation
- Use the current generated dataset as the dashboard validation baseline.
- Confirm the expected total patient count is 1,000.
- Confirm the expected total event count is 5,952.
- Confirm the expected re-triage event count is 245.
- Confirm the expected re-triage rate is 24.50%.
- Recalculate the rate if the underlying dataset changes.
- Check whether measures count distinct patients or individual events.
- Confirm that each KPI uses the intended counting logic.
- Compare Power BI measures with verified SQL or dbt results when available.
- Record differences instead of assuming that different totals are equivalent.
- Keep BigQuery/dbt comparisons marked as pending until executed.
- Keep process-mining comparisons marked as pending until reviewed.

### 6. Report Usability
- Use consistent font sizes for titles and labels.
- Align KPI cards and charts across each report page.
- Keep visual spacing consistent.
- Use clear titles for all report pages.
- Confirm slicers have understandable labels.
- Test the report after changing each important slicer.
- Check that no visual covers another visual.
- Review the report at normal desktop zoom.
- Save the Power BI file after confirmed changes.
- Reopen the saved file to check that the report loads correctly.

### 7. Integration and Handover
- Coordinate the KPI comparison with Member 2's dbt work.
- Coordinate process-mining validation with Member 3.
- Coordinate dataset changes with Member 1.
- Keep integration findings in the shared CareFlow repository.
- Record unresolved issues in the project documentation.
- Do not describe pending integration as completed.
- Review the Git diff before staging files.
- Check whitespace errors before committing.
- Stage only the files intended for this task.
- Push changes to the member4-powerbi branch.
- Verify the branch status after pushing.
- Confirm the commit appears in the remote repository.
- Check Infotact to confirm whether the commit has been counted.

### 8. Data Limitations
- CareFlow currently uses simulated patient event data.
- Synthetic records support development and demonstration.
- Synthetic records do not establish actual hospital performance.
- Event intervals are not automatically equivalent to waiting times.
- Missing optional values should be reported accurately.
- Dashboard totals depend on the dataset version and filters.
- Recheck KPI values whenever the source dataset changes.
- Keep assumptions visible to reviewers.
- Separate confirmed findings from pending validation.

## Integration Update — 27 October 2026

### Member 2 dbt and BigQuery Verification
- Confirmed that the dbt build completed successfully.
- Confirmed that all 5 dbt models built successfully.
- Confirmed that all 25 data tests passed with zero errors.
- Verified the actual mart_careflow_kpis output in BigQuery.
- Total patients: 1,000.
- Total events: 5,952.
- Re-triage events: 245.
- Patients with re-triage: 245.
- Re-triage rate: 24.50%.
- Registration events: 1,000.
- Doctor consultation events: 1,245.

### Remaining Member 4 Tasks
- Compare the verified BigQuery KPI values against the measures displayed in Power BI Desktop.
- Verify and fix the clipped chart label.
- Confirm the remaining KPI columns, including discharge events, against BigQuery.
- Validate process-mining outputs with Member 3.
- Resolve direct BigQuery connectivity for Member 4 if required.

### Current Status
- Member 2 dbt build and BigQuery KPI output: verified.
- Power BI versus BigQuery comparison: pending direct dashboard verification.
- Clipped chart label: pending visual verification.
- Process-mining integration: pending Member 3 validation.

Note: CareFlow uses synthetic patient event data. Event intervals should not automatically be interpreted as actual hospital waiting times.

## Dashboard Progress Update — 3 November 2026

### Completed Today
- Updated and saved the CareFlow Power BI dashboard.
- Confirmed the Executive Overview page is available.
- Confirmed the Patient Journey page is available.
- Created the Bottleneck Analysis report page.
- Created the Conformance Analysis report page.
- Confirmed that the dashboard contains four report pages.
- Recovered and retained the final Patient_Flow_Chart.jpeg flowchart.
- Preserved the existing dashboard backup files in the Git stash.

### Pending Work — 4 November 2026
- Build and format Bottleneck Analysis visuals.
- Import and validate Member 3 bottleneck analysis outputs.
- Build and format Conformance Analysis visuals.
- Import and validate PM4Py process discovery outputs.
- Verify KPI consistency across Power BI, CSV and dbt outputs.
- Perform final dashboard testing and save the completed report.

### Current Status
- Executive Overview: Existing dashboard page.
- Patient Journey: Existing dashboard page.
- Bottleneck Analysis: Page created; visual implementation pending.
- Conformance Analysis: Page created; visual implementation pending.

Note: CareFlow uses synthetic patient event data. Recorded event intervals should not automatically be interpreted as actual hospital waiting times.
