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

ALLOWED_ACTIVITIES = {
    "Registration",
    "Triage",
    "Doctor Consultation",
    "Lab Test",
    "X-Ray",
    "Re-Triage",
    "Treatment",
    "Discharge",
}

DOCTOR_REQUIRED_ACTIVITIES = {
    "Doctor Consultation",
    "Re-Triage",
    "Treatment",
}


def validate_data(csv_path: str | Path) -> list[str]:
    """Return data-quality errors. Empty means validation passed."""

    path = Path(csv_path)

    if not path.exists():
        return [f"File not found: {path}"]

    try:
        df = pd.read_csv(path)
    except (OSError, pd.errors.ParserError) as exc:
        return [f"Could not read CSV: {exc}"]

    errors = []

    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        return [f"Missing columns: {sorted(missing_columns)}"]

    if df.empty:
        return ["Dataset is empty."]

    # Required field validation
    required_non_null = [
        "Event_ID",
        "Case_ID",
        "Activity_Name",
        "Timestamp",
        "Department",
        "Paperwork_Status",
    ]

    for column in required_non_null:
        values = df[column].astype("string").str.strip()

        if (values.isna() | values.eq("").fillna(False)).any():
            errors.append(
                f"{column} contains missing or blank values."
            )

    # Event ID uniqueness
    if df["Event_ID"].duplicated().any():
        errors.append("Event_ID values must be unique.")

    # Timestamp validation
    timestamps = pd.to_datetime(
        df["Timestamp"],
        errors="coerce",
    )

    if timestamps.isna().any():
        errors.append(
            "Timestamp contains invalid or missing values."
        )
    else:
        timestamp_data = df.assign(_timestamp=timestamps)

        out_of_order = timestamp_data.groupby(
            "Case_ID", sort=False
        )["_timestamp"].apply(
            lambda values: not values.is_monotonic_increasing
        )

        if out_of_order.any():
            errors.append(
                "Timestamps must be chronological within each patient case."
            )

    # Activity validation
    invalid_activities = ~df["Activity_Name"].isin(
        ALLOWED_ACTIVITIES
    )

    if invalid_activities.any():
        errors.append(
            "Activity_Name contains unknown activity values."
        )

    # Doctor ID validation
    doctor_required = df["Activity_Name"].isin(
        DOCTOR_REQUIRED_ACTIVITIES
    )

    required_doctor_ids = (
        df.loc[doctor_required, "Doctor_ID"]
        .astype("string")
        .str.strip()
    )

    missing_doctor_ids = (
        required_doctor_ids.isna()
        | required_doctor_ids.eq("").fillna(False)
    )

    if missing_doctor_ids.any():
        errors.append(
            "Doctor-required activities have missing Doctor_ID values."
        )

    # Paperwork validation
    invalid_paperwork = ~df["Paperwork_Status"].isin(
        ["Pending", "Complete"]
    )

    if invalid_paperwork.any():
        errors.append(
            "Paperwork_Status must be Pending or Complete."
        )

    return errors


if __name__ == "__main__":
    csv_file = Path("data/raw/patient_events.csv")
    validation_errors = validate_data(csv_file)

    if validation_errors:
        print("DATA VALIDATION FAILED")

        for error in validation_errors:
            print(f"- {error}")

        raise SystemExit(1)

    print("DATA VALIDATION PASSED")