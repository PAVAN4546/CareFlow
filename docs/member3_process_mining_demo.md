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
