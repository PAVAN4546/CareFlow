# CareFlow – Final Process Mining Results

## Dataset
- Patient cases: 1,000
- Events analyzed: 5,952
- Recorded consecutive-event transitions: 4,952
- Unique transition types: 12

## PM4Py Process Discovery
- Directly-follows graph transitions: 12
- Start activities: Registration
- End activities: Discharge
- Process discovery: Completed

## Bottleneck Analysis
The top five transitions by 90th-percentile recorded elapsed time:

| Transition | P90 elapsed time |
|---|---:|
| Doctor Consultation → Re-Triage | 42.0 minutes |
| Doctor Consultation → X-Ray | 41.6 minutes |
| X-Ray → Treatment | 41.3 minutes |
| Registration → Triage | 41.0 minutes |
| Treatment → Discharge | 41.0 minutes |

## Re-Triage Analysis
- Re-Triage events: 245
- Re-Triage transition types: 4

## Generated Outputs
- PM4Py directly-follows graph
- Start activity summary
- End activity summary
- Performance directly-follows graph
- Process tree
- Bottleneck transition summary
- Re-Triage transition analysis
- Top five bottleneck transitions

## Interpretation and Limitations
Elapsed time represents the recorded interval between consecutive events for a patient case. It is not independently verified hospital waiting time and does not establish the cause of a delay.

The project uses synthetic patient event data and is intended for academic process analytics.
