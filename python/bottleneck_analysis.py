from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT_DIR / "data" / "raw" / "patient_events.csv"
OUTPUT_DIR = ROOT_DIR / "outputs" / "bottleneck_analysis"

REQUIRED_COLUMNS = {
    "Event_ID",
    "Case_ID",
    "Activity_Name",
    "Timestamp",
}


def analyze_bottlenecks():
    """Analyze recorded elapsed time between consecutive patient activities."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input event log not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    if df[list(REQUIRED_COLUMNS)].isnull().any().any():
        raise ValueError("Required columns contain missing values.")

    df["Timestamp"] = pd.to_datetime(
    df["Timestamp"],
    format="mixed",
    errors="coerce",
    utc=True,
    )
   

    if df["Timestamp"].isnull().any():
        raise ValueError("Invalid timestamps found in event log.")

    df = df.sort_values(
        ["Case_ID", "Timestamp", "Event_ID"]
    ).copy()

    # Calculate elapsed time from the previous activity per patient.
    df["Previous_Activity"] = (
        df.groupby("Case_ID")["Activity_Name"].shift(1)
    )

    df["Previous_Timestamp"] = (
        df.groupby("Case_ID")["Timestamp"].shift(1)
    )

    df["Elapsed_Seconds"] = (
        df["Timestamp"] - df["Previous_Timestamp"]
    ).dt.total_seconds()

    transitions = df.dropna(
        subset=["Previous_Activity", "Elapsed_Seconds"]
    ).copy()

    if (transitions["Elapsed_Seconds"] < 0).any():
        raise ValueError(
            "Negative elapsed times found. Check event ordering."
        )

    transitions = transitions.rename(
        columns={
            "Previous_Activity": "from_activity",
            "Activity_Name": "to_activity",
        }
    )

    # Aggregate transition performance.
    grouped = transitions.groupby(
        ["from_activity", "to_activity"]
    )["Elapsed_Seconds"]

    summary = grouped.agg(
        transition_count="count",
        mean_seconds="mean",
        median_seconds="median",
        max_seconds="max",
        case_count="count",
    ).reset_index()

    # Count distinct patient cases separately.
    distinct_cases = (
        transitions.groupby(
            ["from_activity", "to_activity"]
        )["Case_ID"]
        .nunique()
        .reset_index(name="case_count")
    )

    summary = summary.drop(columns=["case_count"]).merge(
        distinct_cases,
        on=["from_activity", "to_activity"],
        how="left",
    )

    percentile_90 = (
        transitions.groupby(
            ["from_activity", "to_activity"]
        )["Elapsed_Seconds"]
        .quantile(0.90)
        .reset_index(name="p90_seconds")
    )

    summary = summary.merge(
        percentile_90,
        on=["from_activity", "to_activity"],
        how="left",
    )

    # Convert seconds to minutes for easier interpretation.
    time_columns = [
        "mean_seconds",
        "median_seconds",
        "p90_seconds",
        "max_seconds",
    ]

    for column in time_columns:
        summary[column.replace("_seconds", "_minutes")] = (
            summary[column] / 60
        ).round(2)

    summary = summary.sort_values(
        "mean_minutes",
        ascending=False,
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    summary.to_csv(
        OUTPUT_DIR / "bottleneck_transition_summary.csv",
        index=False,
    )

    # Extract transitions involving Re-Triage.
    retriage = summary[
        summary["from_activity"].eq("Re-Triage")
        | summary["to_activity"].eq("Re-Triage")
    ].copy()

    retriage.to_csv(
        OUTPUT_DIR / "retriage_transition_analysis.csv",
        index=False,
    )

    # Export the top 5 transitions by 90th-percentile elapsed time.
    top_bottlenecks = summary.sort_values(
        "p90_minutes",
        ascending=False,
    ).head(5)

    top_bottlenecks.to_csv(
        OUTPUT_DIR / "top_5_bottlenecks.csv",
        index=False,
    )

    print("\n" + "=" * 55)
    print("CAREFLOW BOTTLENECK ANALYSIS COMPLETED")
    print("=" * 55)
    print(f"Events analyzed: {len(df)}")
    print(f"Patient cases: {df['Case_ID'].nunique()}")
    print(f"Recorded transitions: {len(transitions)}")
    print(f"Unique transition types: {len(summary)}")
    print(f"Re-Triage transition types: {len(retriage)}")
    print(f"Output directory: {OUTPUT_DIR.resolve()}")
    print("\nTop 5 transitions by P90 elapsed time:")
    print(
        top_bottlenecks[
            [
                "from_activity",
                "to_activity",
                "case_count",
                "mean_minutes",
                "p90_minutes",
            ]
        ].to_string(index=False)
    )

    return summary


def main():
    analyze_bottlenecks()


if __name__ == "__main__":
    main()