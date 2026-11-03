from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "data" / "raw" / "patient_events.csv"
OUTPUT_DIR = ROOT / "outputs"

REQUIRED_COLUMNS = [
    "Event_ID",
    "Case_ID",
    "Activity_Name",
    "Timestamp",
    "Department",
    "Doctor_ID",
    "Paperwork_Status",
]


def main(input_file=INPUT_FILE, output_dir=OUTPUT_DIR):
    if not input_file.exists():
        raise FileNotFoundError(f"Dataset not found: {input_file}")

    output_dir.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(input_file)

    missing = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"], errors="coerce"
    )

    if df["Timestamp"].isna().any():
        raise ValueError("Some timestamps are missing or invalid.")

    if df["Event_ID"].isna().any():
        raise ValueError("Event_ID contains missing values.")

    if df["Event_ID"].duplicated().any():
        raise ValueError("Duplicate Event_ID values detected.")

    if df["Case_ID"].isna().any() or df["Activity_Name"].isna().any():
        raise ValueError("Case_ID or Activity_Name contains missing values.")

    df["Activity_Name"] = df["Activity_Name"].astype(str).str.strip()

    if df["Activity_Name"].eq("").any():
        raise ValueError("Activity_Name contains empty values.")

    df = df.sort_values(
        ["Case_ID", "Timestamp", "Event_ID"]
    ).reset_index(drop=True)

    # 1. Activity frequency
    activity_counts = (
        df.groupby("Activity_Name")
        .agg(
            event_count=("Event_ID", "count"),
            unique_cases=("Case_ID", "nunique"),
        )
        .reset_index()
        .sort_values("event_count", ascending=False)
    )
    activity_counts.to_csv(
        output_dir / "activity_counts.csv", index=False
    )

    # 2. Ordered patient journeys
    journeys = (
        df.groupby("Case_ID")
        .agg(
            event_count=("Event_ID", "count"),
            first_event=("Timestamp", "min"),
            last_event=("Timestamp", "max"),
            activities=(
                "Activity_Name",
                lambda values: " > ".join(values),
            ),
        )
        .reset_index()
    )

    journeys["elapsed_minutes"] = (
        journeys["last_event"] - journeys["first_event"]
    ).dt.total_seconds() / 60

    journeys.to_csv(
        output_dir / "patient_journeys.csv", index=False
    )

    # 3. Directly-follows activity transitions
    df["next_activity"] = (
        df.groupby("Case_ID")["Activity_Name"].shift(-1)
    )

    transitions = df.dropna(subset=["next_activity"])

    transition_counts = (
        transitions.groupby(["Activity_Name", "next_activity"])
        .size()
        .reset_index(name="transition_count")
        .rename(
            columns={
                "Activity_Name": "from_activity",
                "next_activity": "to_activity",
            }
        )
        .sort_values("transition_count", ascending=False)
    )

    transition_counts.to_csv(
        output_dir / "activity_transitions.csv", index=False
    )

    # 4. Re-triage analysis
    df["previous_activity"] = (
        df.groupby("Case_ID")["Activity_Name"].shift(1)
    )
    df["previous_timestamp"] = (
        df.groupby("Case_ID")["Timestamp"].shift(1)
    )

    retriage = df[
        df["Activity_Name"].str.casefold() == "re-triage"
    ].copy()

    retriage["minutes_since_previous_event"] = (
        retriage["Timestamp"] - retriage["previous_timestamp"]
    ).dt.total_seconds() / 60

    retriage_analysis = retriage[
        [
            "Event_ID",
            "Case_ID",
            "Timestamp",
            "Department",
            "Paperwork_Status",
            "previous_activity",
            "minutes_since_previous_event",
        ]
    ].rename(columns={"Timestamp": "retriage_timestamp"})

    retriage_analysis.to_csv(
        output_dir / "retriage_analysis.csv", index=False
    )

    # 5. Summary report
    print("\nPROCESS MINING ANALYSIS COMPLETED")
    print("---------------------------------")
    print(f"Input events: {len(df)}")
    print(f"Unique patient cases: {df['Case_ID'].nunique()}")
    print(f"Unique activities: {df['Activity_Name'].nunique()}")
    print(f"Re-triage events: {len(retriage)}")
    print(f"Output directory: {output_dir}")

    print("\nActivity counts:")
    print(activity_counts.to_string(index=False))

    print("\nTop 10 activity transitions:")
    print(transition_counts.head(10).to_string(index=False))

    print("\nRe-triage events by previous activity:")
    print(
        retriage["previous_activity"]
        .value_counts(dropna=False)
        .to_string()
    )


if __name__ == "__main__":
    main()