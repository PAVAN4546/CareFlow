# CareFlow – Power BI Dashboard Implementation

## 1. Project Overview

CareFlow is a Clinical Pathway Process Mining project focused on analyzing patient journeys and operational patterns in an Emergency Room environment.

The Power BI module transforms processed hospital event data into interactive dashboards for monitoring patient activity, journey patterns, and potential bottlenecks.

## 2. Dashboard Objectives

- Present an executive overview of hospital activity.
- Analyze patient activity distribution.
- Visualize patient journeys and process transitions.
- Identify re-triage patterns.
- Support operational decision-making through interactive reports.

## 3. Dashboard Pages

### Page 1 – Executive Overview
Provides a high-level summary of:
- Total patient cases
- Total events
- Activity distribution
- Re-triage cases
- Key operational indicators

### Page 2 – Patient Journey
Focuses on:
- Patient activity counts
- Patient journey patterns
- Activity sequences
- Journey duration summaries

### Page 3 – Bottleneck Analysis
Focuses on:
- Activity-level duration patterns
- Re-triage analysis
- Potential bottleneck indicators
- Operational process trends

### Page 4 – Process Discovery
Presents:
- Process flow visualization
- Activity transitions
- Common patient pathways
- Process variants

## 4. Data Sources

The dashboard uses three processed CSV exports:

| File | Records |
|---|---:|
| patient_journey_summary.csv | 1,000 |
| activity_kpi_summary.csv | 8 |
| daily_activity_trend.csv | 246 |

Source event dataset: 5,952 events.

## 5. Data Preparation

The Python export module generates dashboard-ready datasets from the synthetic hospital event log.

The exports support:
- Patient-level summaries
- Activity-level KPIs
- Daily activity trends

These datasets are used as Power BI data sources.

## 6. Validation Results

The integrated Power BI export validation completed successfully.

- Total validation checks: 20
- Passed checks: 20
- Failed checks: 0

Validation includes required columns, unique identifiers, patient counts, activity totals, valid coverage percentages, and daily trend consistency.

## 7. Technology Stack

- Microsoft Power BI Desktop
- Python
- Pandas
- CSV
- DAX
- Git and GitHub

## 8. Limitations

- The dataset is synthetic and does not represent actual hospital records.
- Dashboard metrics describe the generated dataset.
- Event intervals should not be interpreted as verified clinical waiting times.
- Observed patterns do not establish the causes of operational delays.

## 9. Conclusion

The CareFlow Power BI dashboard provides an interactive reporting layer for understanding patient activity, patient journeys, process patterns, and potential bottlenecks.

The dashboard combines processed data exports and process-mining outputs to support clear operational analysis.

**Project:** CareFlow – Clinical Pathway Process Mining  
**Module:** Power BI Dashboard and Reporting  
**Contributor:** Member 4 – Dashboard and Integration