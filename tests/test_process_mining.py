import importlib.util
from pathlib import Path

import pandas as pd
import pytest


@pytest.fixture
def process_mining_setup(tmp_path):
    data_dir = tmp_path / "data" / "raw"
    output_dir = tmp_path / "outputs"
    data_dir.mkdir(parents=True)

    events = pd.DataFrame(
        [
            {
                "Event_ID": "E1",
                "Case_ID": "C1",
                "Activity_Name": "Registration",
                "Timestamp": "2026-01-01 09:00:00",
                "Department": "Reception",
                "Doctor_ID": "",
                "Paperwork_Status": "Complete",
            },
            {
                "Event_ID": "E2",
                "Case_ID": "C1",
                "Activity_Name": "Triage",
                "Timestamp": "2026-01-01 09:10:00",
                "Department": "Emergency",
                "Doctor_ID": "",
                "Paperwork_Status": "Complete",
            },
            {
                "Event_ID": "E3",
                "Case_ID": "C1",
                "Activity_Name": "Re-Triage",
                "Timestamp": "2026-01-01 09:20:00",
                "Department": "Emergency",
                "Doctor_ID": "",
                "Paperwork_Status": "Pending",
            },
            {
                "Event_ID": "E4",
                "Case_ID": "C2",
                "Activity_Name": "Registration",
                "Timestamp": "2026-01-01 10:00:00",
                "Department": "Reception",
                "Doctor_ID": "",
                "Paperwork_Status": "Complete",
            },
            {
                "Event_ID": "E5",
                "Case_ID": "C2",
                "Activity_Name": "Doctor Consultation",
                "Timestamp": "2026-01-01 10:30:00",
                "Department": "Emergency",
                "Doctor_ID": "D1",
                "Paperwork_Status": "Complete",
            },
        ]
    )

    input_file = data_dir / "patient_events.csv"
    events.to_csv(input_file, index=False)

    script_path = Path(__file__).resolve().parents[1] / "python" / "process_mining.py"

    spec = importlib.util.spec_from_file_location("process_mining_module", script_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    # Use the temporary test data and output folder.
    module.main(input_file=input_file, output_dir=output_dir)

    return output_dir


def test_activity_counts_are_generated(process_mining_setup):
    counts = pd.read_csv(process_mining_setup / "activity_counts.csv")

    registration = counts[counts["Activity_Name"] == "Registration"].iloc[0]

    assert registration["event_count"] == 2
    assert registration["unique_cases"] == 2


def test_patient_journeys_are_ordered(process_mining_setup):
    journeys = pd.read_csv(process_mining_setup / "patient_journeys.csv")

    case = journeys[journeys["Case_ID"] == "C1"].iloc[0]

    assert case["event_count"] == 3
    assert case["activities"] == ("Registration > Triage > Re-Triage")
    assert case["elapsed_minutes"] == 20


def test_activity_transitions_are_generated(process_mining_setup):
    transitions = pd.read_csv(process_mining_setup / "activity_transitions.csv")

    transition = transitions[
        (transitions["from_activity"] == "Registration")
        & (transitions["to_activity"] == "Triage")
    ]

    assert len(transition) == 1
    assert transition.iloc[0]["transition_count"] == 1


def test_retriage_analysis_identifies_previous_activity(
    process_mining_setup,
):
    retriage = pd.read_csv(process_mining_setup / "retriage_analysis.csv")

    assert len(retriage) == 1
    assert retriage.iloc[0]["Event_ID"] == "E3"
    assert retriage.iloc[0]["previous_activity"] == "Triage"
    assert retriage.iloc[0]["minutes_since_previous_event"] == 10
