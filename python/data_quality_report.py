from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = [
    "Event_ID",
    "Case_ID",
    "Activity_Name",
    "Timestamp",
    "Department",
    "Doctor_ID",
    "Paperwork_Status",
]


def generate_data_quality_report(
    csv_path: str | Path = "data/raw/patient_events.csv",
    output_path: str | Path = "outputs/data_quality_summary.csv",
) -> pd.DataFrame:
    """Generate summary metrics from a patient-event CSV file."""
    csv_path = Path(csv_path)
    output_path = Path(output_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")

    df = pd.read_csv(csv_path)

    if df.empty:
        raise ValueError("Dataset contains no event records.")

    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(df.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    case_counts = df.groupby("Case_ID", dropna=False).size()
    retriage_mask = df["Activity_Name"].eq("Re-Triage")
    retriage_cases = df.loc[retriage_mask, "Case_ID"].nunique()

    metrics = [
        ("total_events", len(df), "Total rows in the event dataset."),
        ("unique_patient_cases", df["Case_ID"].nunique(),
         "Number of distinct patient case IDs."),
        ("unique_event_ids", df["Event_ID"].nunique(),
         "Number of distinct event IDs."),
        ("duplicate_event_id_rows", int(df["Event_ID"].duplicated().sum()),
         "Repeated Event_ID rows after the first occurrence."),
        ("distinct_activities", df["Activity_Name"].nunique(),
         "Number of distinct activity _names."),
        ("retriage_event_rows", int(retriage_mask.sum()),
         "Number of rows representing Re-Triage events."),
        ("cases_with_retriage", int(retriage_cases),
         "Number of distinct cases containing Re-Triage."),
        ("cases_with_retriage_pct",
         round(retriage_cases / df["Case_ID"].nunique() * 100, 2)
         if df["Case_ID"].nunique() else 0,
         "Percentage of distinct patient cases containing Re-Triage."),
        ("average_events_per_case", round(case_counts.mean(), 2),
         "Average number of event rows per patient case."),
        ("minimum_events_per_case", int(case_counts.min()),
         "Smallest number of event rows for any patient case."),
        ("maximum_events_per_case", int(case_counts.max()),
         "Largest number of event rows for any patient case."),
    ]

    for column in REQUIRED_COLUMNS:
        missing_count = int(df[column].isna().sum())
        blank_count = (
            int(df[column].astype("string").str.strip().eq("").fillna(False).sum())
            if df[column].dtype == "object" else 0
        )
        metrics.append((
            f"missing_values__{column}",
            missing_count,
            f"Null values in {column}.",
        ))
        metrics.append((
            f"blank_values__{column}",
            blank_count,
            f"Blank text values in {column}.",
        ))

    for activity, count in df["Activity_Name"].value_counts(
        dropna=False
    ).items():
        metrics.append((
            f"activity_count__{activity}",
            int(count),
            f"Number of event rows for activity {activity}.",
        ))

    report = pd.DataFrame(
        metrics, columns=["metric_name", "metric_value", "description"]
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(output_path, index=False, encoding="utf-8")

    print(f"Events summarized: {len(df)}")
    print(f"Patient cases: {df['Case_ID'].nunique()}")
    print(f"Report metrics: {len(report)}")
    print(f"Report saved to: {output_path.resolve()}")

    return report


if __name__ == "__main__":
    generate_data_quality_report()






