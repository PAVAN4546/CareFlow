# CareFlow — Member 3 Process Mining Completion Report

## 1. Responsibility

Member 3 is responsible for process mining, patient journey analysis,
process discovery, transition analysis, bottleneck analysis and
Re-Triage analysis.

## 2. Dataset

The analysis uses the project's simulated patient event log.

| Metric | Result |
|---|---:|
| Patient cases | 1,000 |
| Total events | 5,952 |
| Unique activities | 8 |
| Unique event IDs | 5,952 |
| Duplicate event IDs | 0 |

The dataset is synthetic and does not represent real patient records.

## 3. Implemented modules

### Custom process mining

File: `python/process_mining.py`

Generates:
- Activity counts
- Patient journey sequences
- Activity transitions
- Re-Triage analysis

### Process insights

File: `python/process_insights.py`

Calculates:
- Total events and patient cases
- Activity count
- Re-Triage events and affected cases
- Process variants
- Most common transition
- Average recorded journey duration

### PM4Py process discovery

File: `python/pm4py_discovery.py`

Implements:
- Directly-Follows Graph discovery
- Start and end activity discovery
- Performance DFG discovery
- Inductive Miner process tree discovery
- Process map visualization

Generated files:
- `outputs/pm4py/pm4py_dfg.csv`
- `outputs/pm4py/pm4py_start_activities.csv`
- `outputs/pm4py/pm4py_end_activities.csv`
- `outputs/pm4py/pm4py_performance_dfg.csv`
- `outputs/pm4py/pm4py_process_tree.txt`
- `outputs/pm4py/pm4py_process_map.svg`

### Bottleneck analysis

File: `python/bottleneck_analysis.py`

Calculates:
- Transition frequency
- Distinct patient case count
- Mean elapsed time
- Median elapsed time
- 90th-percentile elapsed time
- Maximum elapsed time
- Re-Triage transition metrics

Generated files:
- `outputs/bottleneck_analysis/bottleneck_transition_summary.csv`
- `outputs/bottleneck_analysis/retriage_transition_analysis.csv`
- `outputs/bottleneck_analysis/top_5_bottlenecks.csv`

## 4. Process discovery findings

The PM4Py Directly-Follows Graph contains 12 transition types.

| Transition | Frequency |
|---|---:|
| Registration → Triage | 1,000 |
| Triage → Doctor Consultation | 1,000 |
| Doctor Consultation → Treatment | 660 |
| Treatment → Discharge | 1,000 |
| Doctor Consultation → Lab Test | 367 |
| Lab Test → Treatment | 272 |
| Re-Triage → Doctor Consultation | 245 |
| Doctor Consultation → Re-Triage | 123 |
| Doctor Consultation → X-Ray | 95 |
| X-Ray → Treatment | 68 |
| Lab Test → Re-Triage | 95 |
| X-Ray → Re-Triage | 27 |

## 5. Re-Triage findings

The dataset contains:
- 245 Re-Triage events
- 245 patient cases with Re-Triage
- 24.5% of patient cases with Re-Triage

The event count and affected patient count are separate metrics,
even though their values match in this dataset.

## 6. Bottleneck findings

Top transitions ranked by recorded 90th-percentile elapsed time:

| Transition | Cases | Mean minutes | P90 minutes |
|---|---:|---:|---:|
| Doctor Consultation → Re-Triage | 123 | 24.24 | 42.0 |
| Doctor Consultation → X-Ray | 95 | 23.95 | 41.6 |
| X-Ray → Treatment | 68 | 24.01 | 41.3 |
| Registration → Triage | 1,000 | 25.01 | 41.0 |
| Treatment → Discharge | 1,000 | 24.76 | 41.0 |

These are recorded elapsed intervals between consecutive activities.
They are not verified departmental waiting times and do not establish
the cause of a delay.

## 7. Automated testing

Member 3 added six bottleneck analysis tests.

Coverage includes:
- Transition metric calculations
- Re-Triage transition identification
- Output file generation
- Missing required columns
- Invalid timestamps
- Single-event patient cases

The complete project test suite currently contains 36 tests,
all of which passed in the recorded validation run.

## 8. Reproduction commands

Run from the repository root using the project virtual environment.

```powershell
.\.venv\Scripts\python.exe -m python.process_mining
.\.venv\Scripts\python.exe -m python.process_insights
.\.venv\Scripts\python.exe -m python.pm4py_discovery
.\.venv\Scripts\python.exe -m python.bottleneck_analysis
.\.venv\Scripts\python.exe -m pytest .\tests\ -v
```

## 9. Power BI handoff

Recommended dashboard metrics:
- Total patient cases
- Total events
- Activity frequencies
- Process transition frequencies
- Re-Triage event count
- Patients with Re-Triage
- Mean and median transition elapsed time
- P90 transition elapsed time
- Top five transitions by P90
- Patient journey and process map

Use the generated CSV reports from the `outputs` directory as
analysis outputs. Coordinate their integration with Member 4.

## 10. Completion summary

Member 3 implemented custom process mining, PM4Py process discovery,
process visualization, process insights, Re-Triage analysis,
bottleneck analysis and automated tests.

Implementation commit:
`259eb2a`

Commit message:
`feat(process-mining): add PM4Py discovery and bottleneck analysis`