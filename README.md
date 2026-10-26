# CareFlow

Synthetic Healthcare Process Mining and ER Analytics

\# CareFlow

Synthetic Healthcare Process Mining and ER Analytics



\## Project Overview



CareFlow is a healthcare analytics project that uses synthetic patient event data to analyze emergency department (ER) workflows, patient journeys, activity transitions, and re-triage patterns.



\## dbt and BigQuery Analytics



The dbt pipeline transforms raw patient event data into staging, intermediate, and analytics mart models in BigQuery.



\*\*BigQuery dataset:\*\* `careflow\_analytics`



\### Data Models



| Layer | Model | Purpose |

|---|---|---|

| Staging | `stg\_patient\_events` | Standardizes raw patient event fields and timestamps |

| Intermediate | `int\_patient\_journeys` | Organizes events into patient journeys |

| Intermediate | `int\_retriage\_analysis` | Analyzes re-triage events and previous event timing |

| Mart | `mart\_activity\_summary` | Summarizes events and unique patients by activity |

| Mart | `mart\_careflow\_kpis` | Provides aggregate ER activity and re-triage KPIs |



\### Validation Results



The following results were verified during the development session:



\- All five dbt models built successfully in BigQuery.

\- All 25 discovered dbt data tests passed.

\- The BigQuery connection test passed.



These results describe the tested development state and should be revalidated after relevant code or data changes.



\### Running dbt



Run these commands from the repository root after configuring the dbt BigQuery profile and credentials:



```powershell

dbt ls --project-dir .\\dbt --resource-type model

dbt debug --project-dir .\\dbt

dbt run --project-dir .\\dbt

dbt test --project-dir .\\dbt

```



\### Team Workflow



Team members work in their assigned branches and push changes to the shared CareFlow GitHub repository. Test changes before committing, and coordinate integration with the main branch.

