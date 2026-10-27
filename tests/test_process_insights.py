import csv

import pytest

from python.process_insights import analyze_process_insights


@pytest.fixture
def sample_event_file(tmp_path):
    path = tmp_path / "patient_events.csv"
    rows = [
        ["E1", "C1", "Registration", "2026-01-01 09:00:00"],
        ["E2", "C1", "Triage", "2026-01-01 09:10:00"],
        ["E3", "C1", "Re-Triage", "2026-01-01 09:20:00"],
        ["E4", "C2", "Registration", "2026-01-01 10:00:00"],
        ["E5", "C2", "Doctor Consultation", "2026-01-01 10:30:00"],
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Event_ID", "Case_ID", "Activity_Name", "Timestamp"])
        writer.writerows(rows)

    return path


def test_insights_calculate_case_and_event_counts(sample_event_file, tmp_path):
    output = tmp_path / "process_insights.csv"
    metrics = analyze_process_insights(sample_event_file, output)

    assert metrics["total_events"] == 5
    assert metrics["unique_patient_cases"] == 2
    assert metrics["distinct_activities"] == 4
    assert metrics["average_events_per_case"] == 2.5
    assert output.exists()


def test_retriage_metrics_count_events_and_distinct_cases(
    sample_event_file, tmp_path
):
    metrics = analyze_process_insights(
        sample_event_file, tmp_path / "process_insights.csv"
    )

    assert metrics["retriage_events"] == 1
    assert metrics["patients_with_retriage"] == 1
    assert metrics["patients_with_retriage_pct"] == 50.0


def test_transition_and_variant_metrics(sample_event_file, tmp_path):
    metrics = analyze_process_insights(
        sample_event_file, tmp_path / "process_insights.csv"
    )

    assert metrics["most_common_transition"] == "Registration > Triage"
    assert metrics["most_common_transition_count"] == 1
    assert metrics["distinct_process_variants"] == 2
    assert metrics["most_common_variant_patient_count"] == 1


def test_empty_dataset_is_rejected(tmp_path):
    input_file = tmp_path / "empty.csv"
    input_file.write_text("", encoding="utf-8")

    with pytest.raises(FileNotFoundError):
        analyze_process_insights(input_file, tmp_path / "result.csv")
