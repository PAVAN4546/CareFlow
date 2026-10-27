# CareFlow - Member 3 Process Mining Demo

## Purpose
Analyze simulated patient-event logs to identify patient journeys,
activity transitions, process variants, and re-triage patterns.

## Commands to run
```powershell
python -m python.generate_data --patients 100 --seed 42 --loopback-probability 0.25
python -m python.validate_data
python -m python.process_mining
python -m pytest tests/test_process_mining.py -v
```

Note: Run the generator only when you intend to regenerate the dataset.

## Verified demo results
- Patient cases: 100
- Event records: 606
- Distinct process variants: 6
- Patients with re-triage: 30
- Data validation: passed
- Process-mining tests: 4 passed

## Example activity transitions
- Registration -> Triage: 100
- Triage -> Doctor Consultation: 100
- Doctor Consultation -> Treatment: 71
- Doctor Consultation -> Lab Test: 36
- Re-Triage -> Doctor Consultation: 30

## Generated outputs
- outputs/activity_counts.csv
- outputs/activity_frequency.csv
- outputs/activity_transitions.csv
- outputs/patient_journeys.csv
- outputs/process_variants.csv
- outputs/retriage_analysis.csv

Generated CSV outputs are ignored by Git under the current
.gitignore configuration. Run the analysis to regenerate them.

## Interpretation and limitations
These results come from simulated data. The 30 re-triage figure
represents patient cases with re-triage in this run. It is not
a real hospital performance metric.

Elapsed minutes between events are calculated from timestamps.
They should not automatically be interpreted as actual waiting
times or proof of the causes of delays.

## Integration status
This document records the local process-mining demonstration.
The complete integrated pipeline must be verified separately.

## Process Insights Extension — 27 October 2026

### New Module
- Added python/process_insights.py as a separate analysis module.
- Preserved the existing python/process_mining.py implementation.
- Preserved the six original process-mining output filenames.
- Added outputs/process_insights.csv for summary metrics.
- Kept the analysis separate from dataset generation.
- The module reads the existing event log.
- The module does not regenerate or overwrite the source dataset.

### New Metrics
- Total event rows in the input dataset.
- Number of unique patient cases.
- Number of distinct activity names.
- Number of Re-Triage event rows.
- Number of distinct cases containing Re-Triage.
- Percentage of cases containing Re-Triage.
- Average number of events per case.
- Number of distinct process variants.
- Most frequent consecutive activity transition.
- Count of the most frequent transition.
- Most frequent complete patient activity sequence.
- Number of cases following the most frequent sequence.
- Average recorded first-to-last event interval in minutes.

### Automated Testing
- Added tests/test_process_insights.py.
- Tested total event and patient-case counts.
- Tested distinct activity counts.
- Tested re-triage event and affected-case metrics.
- Tested the percentage of cases with re-triage.
- Tested the most frequent transition.
- Tested process-variant metrics.
- Tested rejection of an empty input file.
- Existing process-mining tests passed.
- New process-insights tests passed.
- Combined test result: 8 passed.

### Dataset Used for This Run
- Patient cases reported by the module: 100.
- Event records reported by the module: 606.
- Cases with re-triage reported by the module: 30.
- The figures apply to the current local dataset.
- These figures should not be assumed to describe a later dataset version.

### Interpretation and Limitations
- The source data is simulated.
- Re-Triage event counts and affected-case counts are different metrics.
- A case with multiple Re-Triage events is counted once in the affected-case metric.
- Process variants represent ordered activity sequences.
- Transition counts represent consecutive activities within individual cases.
- Recorded journey duration is calculated from the first and last event timestamps.
- Recorded journey duration is not automatically actual hospital waiting time.
- The most frequent transition does not by itself explain why a delay occurred.
- Results should be recalculated when the source dataset changes.

### Integration Status
- The new summary output is available for local analysis.
- Existing process-mining CSV output names remain unchanged.
- Power BI integration of the new metrics has not yet been verified.
- BigQuery/dbt comparisons remain pending.
- The new metrics should be checked against independently calculated results before final integration.
