CareFlow – Power BI Dashboard & Integration

1. Project Overview

CareFlow: Clinical Pathway Process Mining is a healthcare analytics project designed to analyze Emergency Department (ED) patient journeys, identify operational bottlenecks, and understand patient movement through different clinical activities.

Member 4 is responsible for developing interactive Power BI dashboards, integrating processed datasets, visualizing healthcare KPIs, and presenting actionable insights.

2. Member 4 Responsibilities

- Power BI dashboard development and design.
- Integration of processed healthcare datasets.
- Development and visualization of healthcare KPIs.
- Patient journey and activity analysis.
- Emergency Department bottleneck visualization.
- Dashboard validation and testing.
- Final dashboard presentation and documentation.

3. Technologies Used

Technology| Purpose
Microsoft Power BI| Interactive dashboard development
Python| Data processing and export
Pandas| Data transformation
CSV| Data exchange between modules
SQL / BigQuery| Data querying and integration
DAX| KPI calculations and analytics
Git & GitHub| Version control and collaboration

4. Dashboard Structure

The CareFlow Power BI dashboard is organized into four analytical pages.

Page 1 – Executive Overview

Provides a high-level overview of Emergency Department operations.

Key metrics:

- Total Patient Cases
- Total Events
- Average Patient Journey Duration
- Re-Triage Cases
- Re-Triage Rate
- Daily Patient Activity

Visualizations:

- KPI cards
- Daily activity trend
- Activity distribution
- Patient statistics

Page 2 – Patient Activity Analysis

Analyzes the distribution and frequency of hospital activities.

Key analysis:

- Registration activity
- Triage activity
- Doctor consultations
- Laboratory investigations
- X-Ray investigations
- Treatment and discharge activities

Visualizations:

- Activity distribution charts
- Department workload analysis
- Activity comparison charts
- Paperwork status analysis

Page 3 – Patient Journey & Process Analysis

Visualizes how patients move through the Emergency Department.

Main activities:

1. Registration
2. Triage
3. Doctor Consultation
4. Lab Test
5. X-Ray
6. Re-Triage
7. Treatment
8. Discharge

Key objectives:

- Understand patient pathways.
- Analyze activity sequences.
- Identify repeated activities.
- Visualize patient movement.
- Support process-mining analysis.

Page 4 – Re-Triage & Bottleneck Analysis

Focuses on identifying operational inefficiencies.

Key analysis:

- Re-Triage patient cases.
- Re-Triage percentage.
- Patient journey duration.
- Activity-level workload.
- Pending paperwork.
- Potential operational bottlenecks.

5. Dataset Information

The project uses a synthetic healthcare patient event dataset.

Metric| Value
Total Patient Cases| 1,000
Total Events| 5,952
Unique Event IDs| 5,952
Re-Triage Cases| 245
Activity Types| 8
Daily Trend Records| 246

Activity Distribution

Activity| Event Count
Registration| 1,000
Triage| 1,000
Doctor Consultation| 1,245
Lab Test| 367
Re-Triage| 245
X-Ray| 95
Treatment| 1,000
Discharge| 1,000

6. Python Data Export Module

The Power BI export module prepares analytical datasets for dashboard development.

Execution Command

python -m python.powerbi_data_export

Generated Output Files

outputs/
└── powerbi/
    ├── patient_journey_summary.csv
    ├── activity_kpi_summary.csv
    └── daily_activity_trend.csv

Export Summary

- Patient records: 1,000
- Activity records: 8
- Daily trend records: 246

These exported datasets are intended for Power BI integration.

7. Dashboard Development Workflow

1. Generate synthetic patient event data.
2. Process and validate the healthcare dataset.
3. Generate Power BI analytical CSV exports.
4. Import datasets into Power BI Desktop.
5. Configure data types and relationships.
6. Create DAX measures for healthcare KPIs.
7. Develop dashboard visualizations.
8. Implement filters and interactive navigation.
9. Validate dashboard calculations against source data.
10. Perform final dashboard testing.

8. Repository Structure

CareFlow/
│
├── data/
│   └── raw/
│       └── patient_events.csv
│
├── outputs/
│   └── powerbi/
│       ├── patient_journey_summary.csv
│       ├── activity_kpi_summary.csv
│       └── daily_activity_trend.csv
│
├── python/
│   └── powerbi_data_export.py
│
├── powerbi/
│   └── CareFlow_Dashboard.pbix
│
├── tests/
│
├── README.md
├── requirements.txt
└── requirements-dev.txt

9. Dashboard Testing

The following checks are part of final validation:

- Verify imported datasets.
- Check data relationships.
- Validate KPI calculations.
- Compare dashboard values with source datasets.
- Test slicers and filters.
- Verify charts and visual interactions.
- Check all four dashboard pages.
- Confirm dashboard refresh functionality.

10. Expected Project Outcomes

The Power BI dashboard aims to:

- Provide visibility into Emergency Department operations.
- Understand patient journey patterns.
- Analyze clinical activity distribution.
- Identify repeated patient assessments.
- Highlight potential operational bottlenecks.
- Support data-driven healthcare decisions.

11. Member Contribution

Team Role: Member 4 – Power BI & Integration

Primary Contribution:

- Power BI dashboard development.
- Healthcare KPI visualization.
- Python-to-Power BI data integration.
- Patient journey dashboard.
- Re-Triage and bottleneck analysis.
- Dashboard testing and final presentation.

12. Conclusion

The CareFlow Power BI module transforms synthetic healthcare event data into interactive analytical dashboards. It provides a structured view of patient activities, clinical pathways, and operational performance within the Emergency Department.

The dashboard complements the Python, SQL, BigQuery, and Process Mining components of the CareFlow project.

---

Project: CareFlow – Clinical Pathway Process Mining
Module: Power BI & Data Integration
Team Role: Member 4
Repository: https://github.com/PAVAN4546/CareFlow