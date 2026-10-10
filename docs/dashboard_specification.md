# CareFlow Dashboard Specification

## Page 1: Executive Overview
- Total unique patients
- Total events
- Average patient journey duration
- Re-triage rate
- Patient volume over time
- Department breakdown

## Page 2: Patient Journey
- Directly-follows process graph
- Transition counts
- Common patient pathways
- Re-triage identification

## Page 3: Bottleneck Analysis
- Average elapsed time between activities
- Median elapsed time between activities
- Most frequent transitions
- Repeated activity analysis
- Paperwork-related re-triage analysis

## Page 4: Conformance Analysis
- Conforming versus non-conforming cases
- Deviation reasons
- Unexpected activity sequences
- Case-level drill-through

## Data and Privacy
- Use synthetic patient data only.
- Validate KPI calculations against Python and SQL outputs.
- Do not interpret elapsed time between event timestamps as measured waiting time.
- Document simulation assumptions and limitations.