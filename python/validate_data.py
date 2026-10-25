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
    """Return a list of data-quality errors. Empty means validation passed."""
    path = Path(csv_path)

    if not path.exists():
        return [f"File not found: {path}"]

    try:
        # Preserve blank strings so we can detect whitespace-only values.
        df = pd.read_csv(path, keep_default_na=False)
    except (OSError, pd.errors.ParserError, UnicodeDecodeError) as exc:
        return [f"Could not read CSV: {exc}"]

    errors = []

    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_columns:
        return [f"Missing columns: {sorted(missing_columns)}"]

    if df.empty:
        return ["Dataset is empty."]

    # Check missing and blank values in required fields.
    for column in [
        "Event_ID",
        "Case_ID",
        "Activity_Name",
        "Timestamp",
        "Department",
        "Paperwork_Status",
    ]:
        values = df[column].astype("string")
        blank_values = values.str.strip().eq("").fillna(False)

        if blank_values.any():
            errors.append(
                f"{column} contains missing or blank values."
            )

    # Event IDs must be unique.
    if df["Event_ID"].duplicated().any():
        errors.append("Event_ID values must be unique.")

    # Validate timestamps.
    timestamps = pd.to_datetime(df["Timestamp"], errors="coerce")

    if timestamps.isna().any():
        errors.append("Timestamp contains invalid or missing values.")
    else:
        # Check chronological order within each patient case.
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

    # Activity names must belong to the allowed activity list.
    invalid_activities = ~df["Activity_Name"].isin(ALLOWED_ACTIVITIES)

    if invalid_activities.any():
        errors.append("Activity_Name contains unknown activity values.")

    # Doctor IDs are required for specific activities.
    doctor_required = df["Activity_Name"].isin(
        DOCTOR_REQUIRED_ACTIVITIES
    )

    doctor_ids = df.loc[doctor_required, "Doctor_ID"].astype("string")
    missing_doctor_ids = doctor_ids.str.strip().eq("").fillna(False)

    if missing_doctor_ids.any():
        errors.append(
            "Doctor-required activities have missing Doctor_ID values."
        )

    # Paperwork status must be valid.
    invalid_paperwork = ~df["Paperwork_Status"].isin(
        ["Pending", "Complete"]
    )

    if invalid_paperwork.any():
        errors.append("Paperwork_Status must be Pending or Complete.")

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