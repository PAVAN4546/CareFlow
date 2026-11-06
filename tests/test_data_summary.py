import pandas as pd

from python.data_summary import main


def test_data_summary_runs_with_dataset(tmp_path, monkeypatch, capsys):
    data_dir = tmp_path / "data" / "raw"
    data_dir.mkdir(parents=True)

    csv_path = data_dir / "patient_events.csv"

    df = pd.DataFrame(
        {
            "Event_ID": ["EVT_001", "EVT_002", "EVT_003"],
            "Case_ID": ["CASE_001", "CASE_001", "CASE_002"],
            "Activity_Name": [
                "Registration",
                "Doctor Consultation",
                "Triage",
            ],
            "Timestamp": [
                "2026-01-01 09:00:00",
                "2026-01-01 09:15:00",
                "2026-01-01 09:30:00",
            ],
            "Department": ["Reception", "Emergency", "Emergency"],
            "Doctor_ID": [None, None, None],
            "Paperwork_Status": ["Complete", "Complete", "Complete"],
        }
    )

    df.to_csv(csv_path, index=False)
    monkeypatch.setattr("python.data_summary.CSV_PATH", csv_path)

    main()

    output = capsys.readouterr().out

    assert "CAREFLOW DATA QUALITY SUMMARY" in output
    assert "Total events: 3" in output
    assert "Unique patient cases: 2" in output
    assert "Duplicate event IDs: 0" in output
    assert "Missing Doctor_ID during Doctor Consultation: 1" in output
    assert (
        "Missing Doctor_ID during other activities "
        "(review according to activity rules): 2"
    ) in output


def test_data_summary_detects_blank_doctor_id(tmp_path, monkeypatch, capsys):
    data_dir = tmp_path / "data" / "raw"
    data_dir.mkdir(parents=True)

    csv_path = data_dir / "patient_events.csv"

    df = pd.DataFrame(
        {
            "Event_ID": ["EVT_001"],
            "Case_ID": ["CASE_001"],
            "Activity_Name": ["Doctor Consultation"],
            "Timestamp": ["2026-01-01 09:00:00"],
            "Department": ["Emergency"],
            "Doctor_ID": ["   "],
            "Paperwork_Status": ["Complete"],
        }
    )

    df.to_csv(csv_path, index=False)
    monkeypatch.setattr("python.data_summary.CSV_PATH", csv_path)

    main()

    output = capsys.readouterr().out

    assert "Missing Doctor_ID during Doctor Consultation: 1" in output
