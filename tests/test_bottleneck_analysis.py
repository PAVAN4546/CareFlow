import pandas as pd
import pytest

from python import bottleneck_analysis as bottleneck


def create_event_data():
    """Create a small deterministic event log for testing."""
    return pd.DataFrame(
        [
            {
                "Event_ID": "E1",
                "Case_ID": "P1",
                "Activity_Name": "Registration",
                "Timestamp": "2026-01-01 09:00:00",
            },
            {
                "Event_ID": "E2",
                "Case_ID": "P1",
                "Activity_Name": "Triage",
                "Timestamp": "2026-01-01 09:10:00",
            },
            {
                "Event_ID": "E3",
                "Case_ID": "P1",
                "Activity_Name": "Re-Triage",
                "Timestamp": "2026-01-01 09:40:00",
            },
            {
                "Event_ID": "E4",
                "Case_ID": "P2",
                "Activity_Name": "Registration",
                "Timestamp": "2026-01-01 10:00:00",
            },
            {
                "Event_ID": "E5",
                "Case_ID": "P2",
                "Activity_Name": "Triage",
                "Timestamp": "2026-01-01 10:20:00",
            },
        ]
    )


@pytest.fixture
def setup_test_files(tmp_path, monkeypatch):
    """Use temporary input and output files."""
    input_file = tmp_path / "patient_events.csv"
    output_dir = tmp_path / "bottleneck_analysis"

    create_event_data().to_csv(input_file, index=False)

    monkeypatch.setattr(bottleneck, "INPUT_FILE", input_file)
    monkeypatch.setattr(bottleneck, "OUTPUT_DIR", output_dir)

    return output_dir


def test_bottleneck_transition_metrics(setup_test_files):
    summary = bottleneck.analyze_bottlenecks()

    registration_triage = summary[
        (summary["from_activity"] == "Registration")
        & (summary["to_activity"] == "Triage")
    ].iloc[0]

    assert registration_triage["transition_count"] == 2
    assert registration_triage["case_count"] == 2
    assert registration_triage["mean_minutes"] == 15.0
    assert registration_triage["median_minutes"] == 15.0
    assert registration_triage["p90_minutes"] == 19.0
    assert registration_triage["max_minutes"] == 20.0


def test_retriage_transition_identification(setup_test_files):
    bottleneck.analyze_bottlenecks()

    retriage_file = (
        setup_test_files / "retriage_transition_analysis.csv"
    )
    retriage = pd.read_csv(retriage_file)

    assert len(retriage) == 1
    assert retriage.iloc[0]["from_activity"] == "Triage"
    assert retriage.iloc[0]["to_activity"] == "Re-Triage"


def test_bottleneck_output_files_created(setup_test_files):
    bottleneck.analyze_bottlenecks()

    assert (
        setup_test_files / "bottleneck_transition_summary.csv"
    ).exists()

    assert (
        setup_test_files / "retriage_transition_analysis.csv"
    ).exists()

    assert (
        setup_test_files / "top_5_bottlenecks.csv"
    ).exists()


def test_missing_required_column(setup_test_files, monkeypatch):
    invalid_data = create_event_data().drop(columns=["Timestamp"])
    invalid_file = bottleneck.INPUT_FILE
    invalid_data.to_csv(invalid_file, index=False)

    with pytest.raises(ValueError, match="Missing required columns"):
        bottleneck.analyze_bottlenecks()


def test_invalid_timestamp(setup_test_files):
    invalid_data = create_event_data()
    invalid_data.loc[0, "Timestamp"] = "not-a-valid-date"
    invalid_data.to_csv(bottleneck.INPUT_FILE, index=False)

    with pytest.raises(ValueError, match="Invalid timestamps"):
        bottleneck.analyze_bottlenecks()


def test_single_event_patient(setup_test_files):
    single_event = pd.DataFrame(
        [
            {
                "Event_ID": "E1",
                "Case_ID": "P1",
                "Activity_Name": "Registration",
                "Timestamp": "2026-01-01 09:00:00",
            }
        ]
    )

    single_event.to_csv(bottleneck.INPUT_FILE, index=False)

    summary = bottleneck.analyze_bottlenecks()

    assert summary.empty
    assert (
        setup_test_files / "bottleneck_transition_summary.csv"
    ).exists()