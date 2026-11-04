\# CareFlow â€” Data Dictionary



\## 1. Overview



This document describes the columns in the CareFlow synthetic patient event dataset.



\*\*Dataset:\*\* `patient\_events.csv`

\*\*Location:\*\* `data/raw/patient\_events.csv`

\*\*Domain:\*\* Healthcare Operations and Process Analytics

\*\*Data type:\*\* Synthetic patient event log



The dataset records activities associated with patient cases and their timestamps.



\## 2. Dataset Structure



The dataset contains seven primary columns.



| Column | Description | Expected usage |

|---|---|---|

| `Event\_ID` | Unique identifier for an event record | Event identification and duplicate validation |

| `Case\_ID` | Identifier associated with a patient case | Grouping events into patient journeys |

| `Activity\_Name` | Name of the recorded activity | Activity analysis and process discovery |

| `Timestamp` | Date and time associated with an event | Chronological ordering and elapsed-time calculations |

| `Department` | Department associated with the recorded event | Department-level analysis |

| `Doctor\_ID` | Doctor identifier, where recorded | Doctor-related event analysis |

| `Paperwork\_Status` | Recorded paperwork status associated with an event | Paperwork-related analysis |



\## 3. Column Definitions



\### 3.1 Event\_ID



\- \*\*Purpose:\*\* Identifies an individual event record.

\- \*\*Expected property:\*\* Unique identifier.

\- \*\*Used for:\*\* Event counting, duplicate detection, and record validation.



The verified dataset contains 5,952 event records and 5,952 unique event IDs.



\### 3.2 Case\_ID



\- \*\*Purpose:\*\* Identifies the patient case to which an event belongs.

\- \*\*Used for:\*\* Grouping events, patient journey analysis, and case-level KPI calculations.



The verified dataset contains 1,000 unique patient cases.



\### 3.3 Activity\_Name



\- \*\*Purpose:\*\* Records the activity associated with an event.

\- \*\*Used for:\*\* Activity distribution, process transitions, bottleneck analysis, and process discovery.



The current dataset contains eight activity categories:



1\. Registration

2\. Triage

3\. Doctor Consultation

4\. Lab Test

5\. X-Ray

6\. Re-Triage

7\. Treatment

8\. Discharge



\### 3.4 Timestamp



\- \*\*Purpose:\*\* Records when an event occurred.

\- \*\*Used for:\*\* Chronological sorting, patient journey duration, and elapsed intervals between consecutive events.



Events should be ordered chronologically within each Case\_ID before calculating process transitions.



\*\*Interpretation limitation:\*\* Differences between consecutive timestamps represent recorded elapsed intervals. They should not automatically be interpreted as actual hospital waiting times.



\### 3.5 Department



\- \*\*Purpose:\*\* Identifies the department associated with an event.

\- \*\*Used for:\*\* Department-level event analysis and dashboard segmentation.



The exact department categories should be taken from the source dataset rather than assumed in advance.



\### 3.6 Doctor\_ID



\- \*\*Purpose:\*\* Records a doctor identifier where applicable.

\- \*\*Used for:\*\* Doctor-related analysis when the field is populated.



The verified dataset contains missing Doctor\_ID values. A missing value should not automatically be classified as a data-quality error because the field may not apply to every activity.



The activity-specific rules for Doctor\_ID population should be documented separately if formally established.



\### 3.7 Paperwork\_Status



\- \*\*Purpose:\*\* Records the paperwork status associated with an event.

\- \*\*Used for:\*\* Paperwork-related analysis and possible investigation of Re-Triage patterns.



The exact valid status categories and their business meanings should be confirmed from the source data and project rules before creating additional classifications.



\## 4. Activity Definitions



| Activity | Description |

|---|---|

| Registration | Registration activity recorded for a patient case |

| Triage | Triage activity recorded for a patient case |

| Doctor Consultation | Doctor consultation activity |

| Lab Test | Laboratory testing activity |

| X-Ray | X-Ray activity |

| Re-Triage | Repeated triage activity recorded in the event log |

| Treatment | Treatment activity |

| Discharge | Discharge activity recorded for a patient case |



These descriptions identify the recorded activity names. They do not imply undocumented clinical procedures or clinical decision rules.



\## 5. Verified Dataset Summary



| Metric | Verified value |

|---|---:|

| Total event records | 5,952 |

| Unique Event\_ID values | 5,952 |

| Unique patient cases | 1,000 |

| Activity categories | 8 |

| Re-Triage events | 245 |

| Missing Doctor\_ID values | 3,462 |



The dataset contains no duplicate Event\_ID values in the verified summary.



\## 6. Data Quality Considerations



The following checks are relevant when processing the dataset:



1\. Verify that required columns are present.

2\. Check that Event\_ID values are unique.

3\. Check that Case\_ID values are populated.

4\. Check that Activity\_Name values are populated.

5\. Parse Timestamp values into valid date-time values.

6\. Sort events chronologically within each patient case.

7\. Investigate missing values according to the field's intended usage.

8\. Validate event and patient counts after data transformations.

9\. Check that generated dashboard datasets agree with their source data.



Missing Doctor\_ID values must be interpreted in the context of the activity and documented data-generation rules.



\## 7. Analytical Usage



The dataset supports the following project analyses:



\- Patient journey reconstruction using Case\_ID and Timestamp.

\- Activity distribution using Activity\_Name.

\- Process transition analysis using consecutive activities.

\- Elapsed-time analysis using consecutive event timestamps.

\- Re-Triage analysis using Activity\_Name and Case\_ID.

\- Department-level analysis using Department.

\- Paperwork-related analysis using Paperwork\_Status.

\- Process discovery using PM4Py.



\## 8. Data Limitations



\- The dataset is synthetic and does not represent real patient records.

\- Missing values may be expected for fields that are not applicable to every activity.

\- Timestamp differences do not establish actual clinical waiting times.

\- Recorded activity transitions do not establish operational causality.

\- Activity-specific field requirements must be confirmed from the data-generation rules.



\---



\*\*Project:\*\* CareFlow â€” Clinical Pathway Process Mining

\*\*Dataset:\*\* Synthetic Patient Event Log

\*\*Documentation:\*\* Data Dictionary
