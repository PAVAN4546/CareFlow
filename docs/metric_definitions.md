# \# CareFlow — Metric Definitions

#

# \## 1. Overview

#

# This document defines the key metrics used in the CareFlow Clinical Pathway Process Mining project.

#

# The metrics are derived from the synthetic patient event dataset using Python, BigQuery/dbt, PM4Py, and Power BI.

#

# \*\*Dataset:\*\* Synthetic patient event log

# \*\*Verified dataset size:\*\* 1,000 patient cases and 5,952 events.

#

# \---

#

# \## 2. Verified KPI Mart

#

# \*\*Source relation:\*\* `careflow\_analytics.mart\_careflow\_kpis`

#

# The following values were verified in the project KPI mart.

#

# | Metric | Verified value | Definition |

# |---|---:|---|

# | Total patients | 1,000 | Patient cases represented in the KPI mart |

# | Total events | 5,952 | Total recorded patient events |

# | Re-Triage events | 245 | Events classified as Re-Triage |

# | Patients with Re-Triage | 245 | Patients counted by the KPI mart as having Re-Triage |

# | Registration events | 1,000 | Events classified as Registration |

# | Doctor Consultation events | 1,245 | Events classified as Doctor Consultation |

# | Discharge events | 1,000 | Events classified as Discharge |

#

# These values describe the current synthetic dataset and must be revalidated after changes to the source data or dbt models.

#

# \## 3. Re-Triage Rate

#

# \*\*Verified value:\*\* 24.50%

#

# \*\*Calculation:\*\*

#

# Re-Triage Rate = (Patients with Re-Triage / Total Patients) × 100

#

# Using the verified results:

#

# 245 / 1,000 × 100 = 24.50%

#

# \*\*Interpretation:\*\* This metric represents the percentage of patient cases containing Re-Triage according to the KPI mart. It does not establish the reason for Re-Triage.

#

# \---

#

# \## 4. Executive Overview Metrics

#

# \### Total Patients

#

# The number of distinct patient cases represented in the dataset.

#

# \*\*Calculation:\*\* Distinct count of `Case\_ID`.

#

# \*\*Verified value:\*\* 1,000.

#

# \### Total Events

#

# The number of recorded event records.

#

# \*\*Calculation:\*\* Count of validated `Event\_ID` values.

#

# \*\*Verified value:\*\* 5,952.

#

# \### Re-Triage Events

#

# The number of event records where `Activity\_Name` is Re-Triage.

#

# \*\*Verified value:\*\* 245.

#

# \### Average Journey Duration

#

# The average recorded first-to-last event interval across patient cases.

#

# For each case:

#

# Journey Duration = Last Event Timestamp − First Event Timestamp

#

# The average is calculated across valid patient cases and expressed in minutes.

#

# \*\*Previously verified value:\*\* 122.44 minutes.

#

# \*\*Interpretation:\*\* This represents the recorded event-log journey interval, not verified real-world hospital waiting time.

#

# \---

#

# \## 5. Patient Journey Metrics

#

# \### Patient Activity Sequence

#

# The ordered list of activities recorded for a selected `Case\_ID`.

#

# \*\*Calculation:\*\* Group events by Case\_ID and order them by Timestamp.

#

# \### Patient Re-Triage Status

#

# Indicates whether a patient case contains at least one Re-Triage event.

#

# \*\*Calculation:\*\* Check whether the selected case contains an event with `Activity\_Name` equal to Re-Triage.

#

# \### Patient Event Details

#

# Displays the recorded event information for the selected patient case, including activity, timestamp, department, and other available fields.

#

# These are case-level descriptive metrics and do not establish clinical outcomes.

#

# \---

#

# \## 6. Bottleneck Analysis Metrics

#

# The bottleneck analysis uses consecutive event pairs within each patient case.

#

# Events are ordered chronologically before transition calculations.

#

# \### Recorded Transitions

#

# The total number of consecutive event pairs across patient cases.

#

# \*\*Calculation:\*\* For each case containing N events, the number of consecutive transitions is N − 1.

#

# \*\*Verified value:\*\* 4,952.

#

# \### Unique Transition Types

#

# The number of distinct source and destination activity combinations.

#

# Example:

#

# `Registration → Triage`

#

# \*\*Verified value:\*\* 12.

#

# \### Re-Triage Transition Types

#

# The number of distinct transition combinations involving Re-Triage as a source or destination activity, according to the analysis output.

#

# \*\*Verified value:\*\* 4.

#

# \### Transition Frequency

#

# The number of times a particular activity transition occurs.

#

# \*\*Example:\*\*

#

# `Registration → Triage`

#

# The current dataset contains 1,000 occurrences of this transition.

#

# \### Mean Elapsed Time

#

# The arithmetic average of elapsed minutes between consecutive recorded events for a transition type.

#

# \### P90 Elapsed Time

#

# The 90th percentile of recorded elapsed minutes for a transition type.

#

# It represents a high-end percentile of the observed event-to-event intervals.

#

# \### Verified Top Five P90 Intervals

#

# | Transition | P90 elapsed time |

# |---|---:|

# | Doctor Consultation → Re-Triage | 42.0 minutes |

# | Doctor Consultation → X-Ray | 41.6 minutes |

# | X-Ray → Treatment | 41.3 minutes |

# | Registration → Triage | 41.0 minutes |

# | Treatment → Discharge | 41.0 minutes |

#

# \*\*Important:\*\* These are recorded elapsed intervals between consecutive events. They must not be described as verified hospital waiting times or evidence of operational causality.

#

# \---

#

# \## 7. Process Discovery Metrics

#

# \### Start Activities

#

# Activities identified as the first recorded activity in a patient case.

#

# \*\*Verified result:\*\* 1 start activity.

#

# \*\*Activity:\*\* Registration.

#

# \### End Activities

#

# Activities identified as the final recorded activity in a patient case.

#

# \*\*Verified result:\*\* 1 end activity.

#

# \*\*Activity:\*\* Discharge.

#

# \### Cases Started

#

# The number of patient cases represented in the process discovery start-activity output.

#

# \*\*Verified value:\*\* 1,000.

#

# \### Cases Completed

#

# The number of patient cases represented in the process discovery end-activity output.

#

# \*\*Verified value:\*\* 1,000.

#

# \### Directly-Follows Graph Transitions

#

# The distinct activity transitions identified from consecutive events in the process event log.

#

# \*\*Verified value:\*\* 12 transition types.

#

# \### Process Variants

#

# A process variant is an ordered sequence of activities observed within a patient case.

#

# The previously verified process-insights output identified six distinct process variants.

#

# The most frequent complete sequence was:

#

# `Registration → Triage → Doctor Consultation → Treatment → Discharge`

#

# \*\*Previously verified case count:\*\* 415.

#

# \---

#

# \## 8. Cross-Platform Validation

#

# Metrics should be compared across Python, BigQuery/dbt, and Power BI when the underlying definitions and filters are equivalent.

#

# Previously verified comparisons include:

#

# \- Total events: 5,952.

# \- Unique patient cases: 1,000.

# \- Distinct activities: 8.

# \- Re-Triage events: 245.

# \- Patients with Re-Triage: 245.

# \- Re-Triage rate: 24.50%.

# \- Registration → Triage transition: 1,000 occurrences.

# \- Treatment → Discharge transition: 1,000 occurrences.

#

# Metric comparisons must use consistent event ordering, case definitions, date filters, and treatment of missing values.

#

# \---

#

# \## 9. Interpretation Notes and Limitations

#

# \- All results come from synthetic CareFlow event data.

# \- Event counts and patient counts are different measures, even when their values happen to match.

# \- Re-Triage rate describes the share of represented patient cases with Re-Triage.

# \- Re-Triage counts do not establish the cause of Re-Triage.

# \- Event-log counts alone do not establish real-world hospital waiting times.

# \- Elapsed timestamp differences are descriptive measurements of recorded intervals.

# \- Transition frequencies do not prove operational causality.

# \- Formal process conformance requires a defined expected pathway and documented deviation rules.

# \- KPI values must be revalidated after changing source data, transformations, or metric definitions.

#

# \---

#

# \*\*Project:\*\* CareFlow — Clinical Pathway Process Mining

# \*\*Documentation:\*\* Metric Definitions

# \*\*Data:\*\* Synthetic patient event dataset
