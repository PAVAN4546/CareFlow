import pandas as pd
import pytest

from python.generate_data import COLUMNS, generate_patient_data


def test_required_columns_exist():
    df = generate_patient_data(patients=10, seed=42)
    assert list(df.columns) == COLUMNS


def test_expected_number_of_patients():
    df = generate_patient_data(patients=10, seed=42)
    assert df["Case_ID"].nunique() == 10


def test_event_ids_are_unique():
    df = generate_patient_data(patients=10, seed=42)
    assert df["Event_ID"].is_unique


def test_no_missing_required_fields():
    df = generate_patient_data(patients=10, seed=42)
    required = [
        "Event_ID",
        "Case_ID",
        "Activity_Name",
        "Timestamp",
        "Department",
        "Paperwork_Status",
    ]
    assert df[required].notna().all().all()


def test_timestamps_are_chronological_per_case():
    df = generate_patient_data(patients=10, seed=42)

    for _, case_events in df.groupby("Case_ID"):
        timestamps = pd.to_datetime(case_events["Timestamp"])
        assert timestamps.is_monotonic_increasing


def test_same_seed_produces_same_data():
    first = generate_patient_data(patients=10, seed=42)
    second = generate_patient_data(patients=10, seed=42)

    pd.testing.assert_frame_equal(first, second)


def test_invalid_patient_count_is_rejected():
    with pytest.raises(ValueError):
        generate_patient_data(patients=0)


def test_invalid_loopback_probability_is_rejected():
    with pytest.raises(ValueError):
        generate_patient_data(
            patients=10,
            loopback_probability=1.5,
        )
        def test_zero_loopback_probability_never_generates_retriage():
          df = generate_patient_data(
              patients=100,
              seed=42,
              loopback_probability=0,
          )

          assert "Re-Triage" not in df["Activity_Name"].values