# CareFlow â€” Clinical Pathway Process Mining

CareFlow is a healthcare operations analytics project that uses **synthetic Emergency Department (ED) patient event data** to explore patient journeys, activity patterns, process transitions, and potential operational bottlenecks.

The project combines Python, SQL/dbt, BigQuery, PM4Py, Excel, and Power BI to transform event logs into analytical outputs and interactive dashboards.

> **Data limitation:** CareFlow uses simulated data for educational and demonstration purposes. Its findings do not represent actual hospital performance or clinical outcomes. Time differences between recorded activities are elapsed event-to-event intervals, not verified hospital waiting times.

---

## 1. Project Objectives

- Analyze synthetic patient activity records.
- Understand patient journey sequences.
- Identify frequently occurring process transitions.
- Examine Re-Triage activity patterns.
- Calculate elapsed time between consecutive recorded activities.
- Discover process patterns using PM4Py.
- Present analytical results through Power BI dashboards.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data transformation and aggregation |
| SQL | Analytical queries |
| Google BigQuery | Cloud data warehouse |
| dbt | Data transformation and testing |
| PM4Py | Process discovery and process mining |
| Power BI | Interactive dashboards |
| DAX | Dashboard measures |
| Excel | Data inspection and supporting analysis |
| Git and GitHub | Version control and team collaboration |

## 3. Dataset Overview

The project uses a synthetic patient event log.

| Metric | Dataset value |
|---|---:|
| Patient cases | 1,000 |
| Event records | 5,952 |
| Unique event IDs | 5,952 |
| Activity categories | 8 |
| Re-Triage events | 245 |
| Patients with Re-Triage | 245 |

### Activity categories

1. Registration
2. Triage
3. Doctor Consultation
4. Lab Test
5. X-Ray
6. Re-Triage
7. Treatment
8. Discharge

### Main dataset columns

| Column | Description |
|---|---|
| `Event_ID` | Unique event identifier |
| `Case_ID` | Patient case identifier |
| `Activity_Name` | Recorded patient activity |
| `Timestamp` | Date and time of the event |
| `Department` | Department associated with the event |
| `Doctor_ID` | Doctor identifier, where applicable |
| `Paperwork_Status` | Recorded paperwork status |

The source dataset is expected at:

`data/raw/patient_events.csv`

The raw CSV is excluded from Git by the repository's `.gitignore`. Obtain or generate the approved synthetic dataset before running the analysis modules.

## 4. Power BI Dashboard

The current Power BI report is:

`powerbi/CareFlow_Dashboard.pbix`

It contains four report pages.

### Page 1 â€” Executive Overview

Provides a high-level summary of the synthetic patient event dataset.

Key indicators include:
- Total patient cases
- Total events
- Re-Triage events
- Re-Triage rate
- Average patient journey duration

Visual analysis includes activity distribution and patient activity summaries.

### Page 2 â€” Patient Journey

Supports case-level exploration of recorded patient activity sequences.

Includes:
- Patient case selection
- Patient activity sequence
- Patient event details
- Patient Re-Triage status

### Page 3 â€” Bottleneck Analysis

Examines recorded transitions between consecutive activities.

Includes:
- Recorded transition count
- Unique transition types
- Re-Triage transition types
- Top five transitions ranked by P90 elapsed time
- Re-Triage transition patterns
- Transition frequency
- Average elapsed time between activities

**Interpretation:** These measurements describe elapsed time between recorded events. They must not be presented as confirmed clinical waiting times or proof of operational causality.

### Page 4 â€” Process Discovery

Presents process discovery outputs generated through PM4Py.

Includes:
- Start activity analysis
- End activity analysis
- Process discovery summary
- Discovered activity transitions

The current dataset identifies Registration as the start activity and Discharge as the end activity.

This page presents process discovery; it does not claim a formally calculated process conformance score.

## 5. Python Modules

The main Python modules are located in `python/`.

| Module | Purpose |
|---|---|
| `powerbi_data_export.py` | Creates dashboard-ready patient, activity, and daily trend datasets |
| `validate_powerbi_exports.py` | Validates the Power BI export datasets against the source |
| `bottleneck_analysis.py` | Calculates elapsed time and transition statistics |
| `pm4py_discovery.py` | Performs PM4Py process discovery |
| `process_insights.py` | Calculates process and Re-Triage insights |
| `process_mining.py` | Generates process analysis outputs |

## 6. Environment Setup

Use Python 3.11 or a compatible Python version supported by the installed dependencies.

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install project dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

If using the repository from a fresh clone, first obtain the approved synthetic source dataset and place it at:

`data/raw/patient_events.csv`

## 7. Run the Member 4 Analysis

Run the Power BI data export:

```powershell
python -m python.powerbi_data_export
```

Run bottleneck analysis:

```powershell
python -m python.bottleneck_analysis
```

Run PM4Py process discovery:

```powershell
python -m python.pm4py_discovery
```

Validate Power BI exports after generating the required export files:

```powershell
python -m python.validate_powerbi_exports
```

Generated files are stored under `outputs/`, including:

```text
outputs/
â”œâ”€â”€ powerbi/
â”‚   â”œâ”€â”€ patient_journey_summary.csv
â”‚   â”œâ”€â”€ activity_kpi_summary.csv
â”‚   â””â”€â”€ daily_activity_trend.csv
â”‚
â”œâ”€â”€ bottleneck_analysis/
â”‚   â”œâ”€â”€ bottleneck_transition_summary.csv
â”‚   â”œâ”€â”€ retriage_transition_analysis.csv
â”‚   â””â”€â”€ top_5_bottlenecks.csv
â”‚
â””â”€â”€ pm4py/
    â”œâ”€â”€ pm4py_dfg.csv
    â”œâ”€â”€ pm4py_start_activities.csv
    â”œâ”€â”€ pm4py_end_activities.csv
    â”œâ”€â”€ pm4py_performance_dfg.csv
    â””â”€â”€ pm4py_process_tree.txt
```

Generated outputs are excluded from Git. Re-run the corresponding scripts to recreate them.

### Optional process visualization

PM4Py can attempt to generate an SVG process visualization. This requires Graphviz to be installed and its `dot` executable to be available on the system PATH.

The CSV analysis outputs and process tree can still be generated when Graphviz is unavailable.

## 8. Testing

Install development dependencies using:

```powershell
python -m pip install -r requirements-dev.txt
```

Run the automated tests:

```powershell
python -m pytest -v
```

The repository also contains a Power BI export validation module:

```powershell
python -m python.validate_powerbi_exports
```

Run this validator only after generating the required source and export CSV files.

## 9. Repository Structure

```text
CareFlow/
â”‚
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/
â”‚   â””â”€â”€ processed/
â”‚
â”œâ”€â”€ dbt/
â”‚   â”œâ”€â”€ models/
â”‚   â”‚   â”œâ”€â”€ staging/
â”‚   â”‚   â”œâ”€â”€ intermediate/
â”‚   â”‚   â””â”€â”€ marts/
â”‚   â””â”€â”€ tests/
â”‚
â”œâ”€â”€ docs/
â”‚
â”œâ”€â”€ FlowChart/
â”‚
â”œâ”€â”€ outputs/
â”‚
â”œâ”€â”€ powerbi/
â”‚   â”œâ”€â”€ CareFlow_Dashboard.pbix
â”‚   â”œâ”€â”€ README.md
â”‚   â”œâ”€â”€ dashboard_progress.md
â”‚   â”œâ”€â”€ dashboard_specification.md
â”‚   â””â”€â”€ measures.dax
â”‚
â”œâ”€â”€ python/
â”‚   â”œâ”€â”€ bottleneck_analysis.py
â”‚   â”œâ”€â”€ pm4py_discovery.py
â”‚   â”œâ”€â”€ powerbi_data_export.py
â”‚   â”œâ”€â”€ process_insights.py
â”‚   â”œâ”€â”€ process_mining.py
â”‚   â””â”€â”€ validate_powerbi_exports.py
â”‚
â”œâ”€â”€ tests/
â”‚
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ requirements-dev.txt
â””â”€â”€ README.md
```

## 10. Team Responsibilities

CareFlow is developed collaboratively using a shared GitHub repository.

| Member | Responsibility |
|---|---|
| Member 1 | Synthetic data generation and data validation |
| Member 2 | BigQuery and dbt transformations |
| Member 3 | Process mining and process analysis |
| Member 4 | Power BI dashboards and integration |

Each member works on the assigned branch and contributes changes through Git.

## 11. Data Interpretation and Limitations

- All patient records are synthetic.
- The results are intended for academic and demonstration purposes.
- Recorded event intervals are not automatically actual waiting times.
- Transition frequency does not establish operational causality.
- Missing optional values must be interpreted according to the activity context.
- Re-Triage event counts and distinct patients with Re-Triage are different measures.
- Dashboard KPI values depend on the source dataset and active filters.
- Formal conformance analysis requires an agreed expected pathway and documented deviation rules.

## 12. Member 4 Contribution

Member 4 â€” Power BI and Integration:

- Developed the four-page Power BI dashboard.
- Created Python-to-Power BI export functionality.
- Developed bottleneck transition analysis.
- Integrated PM4Py process discovery outputs.
- Added Re-Triage transition analysis.
- Prepared dashboard KPI and process visualizations.
- Added a Power BI export validation module.

## 13. Project Repository

GitHub:

https://github.com/PAVAN4546/CareFlow

Branch for Member 4:

`member4-powerbi`

---

**Project:** CareFlow â€” Clinical Pathway Process Mining
**Module:** Power BI and Data Integration
**Team Role:** Member 4
**Data:** Synthetic healthcare event data
