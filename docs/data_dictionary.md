\# CareFlow Data Dictionary



\## Overview

Describes the seven columns in the synthetic patient event dataset.



Source: data/raw/patient\_events.csv



\## Column Definitions



| Column | Description | Example |

|---|---|---|

| Event\_ID | Unique identifier for each event | EVT\_0000001 |

| Case\_ID | Unique patient case identifier | CASE\_00001 |

| Activity\_Name | Hospital activity performed | Registration |

| Timestamp | Date and time of the activity | 2026-01-03 16:51:00 |

| Department | Department responsible for the activity | Emergency |

| Doctor\_ID | Doctor identifier when applicable | DOC\_008 |

| Paperwork\_Status | Patient paperwork status | Complete |



\## Allowed Activities



1\. Registration

2\. Triage

3\. Doctor Consultation

4\. Lab Test

5\. X-Ray

6\. Re-Triage

7\. Treatment

8\. Discharge



\## Data Quality Rules



\- Event\_ID must be unique.

\- Case\_ID must not be blank.

\- Required columns must exist.

\- Activity\_Name must belong to the approved activity list.

\- Timestamp must be valid.

\- Events must be chronological within each Case\_ID.

\- Doctor\_ID is required for Doctor Consultation,

&#x20; Re-Triage and Treatment.

\- Paperwork\_Status must be Pending or Complete.



\## Dataset Statistics



\- Patient cases: 1000

\- Total events: 5952

\- Unique event IDs: 5952

\- Duplicate event IDs: 0

\- Activity types: 8

