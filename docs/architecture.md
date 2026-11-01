\# CareFlow System Architecture



\## 1. Project Overview



CareFlow is a Clinical Pathway Process Mining

project designed to analyze simulated emergency

department patient journeys.



\## 2. System Architecture



\### Module 1: Data Generation and Validation

\- Generate synthetic patient event records.

\- Validate required columns and data types.

\- Check unique event identifiers.

\- Validate timestamps and chronological order.

\- Generate data quality reports.



\### Module 2: BigQuery and dbt

\- Load validated patient event data into BigQuery.

\- Transform raw records using dbt.

\- Create staging and analytical models.

\- Generate KPI and trend tables.



\### Module 3: Process Mining

\- Analyze patient activity sequences.

\- Discover patient pathways.

\- Analyze activity transitions.

\- Identify re-triage patterns and potential bottlenecks.



\### Module 4: Power BI

\- Integrate analytical outputs.

\- Build four interactive dashboard pages.

\- Validate KPIs and visualizations.

\- Prepare the final demonstration.



\## 3. Data Flow



Synthetic Data Generation

&#x20;       |

&#x20;       v

Raw Patient Event CSV

&#x20;       |

&#x20;       v

Data Validation

&#x20;       |

&#x20;       v

BigQuery Data Ingestion

&#x20;       |

&#x20;       v

dbt Transformations

&#x20;       |

&#x20;       v

Analytical Models

&#x20;       |

&#x20;       v

Process Mining and Power BI

&#x20;       |

&#x20;       v

Final Project Demonstration



\## 4. Technologies



\- Python

\- Pandas

\- NumPy

\- SQL

\- Google BigQuery

\- dbt

\- PM4Py

\- Power BI

\- Excel

\- Git and GitHub



\## 5. Dataset Baseline



\- Patient cases: 1000

\- Total events: 5952

\- Activity types: 8

\- Duplicate Event IDs: 0



\## 6. Repository Integration



All team members work within the shared CareFlow

GitHub repository using their respective branches.



The final project integrates all four modules

into a single analytical solution.

