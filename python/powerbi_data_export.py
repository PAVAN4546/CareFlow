
"""
CareFlow - Power BI Data Export Module

Purpose:
    Transform hospital event logs into clean, dashboard-ready
    patient journey, activity KPI, and daily trend datasets.

Input:
    data/raw/patient_events.csv

Outputs:
    outputs/powerbi/patient_journey_summary.csv
    outputs/powerbi/activity_kpi_summary.csv
    outputs/powerbi/daily_activity_trend.csv
"""

from pathlib import Path
import sys

import pandas as pd


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "patient_events.csv"

OUTPUT_DIR = PROJECT_ROOT / "outputs" / "powerbi"

PATIENT_OUTPUT = OUTPUT_DIR / "patient_journey_summary.csv"
ACTIVITY_OUTPUT = OUTPUT_DIR / "activity_kpi_summary.csv"
DAILY_OUTPUT = OUTPUT_DIR / "daily_activity_trend.csv"

REQUIRED_COLUMNS = [
    "Event_ID",
    "Case_ID",
    "Activity_Name",
    "Timestamp",
    "Department",
]


# --------------------------------------------------
# 2. LOAD SOURCE DATA
# --------------------------------------------------

def load_event_data():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input dataset not found: {INPUT_FILE}"
        )

    events = pd.read_csv(INPUT_FILE)

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in events.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if events.empty:
        raise ValueError("The event dataset is empty.")

    events["Timestamp"] = pd.to_datetime(
        events["Timestamp"],
        errors="coerce"
    )

    if events["Timestamp"].isna().any():
        raise ValueError(
            "Invalid or missing timestamps found in dataset."
        )

    events["Case_ID"] = events["Case_ID"].astype(str)

    events["Activity_Name"] = (
        events["Activity_Name"].astype(str)
    )

    return events


# --------------------------------------------------
# 3. CREATE PATIENT JOURNEY SUMMARY
# --------------------------------------------------

def create_patient_journey(events):

    patient_summary = (
        events.groupby("Case_ID")
        .agg(
            first_event=("Timestamp", "min"),
            last_event=("Timestamp", "max"),
            total_events=("Event_ID", "nunique"),
            department_count=("Department", "nunique"),
            activity_count=("Activity_Name", "nunique"),
            retriage_count=(
                "Activity_Name",
                lambda x: (x == "Re-Triage").sum()
            ),
            lab_test_count=(
                "Activity_Name",
                lambda x: (x == "Lab Test").sum()
            ),
            xray_count=(
                "Activity_Name",
                lambda x: (x == "X-Ray").sum()
            ),
            consultation_count=(
                "Activity_Name",
                lambda x: (
                    x == "Doctor Consultation"
                ).sum()
            ),
        )
        .reset_index()
    )

    # Calculate complete patient journey duration.

    patient_summary["journey_duration_min"] = (
        patient_summary["last_event"]
        - patient_summary["first_event"]
    ).dt.total_seconds() / 60

    # Identify important timestamps in each journey.

    journey_times = events.pivot_table(
        index="Case_ID",
        columns="Activity_Name",
        values="Timestamp",
        aggfunc="min"
    ).reset_index()

    important_activities = [
        "Registration",
        "Triage",
        "Doctor Consultation",
        "Treatment",
        "Discharge",
    ]

    for activity in important_activities:
        if activity not in journey_times.columns:
            journey_times[activity] = pd.NaT

    journey_times = journey_times.rename(
        columns={
            "Registration": "registration_time",
            "Triage": "triage_time",
            "Doctor Consultation": "doctor_time",
            "Treatment": "treatment_time",
            "Discharge": "discharge_time",
        }
    )

    patient_summary = patient_summary.merge(
        journey_times[
            [
                "Case_ID",
                "registration_time",
                "triage_time",
                "doctor_time",
                "treatment_time",
                "discharge_time",
            ]
        ],
        on="Case_ID",
        how="left"
    )

    # Calculate time from triage to first consultation.

    patient_summary["triage_to_doctor_min"] = (
        patient_summary["doctor_time"]
        - patient_summary["triage_time"]
    ).dt.total_seconds() / 60

    # Create patient-level indicators.

    patient_summary["had_retriage"] = (
        patient_summary["retriage_count"] > 0
    )

    patient_summary["had_lab_test"] = (
        patient_summary["lab_test_count"] > 0
    )

    patient_summary["had_xray"] = (
        patient_summary["xray_count"] > 0
    )

    return patient_summary


# --------------------------------------------------
# 4. CREATE ACTIVITY KPI SUMMARY
# --------------------------------------------------

def create_activity_summary(events):

    total_patients = events["Case_ID"].nunique()

    activity_summary = (
        events.groupby("Activity_Name")
        .agg(
            total_events=("Event_ID", "nunique"),
            unique_patients=("Case_ID", "nunique"),
            departments_involved=("Department", "nunique"),
        )
        .reset_index()
    )

    activity_summary["patient_coverage_pct"] = (
        activity_summary["unique_patients"]
        / total_patients
        * 100
    )

    activity_summary["avg_events_per_patient"] = (
        activity_summary["total_events"]
        / activity_summary["unique_patients"]
    )

    activity_summary = activity_summary.sort_values(
        by="total_events",
        ascending=False
    )

    return activity_summary


# --------------------------------------------------
# 5. CREATE DAILY ACTIVITY TREND
# --------------------------------------------------

def create_daily_trend(events):

    events = events.copy()

    events["event_date"] = (
        events["Timestamp"].dt.date
    )

    daily_summary = (
        events.groupby(
            ["event_date", "Activity_Name"]
        )
        .agg(
            total_events=("Event_ID", "nunique"),
            unique_patients=("Case_ID", "nunique"),
        )
        .reset_index()
    )

    daily_summary = daily_summary.sort_values(
        by=["event_date", "Activity_Name"]
    )

    return daily_summary


# --------------------------------------------------
# 6. EXPORT POWER BI DATASETS
# --------------------------------------------------

def export_datasets(
    patient_summary,
    activity_summary,
    daily_summary
):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    patient_summary.to_csv(
        PATIENT_OUTPUT,
        index=False
    )

    activity_summary.to_csv(
        ACTIVITY_OUTPUT,
        index=False
    )

    daily_summary.to_csv(
        DAILY_OUTPUT,
        index=False
    )

    print("\nPOWER BI DATA EXPORT COMPLETED")

    print("-" * 45)

    print(
        f"Patient records: {len(patient_summary)}"
    )

    print(
        f"Activity records: {len(activity_summary)}"
    )

    print(
        f"Daily trend records: {len(daily_summary)}"
    )

    print("\nGenerated files:")

    print(PATIENT_OUTPUT)

    print(ACTIVITY_OUTPUT)

    print(DAILY_OUTPUT)


# --------------------------------------------------
# 7. MAIN EXECUTION
# --------------------------------------------------

def main():

    try:

        print("CARE FLOW POWER BI DATA EXPORT")

        print("=" * 45)

        events = load_event_data()

        print(
            f"Loaded {len(events)} hospital events."
        )

        patient_summary = create_patient_journey(
            events
        )

        activity_summary = create_activity_summary(
            events
        )

        daily_summary = create_daily_trend(
            events
        )

        export_datasets(
            patient_summary,
            activity_summary,
            daily_summary
        )

        print("\nAll Power BI datasets are ready.")

    except Exception as error:

        print(f"\nERROR: {error}")

        sys.exit(1)


if __name__ == "__main__":
    main()
