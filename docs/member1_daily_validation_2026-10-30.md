# CareFlow - Member 1 Daily Data Validation

Date: 30 October 2026
Branch: member1-data

## Dataset
- Total events: 5,952
- Unique patients: 1,000
- Unique event IDs: 5,952
- Duplicate event IDs: 0
- Activity types: 8

## Data Quality
- Quality metrics generated: 33
- Missing required fields: 0
- Missing Doctor_ID: 3,462
- Missing Doctor_ID during Doctor Consultation: 0
- Patients with re-triage: 245
- Re-triage rate: 24.5%

## Patient Journey Validation
- Patients checked: 1,000
- Patients without exactly one Registration: 0
- Patients without exactly one Discharge: 0
- Patients with invalid timestamps: 0
- Patients with out-of-order timestamps: 0

## Automated Checks
- Pytest: 27 passed
- Ruff: All checks passed

## Output
outputs/data_quality_summary.csv

All validation checks completed successfully.
