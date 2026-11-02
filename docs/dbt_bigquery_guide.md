\# CareFlow – BigQuery and dbt Implementation Guide



\## 1. Overview



The CareFlow BigQuery and dbt module transforms synthetic hospital patient event data into structured analytical models.



It prepares reliable patient journey, re-triage, activity summary, KPI and daily trend datasets for downstream analysis and Power BI dashboards.



\## 2. Technology Stack



\- Google BigQuery – Cloud data warehouse

\- dbt Core – Data transformation and testing

\- SQL – Data modelling

\- Python – Synthetic data generation

\- Git and GitHub – Version control



\## 3. Source Dataset



Source table: `raw.patient\_events`



Columns:

\- Event\_ID

\- Case\_ID

\- Activity\_Name

\- Timestamp

\- Department

\- Doctor\_ID

\- Paperwork\_Status



The dataset contains 1,000 patient cases and 5,952 events.



\## 4. dbt Architecture



\### Staging Layer



\*\*stg\_patient\_events\*\*



\- Reads raw patient events from BigQuery.

\- Standardizes column names.

\- Casts fields to appropriate data types.

\- Converts timestamps using SAFE\_CAST.

\- Checks required fields and unique event IDs.



\### Intermediate Layer



\*\*int\_patient\_journeys\*\*



\- Orders patient events chronologically.

\- Generates event sequence numbers.

\- Identifies previous and next activities.



\*\*int\_retriage\_analysis\*\*



\- Identifies re-triage events.

\- Retrieves previous activity and paperwork status.

\- Calculates minutes since the previous event.



\### Mart Layer



\*\*mart\_activity\_summary\*\*



Provides activity-wise event counts and unique patient counts.



\*\*mart\_careflow\_kpis\*\*



Provides:

\- Total patients

\- Total events

\- Re-triage events

\- Patients with re-triage

\- Re-triage rate

\- Registration events

\- Doctor consultation events

\- Discharge events



\*\*mart\_daily\_activity\_trend\*\*



Provides daily:

\- Total events

\- Unique patients

\- Registration events

\- Triage events

\- Doctor consultation events

\- Lab test events

\- X-ray events

\- Re-triage events

\- Treatment events

\- Discharge events



\## 5. Verified KPI Results



| Metric | Result |

|---|---:|

| Total patients | 1,000 |

| Total events | 5,952 |

| Re-triage events | 245 |

| Patients with re-triage | 245 |

| Re-triage rate | 24.50% |

| Registration events | 1,000 |

| Doctor consultations | 1,245 |

| Discharge events | 1,000 |



\## 6. Data Quality and Testing



The dbt project includes:

\- Not-null tests

\- Unique tests

\- Activity coverage test

\- KPI business rule test

\- Daily activity trend reconciliation test



Latest successful build:

\- Models: 6

\- Data tests: 40

\- Total build results: 46 passed

\- Errors: 0

\- Warnings: 0



\## 7. Commands to Run the Project



From the dbt directory:



```bash

dbt debug

dbt parse

dbt run

dbt test

dbt build

dbt ls --resource-type model

```



\## 8. BigQuery Output Tables



Dataset: `careflow\_analytics`



| Model | Materialization |

|---|---|

| stg\_patient\_events | View |

| int\_patient\_journeys | View |

| int\_retriage\_analysis | View |

| mart\_activity\_summary | Table |

| mart\_careflow\_kpis | Table |

| mart\_daily\_activity\_trend | Table |



\## 9. Power BI Integration



Power BI can connect to the following BigQuery mart tables:



1\. `mart\_careflow\_kpis` – Executive KPI overview.

2\. `mart\_activity\_summary` – Activity analysis.

3\. `mart\_daily\_activity\_trend` – Daily activity trends.

4\. `int\_patient\_journeys` – Patient journey analysis.

5\. `int\_retriage\_analysis` – Re-triage analysis.



\## 10. Conclusion



The CareFlow dbt pipeline successfully transforms raw synthetic patient events into tested analytical datasets in BigQuery.



The resulting models support patient journey analysis, operational KPI reporting, re-triage analysis and Power BI dashboard integration.

