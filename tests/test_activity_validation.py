import pandas as pd

from python.validate_data import validate_data


def test_unknown_activity_is_rejected(tmp_path):
    data = pd.DataFrame([{
        "Event_ID": "EVT_1",
        "Case_ID": "CASE_1",
        "Activity_Name": "Unknown Activity",
        "Timestamp": "2026-01-01 10:00:00",
        "Department": "Reception",
        "Doctor_ID": "",
        "Paperwork_Status": "Pending",
    }])
    csv_path = tmp_path / "events.csv"
    data.to_csv(csv_path, index=False)

    errors = validate_data(csv_path)

    assert "Activity_Name contains unknown activity values." in errors
