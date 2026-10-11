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