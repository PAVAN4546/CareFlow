CareFlow — Synthetic Data Generation Guide

1. Purpose

This guide explains how to generate, validate, and test synthetic emergency-room patient event data for the CareFlow process-mining project.

The data is simulated for educational and analytical purposes. It does not represent real patients or actual hospital performance.

2. Prerequisites

Install Python 3.11 or a compatible Python version and Git.

From the project root, activate the virtual environment.

Windows PowerShell:

python -m venv .venv
.\.venv\Scripts\Activate.ps1

Install dependencies:

python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt

3. Project Files

- "python/generate_data.py" — generates synthetic patient event records.
- "python/validate_data.py" — checks data-quality rules.
- "tests/test_generate_data.py" — tests the generator.
- "tests/test_validate_data.py" — tests validation behavior.
- "data/raw/patient_events.csv" — generated event-log output.
- "requirements.txt" — runtime dependencies.
- "requirements-dev.txt" — runtime and development dependencies.

4. Generate Synthetic Data

Run the following command from the project root:

python -m python.generate_data --patients 100 --seed 42 --loopback-probability 0.25

Parameters:

- "--patients": number of synthetic patient cases to generate.
- "--seed": random seed for reproducible output.
- "--loopback-probability": configured probability of a patient receiving a reassessment loop.
- "--output": optional destination for the generated CSV.

Example with a custom output path:

python -m python.generate_data --patients 500 --seed 42 --loopback-probability 0.25 --output data/raw/patient_events.csv

The default output path is "data/raw/patient_events.csv". The output directory is created automatically when needed.

5. Event-Log Schema

The generated CSV contains these seven columns:

Column| Description
"Event_ID"| Unique identifier for an event record
"Case_ID"| Identifier linking events belonging to one patient case
"Activity_Name"| Activity performed during the simulated patient journey
"Timestamp"| Simulated event date and time
"Department"| Department associated with the activity
"Doctor_ID"| Simulated doctor identifier when applicable
"Paperwork_Status"| "Pending" or "Complete"

Expected activities include Registration, Triage, Doctor Consultation, Lab Test, X-Ray, Re-Triage, Treatment, and Discharge.

Not every case contains every activity. The pathway depends on the configured simulation probabilities.

6. Validate the Generated Data

Generate the dataset first, then run:

python -m python.validate_data

A successful validation should print:

DATA VALIDATION PASSED

If validation fails, review the reported errors and correct the generator or input data before using the CSV in downstream analysis.

7. Run Automated Tests

Run the full test suite:

python -m pytest -v

The tests check the generator's output structure, patient counts, unique event IDs, reproducibility, and validation behavior.

Use the actual test summary as the record of success. Do not assume that every test passed without checking the output.

8. Inspect the CSV

Display the first five records in PowerShell:

Import-Csv data/raw/patient_events.csv | Select-Object -First 5

Check the number of event records:

(Import-Csv data/raw/patient_events.csv).Count

Check the number of distinct patient cases:

(Import-Csv data/raw/patient_events.csv | Select-Object -ExpandProperty Case_ID -Unique).Count

Each patient normally generates multiple events, so the event count is expected to exceed the number of cases.

9. Reproducibility and Interpretation

Using the same seed and parameters should reproduce the same generated records in the same environment.

The configured loopback probability is a simulation input, not a measured hospital loopback rate. Actual loopback frequency must be calculated from the generated event log.

Similarly, any claimed reduction in waiting time must be supported by a defined baseline, an explicit calculation, and the relevant event timestamps. Synthetic results must not be presented as real hospital findings.

10. Git and Data-Safety Rules

Work on the assigned "member1-data" branch. Commit source code, tests, and documentation.

Check the working tree before committing:

git status

Stage the documentation:

git add docs/data_generation_guide.md
git commit -m "docs(data): add synthetic data generation guide"
git push origin member1-data

Generated CSV files and virtual environments should remain excluded from Git unless the team explicitly agrees otherwise.

Never commit credentials, API keys, ".env" files, or real patient information.

11. Troubleshooting

Python command not found: Verify Python installation with "python --version".

Module not found: Activate ".venv" and install the dependencies from "requirements-dev.txt".

CSV not found: Run the generator from the project root before running the validator.

Tests fail: Read the traceback, fix the underlying issue, and rerun the relevant tests and the full suite.

Git reports untracked files: Review the file list and stage only the intended source, test, or documentation files.