import pandas as pd

from python.data_summary import main


def test_data_summary_runs_with_dataset(tmp_path, monkeypatch, capsys):
    data_dir = tmp_path / "data" / "raw"
    data_dir.mkdir(parents=True)

    csv_path = data_dir / "patient_events.csv"

    df = pd.DataFrame({
        "Event_ID": ["EVT_001", "EVT_002"],
        "Case_ID": ["CASE_001", "CASE_001"],
        "Activity_Name": ["Registration", "Triage"],
        "Timestamp": ["2026-01-01 09:00:00", "2026-01-01 09:15:00"],
        "Department": ["Reception", "Emergency"],
        "Doctor_ID": [None, None],
        "Paperwork_Status": ["Complete", "Complete"],
    })
    df.to_csv(csv_path, index=False)

    monkeypatch.setattr("python.data_summary.CSV_PATH", csv_path)

    main()

    output = capsys.readouterr().out

    assert "CAREFLOW DATA QUALITY SUMMARY" in output
    assert "Total events: 2" in output
    assert "Unique patient cases: 1" in output
    assert "Duplicate event IDs: 0" in output