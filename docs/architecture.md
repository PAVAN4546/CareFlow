\# CareFlow â€” System Architecture



\## 1. Architecture Overview



CareFlow is a healthcare operations and process analytics project built around synthetic patient event data.



The architecture combines data generation, validation, transformation, process mining, analytical exports, and interactive reporting.



The solution is organized into four collaborative workstreams:



1\. Data generation and validation.

2\. BigQuery and dbt transformations.

3\. Process mining and bottleneck analysis.

4\. Power BI dashboard development and integration.



\## 2. High-Level Architecture



```text

&#x20;                SYNTHETIC PATIENT EVENT DATA

&#x20;                             |

&#x20;                             v

&#x20;                   data/raw/patient\_events.csv

&#x20;                             |

&#x20;               +-------------+-------------+

&#x20;               |                           |

&#x20;               v                           v

&#x20;         PYTHON DATA                  BIGQUERY

&#x20;         PROCESSING                       |

&#x20;               |                          v

&#x20;               |                     DBT MODELS

&#x20;               |                          |

&#x20;               |                          v

&#x20;               |                    ANALYTICAL MARTS

&#x20;               |                          |

&#x20;               +-------------+------------+

&#x20;                             |

&#x20;               +-------------+-------------+

&#x20;               |                           |

&#x20;               v                           v

&#x20;         PROCESS MINING              POWER BI EXPORTS

&#x20;               |                           |

&#x20;               v                           |

&#x20;         PM4Py DISCOVERY                    |

&#x20;               |                           |

&#x20;               v                           |

&#x20;         BOTTLENECK ANALYSIS                |

&#x20;               |                           |

&#x20;               +-------------+-------------+

&#x20;                             |

&#x20;                             v

&#x20;                    POWER BI DASHBOARD

&#x20;                             |

&#x20;                             v

&#x20;                    ANALYTICAL INSIGHTS

```



The Python and BigQuery/dbt workflows are separate analytical paths that use the project dataset. Their outputs should be compared where they represent the same metrics.



\## 3. Data Layer



\*\*Location:\*\* `data/`



The data layer contains the synthetic patient event dataset.



Expected source:



`data/raw/patient\_events.csv`



Primary columns:



\- Event\_ID

\- Case\_ID

\- Activity\_Name

\- Timestamp

\- Department

\- Doctor\_ID

\- Paperwork\_Status



The verified dataset contains 1,000 patient cases and 5,952 event records.



The raw CSV is excluded from Git. The source dataset must be obtained or generated before executing dependent processing modules.



\## 4. Python Processing Layer



\*\*Location:\*\* `python/`



Python modules prepare and analyze the synthetic event log.



| Module | Responsibility |

|---|---|

| `process\_mining.py` | Generates activity, journey, transition, and Re-Triage analysis outputs |

| `process\_insights.py` | Calculates process-level metrics and insights |

| `bottleneck\_analysis.py` | Calculates consecutive-event transition and elapsed-time statistics |

| `pm4py\_discovery.py` | Performs process discovery using PM4Py |

| `powerbi\_data\_export.py` | Generates dashboard-ready datasets |

| `validate\_powerbi\_exports.py` | Validates exported dashboard datasets |



\### Bottleneck analysis



The analysis groups events by patient case, orders them chronologically, and calculates statistics for consecutive activity transitions.



Current verified execution:



\- 5,952 events.

\- 1,000 patient cases.

\- 4,952 recorded transitions.

\- 12 unique transition types.

\- 4 Re-Triage transition types.



\### PM4Py process discovery



PM4Py processes the event log to identify process transitions, start activities, and end activities.



Current verified execution:



\- 5,952 events.

\- 1,000 patient cases.

\- 12 DFG transitions.

\- 1 start activity.

\- 1 end activity.



Graphviz is an optional dependency for generating the SVG visualization.



\## 5. BigQuery and dbt Layer



\*\*Location:\*\* `dbt/`



This layer transforms event data into structured analytical models.



The implementation includes:



\### Staging models

\- `stg\_patient\_events`



\### Intermediate models

\- `int\_patient\_journeys`

\- `int\_retriage\_analysis`



\### Mart models

\- `mart\_activity\_summary`

\- `mart\_daily\_activity\_trend`

\- `mart\_careflow\_kpis`



The previously reported dbt execution completed six models successfully, with 40 dbt tests passing.



BigQuery is used as the cloud data warehouse for the dbt workflow.



\## 6. Process Mining Layer



The process mining workstream uses Python and PM4Py to analyze recorded patient activity sequences.



Key analytical outputs include:



\- Directly-Follows Graph transitions.

\- Start activity summaries.

\- End activity summaries.

\- Performance transition data.

\- Process tree output.

\- Bottleneck transition summaries.

\- Re-Triage transition patterns.



These outputs support the Process Discovery and Bottleneck Analysis dashboard pages.



Formal process conformance is not currently implemented.



\## 7. Power BI Integration Layer



\*\*Location:\*\* `powerbi/`



The Power BI integration layer combines prepared analytical datasets into an interactive report.



Main report:



`powerbi/CareFlow\_Dashboard.pbix`



Supporting datasets are generated under:



\- `outputs/powerbi/`

\- `outputs/bottleneck\_analysis/`

\- `outputs/pm4py/`



The current report contains four pages:



1\. Executive Overview.

2\. Patient Journey.

3\. Bottleneck Analysis.

4\. Process Discovery.



\## 8. Dashboard Data Flow



The Power BI data export module generates:



\- `patient\_journey\_summary.csv`

\- `activity\_kpi\_summary.csv`

\- `daily\_activity\_trend.csv`



The bottleneck analysis module generates:



\- `bottleneck\_transition\_summary.csv`

\- `retriage\_transition\_analysis.csv`

\- `top\_5\_bottlenecks.csv`



The PM4Py discovery module generates:



\- `pm4py\_dfg.csv`

\- `pm4py\_start\_activities.csv`

\- `pm4py\_end\_activities.csv`

\- `pm4py\_performance\_dfg.csv`

\- `pm4py\_process\_tree.txt`



The generated outputs are excluded from Git and can be recreated by executing the corresponding modules.



\## 9. Technology Stack



| Technology | Architectural role |

|---|---|

| Python | Data processing and analysis |

| Pandas | Data transformation |

| SQL | Data querying |

| Google BigQuery | Cloud data warehouse |

| dbt | Analytical transformations and tests |

| PM4Py | Process discovery |

| Power BI | Reporting and visualization |

| DAX | Dashboard calculations |

| Excel | Supporting data analysis |

| GitHub | Source control and collaboration |



\## 10. Team Architecture and Responsibilities



| Member | Workstream |

|---|---|

| Member 1 | Data generation and validation |

| Member 2 | BigQuery and dbt |

| Member 3 | Process mining |

| Member 4 | Power BI and integration |



All members contribute to the shared CareFlow GitHub repository through their assigned branches.



\## 11. Data Quality and Interpretation



The architecture includes validation at multiple stages:



\- Source dataset validation.

\- Unique event ID validation.

\- Required field validation.

\- dbt model tests.

\- Process analysis checks.

\- Power BI export validation.

\- Dashboard KPI reconciliation.



All records are synthetic.



Differences between consecutive event timestamps are recorded elapsed intervals, not verified hospital waiting times. Transition patterns do not establish operational causality.



\## 12. Reproducibility



To reproduce the Member 4 analysis:



```powershell

python -m python.powerbi\_data\_export

python -m python.bottleneck\_analysis

python -m python.pm4py\_discovery

python -m python.validate\_powerbi\_exports

```



The source dataset must be present at `data/raw/patient\_events.csv`.



The validation module should be executed after the required Power BI export files have been generated.



\## 13. Known Limitations



\- The raw synthetic CSV is excluded from Git.

\- Generated analytical outputs are excluded from Git.

\- Graphviz is required for optional PM4Py SVG visualization.

\- Formal process conformance requires a defined expected process.

\- Dashboard results depend on the generated dataset and active filters.

\- Elapsed event intervals must not be represented as actual clinical waiting times.



\---



\*\*Project:\*\* CareFlow â€” Clinical Pathway Process Mining

\*\*Architecture:\*\* Python, BigQuery, dbt, PM4Py and Power BI

\*\*Team:\*\* Four-member collaborative project
