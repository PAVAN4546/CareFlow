\# CareFlow Power BI Dashboard Validation Checklist



\## 1. Executive Overview



\- \[ ] Verify total patient cases against the source dataset.

\- \[ ] Verify total hospital events against the source dataset.

\- \[ ] Check activity distribution and event counts.

\- \[ ] Verify Re-Triage event count.

\- \[ ] Verify Re-Triage rate calculation.

\- \[ ] Verify average patient journey duration.

\- \[ ] Check chart titles, labels, legends, and readability.

\- \[ ] Confirm KPI values update correctly with applicable filters.



\## 2. Patient Journey



\- \[ ] Verify patient case selector.

\- \[ ] Check patient activity sequence.

\- \[ ] Confirm events are sorted chronologically.

\- \[ ] Validate patient event details against the source dataset.

\- \[ ] Check Patient Re-Triage Status.

\- \[ ] Test patient-level filtering across all relevant visuals.

\- \[ ] Confirm empty or invalid patient selections are handled clearly.



\## 3. Bottleneck Analysis



\- \[ ] Verify recorded transition count.

\- \[ ] Verify unique transition type count.

\- \[ ] Verify Re-Triage transition type count.

\- \[ ] Check the Top 5 P90 elapsed-time values against Python outputs.

\- \[ ] Verify Re-Triage transition patterns.

\- \[ ] Check transition frequency values.

\- \[ ] Verify average elapsed-time calculations.

\- \[ ] Confirm transition labels and units are readable.

\- \[ ] Confirm elapsed intervals are not described as actual hospital waiting times.



\## 4. Process Discovery



\- \[ ] Verify start activity count.

\- \[ ] Verify end activity count.

\- \[ ] Verify cases started.

\- \[ ] Verify cases completed.

\- \[ ] Confirm Registration is identified as the start activity.

\- \[ ] Confirm Discharge is identified as the end activity.

\- \[ ] Validate DFG transition data against PM4Py outputs.

\- \[ ] Check Process Discovery Summary text.

\- \[ ] Confirm the page does not claim formal conformance analysis.



\## 5. Data Integration and Validation



\- \[ ] Confirm the source dataset is available.

\- \[ ] Run the Power BI data export module.

\- \[ ] Run bottleneck analysis.

\- \[ ] Run PM4Py process discovery.

\- \[ ] Run the Power BI export validator.

\- \[ ] Verify patient counts against the source.

\- \[ ] Verify event totals against the source.

\- \[ ] Verify activity totals against the source.

\- \[ ] Compare corresponding KPIs with dbt outputs.

\- \[ ] Investigate any discrepancies before refreshing the dashboard.



\## 6. Dashboard Usability



\- \[ ] Check all four report pages.

\- \[ ] Test all slicers and filters.

\- \[ ] Verify page navigation.

\- \[ ] Check chart titles and axis labels.

\- \[ ] Check KPI card formatting.

\- \[ ] Confirm no visuals display unexpected blank values.

\- \[ ] Check visual alignment and spacing.

\- \[ ] Verify text readability at normal report viewing size.

\- \[ ] Confirm the saved PBIX opens successfully in Power BI Desktop.



\## 7. Final Project Review



\- \[ ] Confirm the report uses the latest generated datasets.

\- \[ ] Confirm all dashboard pages match the project documentation.

\- \[ ] Confirm data limitations are documented.

\- \[ ] Confirm no real patient information is included.

\- \[ ] Confirm the README describes the current implementation.

\- \[ ] Confirm all required project files are committed to the correct Git branch.



\---



\## Validation Status



\*\*Current status:\*\* Pending final manual and automated verification.



A checklist item should be marked complete only after the corresponding test has actually been performed and its result reviewed.



\*\*Important data interpretation note:\*\* CareFlow uses synthetic patient event data. Differences between consecutive event timestamps represent recorded elapsed intervals, not verified hospital waiting times or proof of operational causality.



\*\*Project:\*\* CareFlow â€” Clinical Pathway Process Mining

\*\*Module:\*\* Power BI Dashboard Validation

\*\*Team Responsibility:\*\* Member 4 â€” Power BI and Integration
