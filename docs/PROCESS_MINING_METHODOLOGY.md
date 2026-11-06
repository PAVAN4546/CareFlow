# CareFlow – Process Mining Methodology

## 1. Introduction

CareFlow is a healthcare operations analytics project that uses process mining to understand patient journeys in an Emergency Room (ER) environment.

The objective is to analyze patient event sequences, identify frequently occurring process paths, examine re-triage patterns, and identify potential operational bottlenecks.

## 2. Objectives

- Discover patient journey patterns from event-log data.
- Analyze activity frequencies and transitions.
- Identify common process variants.
- Examine re-triage events and affected patient cases.
- Analyze activity-level duration patterns.
- Generate insights that can support healthcare operational improvements.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| PM4Py | Process mining |
| Pandas | Event-log manipulation |
| Matplotlib | Visualization |
| CSV | Input and output data exchange |
| GitHub | Version control and collaboration |

## 4. Dataset Overview

The project uses a synthetic hospital event dataset.

The integrated dataset contains:

- Total patient cases: 1,000
- Total events: 5,952
- Distinct activity types: 8

The event log includes patient case identifiers, activity names, timestamps, and associated event attributes.

## 5. Process Mining Methodology

### 5.1 Event Log Preparation

The event data is loaded and checked for required columns, missing values, duplicate event identifiers, and valid timestamps.

Events are organized by patient case and chronological order to reconstruct patient journeys.

### 5.2 Process Discovery

Process discovery is used to understand how patients move through the ER workflow.

The analysis examines:

- Activity sequences
- Frequently occurring activities
- Patient journey patterns
- Process variants
- Activity transitions

### 5.3 Re-Triage Analysis

Re-triage analysis examines cases where patients undergo another triage activity.

The analysis helps identify repeated triage patterns and supports further investigation of patient-flow delays.

### 5.4 Bottleneck Analysis

Bottleneck analysis examines activity-level duration patterns and transitions.

It helps identify activities and process stages that may require further operational investigation.

## 6. Generated Outputs

The process-mining modules generate analytical outputs for further review and visualization.

| Output | Description |
|---|---|
| Activity counts | Frequency of each activity |
| Patient journeys | Chronological activity sequences |
| Activity transitions | Movement between consecutive activities |
| Re-triage analysis | Repeated triage activity patterns |
| Process variants | Distinct patient journey sequences |
| Bottleneck analysis | Activity-level duration insights |

## 7. Testing and Validation

The integrated project test suite currently reports 43 passed tests.

The testing process covers data validation, process-mining functionality, activity transitions, and analytical outputs.

The process-mining modules should be tested whenever changes are made to event-log processing or analytical logic.

## 8. Limitations

- The dataset is synthetic and does not represent actual hospital records.
- Observed event intervals should not automatically be interpreted as verified clinical waiting times.
- Process patterns indicate associations and do not establish the causes of delays.
- Findings should be interpreted as operational analysis rather than clinical recommendations.

## 9. Conclusion

The CareFlow process-mining module provides a structured approach to understanding patient journeys, activity transitions, process variants, and re-triage patterns.

The outputs can support further analysis through Power BI and help communicate potential opportunities for improving ER workflow efficiency.

---

**Project:** CareFlow – Clinical Pathway Process Mining  
**Module:** Process Mining and Bottleneck Analysis  
**Tools:** Python, PM4Py, Pandas, CSV