import pandas as pd

from python.validate_data import validate_data


def test_unknown_activity_is_rejected(tmp_path):
    data = pd.DataFrame(
        [
            {
                "Event_ID": "EVT_1",
                "Case_ID": "CASE_1",
                "Activity_Name": "Unknown Activity",
                "Timestamp": "2026-01-01 10:00:00",
                "Department": "Reception",
                "Doctor_ID": "",
                "Paperwork_Status": "Pending",
            }
        ]
    )
    csv_path = tmp_path / "events.csv"
    data.to_csv(csv_path, index=False)

    errors = validate_data(csv_path)

    assert "Activity_Name contains unknown activity values." in errors


def test_all_allowed_activities_are_accepted(tmp_path):
    activities = [
        "Registration",
        "Triage",
        "Doctor Consultation",
        "Lab Test",
        "X-Ray",
        "Re-Triage",
        "Treatment",
        "Discharge",
    ]

    data = pd.DataFrame(
        [
            {
                "Event_ID": f"EVT_{i}",
                "Case_ID": "CASE_1",
                "Activity_Name": activity,
                "Timestamp": f"2026-01-01 10:{i:02d}:00",
                "Department": "Emergency",
                "Doctor_ID": "DOC_1",
                "Paperwork_Status": "Pending",
            }
            for i, activity in enumerate(activities)
        ]
    )

    csv_path = tmp_path / "valid_activities.csv"
    data.to_csv(csv_path, index=False)

    errors = validate_data(csv_path)

    assert not any(
        "Activity_Name contains unknown activity values." in error for error in errors
    )


def test_duplicate_event_ids_are_rejected(tmp_path):
    data = pd.DataFrame(
        [
            {
                "Event_ID": "EVT_1",
                "Case_ID": "CASE_1",
                "Activity_Name": "Registration",
                "Timestamp": "2026-01-01 10:00:00",
                "Department": "Reception",
                "Doctor_ID": "",
                "Paperwork_Status": "Pending",
            },
            {
                "Event_ID": "EVT_1",
                "Case_ID": "CASE_1",
                "Activity_Name": "Triage",
                "Timestamp": "2026-01-01 10:01:00",
                "Department": "Emergency",
                "Doctor_ID": "",
                "Paperwork_Status": "Pending",
            },
        ]
    )

    csv_path = tmp_path / "duplicate_events.csv"
    data.to_csv(csv_path, index=False)

    errors = validate_data(csv_path)

    assert "Event_ID values must be unique." in errors
