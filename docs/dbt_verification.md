# CareFlow dbt and BigQuery Verification

## Build Status
- BigQuery connection: Verified through successful dbt build.
- Models built: 5 of 5 successful.
- Data tests: 25 passed, 0 failed.
- Build errors: 0.
- Analytics dataset: careflow_analytics.

## Verified KPI Results

| KPI | BigQuery Value |
|---|---:|
| Total patients | 1000 |
| Total events | 5952 |
| Re-triage events | 245 |
| Patients with re-triage | 245 |
| Re-triage rate (%) | 24.50 |
| Registration events | 1000 |
| Doctor consultation events | 1245 |

## Remaining Integration Work
- Compare all BigQuery KPI columns with the Power BI dashboard.
- Verify the clipped chart label fix.
- Validate process-mining outputs with Member 3.

Note: These results are based on the successful dbt build and the BigQuery KPI query executed on October 27, 2026.
