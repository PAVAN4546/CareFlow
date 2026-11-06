import pandas as pd

from python.generate_data import generate_patient_data
from python.validate_data import validate_data


def save_csv(df, tmp_path, filename="test.csv"):
    path = tmp_path / filename
    df.to_csv(path, index=False)
    return path


def test_valid_generated_data_passes(tmp_path):
    df = generate_patient_data(patients=10, seed=42)
    path = save_csv(df, tmp_path)
    assert validate_data(path) == []


def test_missing_file_is_detected(tmp_path):
    errors = validate_data(tmp_path / "missing.csv")
    assert any("File not found" in error for error in errors)


def test_duplicate_event_ids_are_detected(tmp_path):
    df = generate_patient_data(patients=5, seed=42)
    df.loc[1, "Event_ID"] = df.loc[0, "Event_ID"]
    errors = validate_data(save_csv(df, tmp_path))
    assert any("unique" in error for error in errors)


def test_missing_column_is_detected(tmp_path):
    df = generate_patient_data(patients=5, seed=42)
    df = df.drop(columns=["Department"])
    errors = validate_data(save_csv(df, tmp_path))
    assert any("Missing columns" in error for error in errors)


def test_missing_doctor_for_consultation_is_detected(tmp_path):
    df = generate_patient_data(patients=5, seed=42)
    index = df.index[df["Activity_Name"] == "Doctor Consultation"][0]
    df.loc[index, "Doctor_ID"] = None
    errors = validate_data(save_csv(df, tmp_path))
    assert any("Doctor-required activities" in error for error in errors)


def test_invalid_paperwork_status_is_detected(tmp_path):
    df = generate_patient_data(patients=5, seed=42)
    df.loc[0, "Paperwork_Status"] = "Unknown"
    errors = validate_data(save_csv(df, tmp_path))
    assert any("Paperwork_Status" in error for error in errors)


def test_out_of_order_timestamps_are_detected(tmp_path):

    df = pd.DataFrame(
        {
            "Event_ID": ["EVT_001", "EVT_002"],
            "Case_ID": ["CASE_001", "CASE_001"],
            "Activity_Name": ["Registration", "Triage"],
            "Timestamp": [
                "2026-01-02 10:00:00",
                "2026-01-02 09:00:00",
            ],
            "Department": ["Reception", "Emergency"],
            "Doctor_ID": [None, None],
            "Paperwork_Status": ["Complete", "Complete"],
        }
    )

    csv_path = tmp_path / "out_of_order.csv"
    df.to_csv(csv_path, index=False)

    errors = validate_data(csv_path)

    assert any("chronological" in error for error in errors)


def test_blank_case_id_is_detected(tmp_path):
    df = generate_patient_data(patients=5, seed=42)
    df.loc[0, "Case_ID"] = "   "

    errors = validate_data(save_csv(df, tmp_path))

    assert any("Case_ID" in error for error in errors)
def test_invalid_timestamp_is_detected(tmp_path):
    df = generate_patient_data(patients=5, seed=42)
    df.loc[0, "Timestamp"] = "invalid-date"

    errors = validate_data(save_csv(df, tmp_path))

    assert any("invalid" in error.lower() for error in errors)


def test_blank_doctor_id_for_required_activity_is_detected(tmp_path):
    df = generate_patient_data(patients=5, seed=42)

    index = df.index[
        df["Activity_Name"] == "Doctor Consultation"
    ][0]

    df.loc[index, "Doctor_ID"] = "   "

    errors = validate_data(save_csv(df, tmp_path))

    assert any(
        "Doctor-required activities" in error
        for error in errors
    )
