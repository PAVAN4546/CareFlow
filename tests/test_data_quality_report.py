import pandas as pd
import pytest

from python.data_quality_report import generate_data_quality_report


@pytest.fixture
def sample_dataset(tmp_path):
    csv_path = tmp_path / "patient_events.csv"
    df = pd.DataFrame([
        ["E1", "C1", "Registration", "2026-01-01 09:00:00",
         "Front Desk", "D1", "Complete"],
        ["E2", "C1", "Re-Triage", "2026-01-01 09:10:00",
         "Emergency", "D2", "Pending"],
        ["E3", "C2", "Registration", "2026-01-01 10:00:00",
         "Front Desk", None, "Complete"],
    ], columns=[
        "Event_ID", "Case_ID", "Activity_Name", "Timestamp",
        "Department", "Doctor_ID", "Paperwork_Status",
    ])
    df.to_csv(csv_path, index=False)
    return csv_path


def test_report_counts_events_cases_and_activities(sample_dataset, tmp_path):
    report = generate_data_quality_report(
        sample_dataset, tmp_path / "summary.csv"
    )
    metrics = dict(zip(report["metric_name"], report["metric_value"]))

    assert metrics["total_events"] == 3
    assert metrics["unique_patient_cases"] == 2
    assert metrics["distinct_activities"] == 2
    assert metrics["average_events_per_case"] == 1.5


def test_report_counts_retriage_events_and_cases(sample_dataset, tmp_path):
    report = generate_data_quality_report(
        sample_dataset, tmp_path / "summary.csv"
    )
    metrics = dict(zip(report["metric_name"], report["metric_value"]))

    assert metrics["retriage_event_rows"] == 1
    assert metrics["cases_with_retriage"] == 1
    assert metrics["cases_with_retriage_pct"] == 50.0


def test_report_counts_missing_values_and_writes_csv(sample_dataset, tmp_path):
    output_path = tmp_path / "summary.csv"
    report = generate_data_quality_report(sample_dataset, output_path)
    metrics = dict(zip(report["metric_name"], report["metric_value"]))

    assert metrics["missing_values__Doctor_ID"] == 1
    assert output_path.exists()
    saved_report = pd.read_csv(output_path)
    assert list(saved_report.columns) == [
        "metric_name", "metric_value", "description"
    ]


def test_missing_dataset_is_rejected(tmp_path):
    with pytest.raises(FileNotFoundError):
        generate_data_quality_report(
            tmp_path / "missing.csv", tmp_path / "summary.csv"
        )


def test_empty_dataset_is_rejected(tmp_path):
    csv_path = tmp_path / "empty.csv"
    pd.DataFrame(columns=[
        "Event_ID", "Case_ID", "Activity_Name", "Timestamp",
        "Department", "Doctor_ID", "Paperwork_Status",
    ]).to_csv(csv_path, index=False)

    with pytest.raises(ValueError, match="no event records"):
        generate_data_quality_report(
            csv_path, tmp_path / "summary.csv"
        )
