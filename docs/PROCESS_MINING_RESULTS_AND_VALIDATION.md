# CareFlow – Process Mining Results and Validation Report

## 1. Introduction

The CareFlow Process Mining module analyzes synthetic Emergency Room patient event data to understand patient journeys, activity sequences, process variants, and potential operational bottlenecks.

This report documents the process-mining implementation, analytical outputs, and validation status.

## 2. Dataset Summary

The integrated synthetic event dataset contains:

| Metric | Value |
|---|---:|
| Total patient cases | 1,000 |
| Total event records | 5,952 |
| Unique event IDs | 5,952 |
| Distinct activity types | 8 |
| Duplicate event IDs | 0 |

## 3. Process Mining Implementation

The process-mining implementation includes the following analytical components.

### 3.1 Event Log Processing

- Loads patient event records.
- Organizes events by patient case.
- Processes timestamps chronologically.
- Reconstructs individual patient journeys.
- Prepares event sequences for process analysis.

### 3.2 Activity Frequency Analysis

Examines how frequently different activities occur in the patient event log.

This analysis supports understanding the distribution of activities across the simulated hospital workflow.

### 3.3 Patient Journey Analysis

Reconstructs patient pathways using chronological event sequences.

The analysis helps identify different routes followed by patients through the simulated ER workflow.

### 3.4 Process Variant Analysis

Identifies distinct activity sequences and their frequencies.

Process variants help explain differences in patient journeys and workflow patterns.

### 3.5 Activity Transition Analysis

Examines consecutive activity transitions to understand movement between stages of the patient journey.

### 3.6 Re-Triage Analysis

Identifies repeated triage events and the patient cases associated with them.

This analysis provides a basis for investigating repeated triage patterns.

### 3.7 Bottleneck Analysis

Examines activity-level duration patterns and process transitions to identify potential operational bottlenecks.

## 4. Generated Analytical Outputs

The process-mining modules generate the following outputs:

| Output | Purpose |
|---|---|
| activity_counts.csv | Activity frequency analysis |
| patient_journeys.csv | Patient journey reconstruction |
| activity_transitions.csv | Consecutive activity transitions |
| retriage_analysis.csv | Re-triage pattern analysis |
| activity_frequency.csv | Activity frequency compatibility output |
| process_variants.csv | Process variant analysis |

The generated output directory is configurable through the process-mining module.

## 5. Testing and Quality Assurance

The integrated Python test suite was executed successfully.

| Validation | Result |
|---|---|
| Python unit tests | 43 passed |
| Ruff code quality checks | Passed |
| Git whitespace checks | Passed |
| Process-mining integration tests | Included in test suite |

Two pandas timestamp-related warnings appeared during testing. They did not cause test failures.

## 6. Integration with Power BI

Process-mining outputs complement the Power BI reporting module.

The integration supports analysis of:

- Patient journey patterns
- Activity distributions
- Process transitions
- Re-triage patterns
- Potential bottlenecks

The Power BI export validation independently completed 20 checks successfully.

## 7. Limitations

1. The dataset is synthetically generated.
2. Results should not be interpreted as actual hospital performance.
3. Event intervals are not verified clinical waiting times.
4. Process patterns do not establish the causes of operational delays.
5. Further validation with real-world operational data would be required before practical deployment.

## 8. Conclusion

The CareFlow Process Mining module provides a structured approach to analyzing patient journeys, process variants, activity transitions, and repeated triage patterns.

Its outputs support the broader CareFlow project by providing process-level insights that can be reviewed alongside Power BI dashboards.

**Project:** CareFlow – Clinical Pathway Process Mining  
**Module:** Process Mining and Bottleneck Analysis  
**Contributor:** Member 3  
**Dataset:** Synthetic hospital patient event log