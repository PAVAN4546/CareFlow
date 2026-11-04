\# CareFlow â€” Data Directory



\## 1. Overview



This directory contains the input and processed datasets used by the CareFlow Clinical Pathway Process Mining project.



CareFlow uses synthetic patient event data for healthcare operations and process analytics demonstrations.



No real patient records should be stored in this project.



\## 2. Directory Structure



```text

data/

â”œâ”€â”€ README.md

â”œâ”€â”€ raw/

â”‚   â”œâ”€â”€ patient\_events.csv

â”‚   â””â”€â”€ .gitkeep

â””â”€â”€ processed/

&#x20;   â””â”€â”€ .gitkeep

```



\## 3. Raw Dataset



Expected source dataset:



`data/raw/patient\_events.csv`



The source dataset contains seven primary columns:



| Column | Description |

|---|---|

| Event\_ID | Unique event identifier |

| Case\_ID | Patient case identifier |

| Activity\_Name | Recorded activity |

| Timestamp | Event date and time |

| Department | Associated department |

| Doctor\_ID | Doctor identifier, where applicable |

| Paperwork\_Status | Recorded paperwork status |



The verified project dataset contains:



\- 1,000 patient cases.

\- 5,952 event records.

\- 5,952 unique event IDs.

\- 8 activity categories.

\- 245 Re-Triage events.



\## 4. Processed Data



The `processed/` directory is reserved for datasets created during data preparation and transformation.



Processed data may be used by:

\- Python analysis modules.

\- SQL and dbt transformations.

\- Process mining.

\- Power BI data preparation.



Generated files should be documented when new processing workflows are introduced.



\## 5. Git and Data Storage



The raw source CSV and generated analytical datasets are excluded from Git according to the repository's `.gitignore` configuration.



The `.gitkeep` files preserve the empty directory structure in the repository.



Before executing analysis scripts, obtain the approved synthetic source dataset from the project team or generate it using the project's data-generation workflow, if that generator is included in the current repository version.



Place the source file at:



`data/raw/patient\_events.csv`



Do not commit real patient information or confidential data.



\## 6. Data Validation



Before running analysis modules, verify:



1\. The source CSV exists and is not empty.

2\. All seven expected columns are present.

3\. Event\_ID values are unique.

4\. Case\_ID values are populated.

5\. Activity\_Name values are populated.

6\. Timestamp values can be parsed.

7\. Events can be ordered chronologically within each patient case.

8\. Missing values are interpreted according to their field and activity context.



\## 7. Related Analysis Modules



The source dataset is used by the following project modules:



\- `python/process\_mining.py`

\- `python/process\_insights.py`

\- `python/bottleneck\_analysis.py`

\- `python/pm4py\_discovery.py`

\- `python/powerbi\_data\_export.py`

\- `python/validate\_powerbi\_exports.py`



Generated analytical outputs are stored under `outputs/`.



\## 8. Data Limitations



\- All project patient records are synthetic.

\- The dataset is intended for educational and demonstration purposes.

\- Missing Doctor\_ID values may be expected depending on the activity.

\- Consecutive timestamp differences are recorded elapsed intervals, not verified hospital waiting times.

\- Dataset values should not be interpreted as actual clinical performance.



\---



\*\*Project:\*\* CareFlow â€” Clinical Pathway Process Mining

\*\*Data Type:\*\* Synthetic Patient Event Data

\*\*Directory:\*\* `data/`
