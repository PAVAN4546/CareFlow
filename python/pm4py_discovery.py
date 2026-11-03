import pandas as pd
import pm4py

from pathlib import Path


def discover_process(
    input_file=Path("data/raw/patient_events.csv"),
    output_dir=Path("outputs/pm4py"),
):
    """Discover process models and export PM4Py analysis results."""

    input_file = Path(input_file)
    output_dir = Path(output_dir)

    if not input_file.exists() or input_file.stat().st_size == 0:
        raise FileNotFoundError(f"Dataset missing or empty: {input_file}")

    df = pd.read_csv(input_file)

    required = {"Event_ID", "Case_ID", "Activity_Name", "Timestamp"}
    missing = required - set(df.columns)

    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    if df.empty:
        raise ValueError("Dataset contains no events.")

    if df[list(required)].isnull().any().any():
        raise ValueError("Required event-log fields contain missing values.")

    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"], errors="raise", utc=True
    )

    df["Case_ID"] = df["Case_ID"].astype(str).str.strip()
    df["Activity_Name"] = df["Activity_Name"].astype(str).str.strip()

    if (df["Case_ID"] == "").any() or (df["Activity_Name"] == "").any():
        raise ValueError("Case IDs and activities cannot be blank.")

    event_log = df.rename(
        columns={
            "Case_ID": "case:concept:name",
            "Activity_Name": "concept:name",
            "Timestamp": "time:timestamp",
        }
    )

    event_log = event_log.sort_values(
        ["case:concept:name", "time:timestamp", "Event_ID"]
    ).reset_index(drop=True)

    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Frequency Directly-Follows Graph
    dfg, start_activities, end_activities = pm4py.discover_dfg(
        event_log,
        case_id_key="case:concept:name",
        activity_key="concept:name",
        timestamp_key="time:timestamp",
    )

    dfg_rows = [
        {
            "from_activity": source,
            "to_activity": destination,
            "frequency": frequency,
        }
        for (source, destination), frequency in sorted(dfg.items())
    ]

    pd.DataFrame(
        dfg_rows,
        columns=["from_activity", "to_activity", "frequency"],
    ).to_csv(output_dir / "pm4py_dfg.csv", index=False)

    pd.DataFrame(
        [
            {"activity": activity, "case_count": count}
            for activity, count in start_activities.items()
        ],
        columns=["activity", "case_count"],
    ).to_csv(output_dir / "pm4py_start_activities.csv", index=False)

    pd.DataFrame(
        [
            {"activity": activity, "case_count": count}
            for activity, count in end_activities.items()
        ],
        columns=["activity", "case_count"],
    ).to_csv(output_dir / "pm4py_end_activities.csv", index=False)

    # 2. Performance Directly-Follows Graph
    performance_dfg, _, _ = pm4py.discover_performance_dfg(
        event_log,
        case_id_key="case:concept:name",
        activity_key="concept:name",
        timestamp_key="time:timestamp",
    )

    performance_rows = [
        {
            "from_activity": source,
            "to_activity": destination,
            "mean_seconds": round(float(values["mean"]), 2)
            if isinstance(values, dict)
            else round(float(values), 2),
        }
        for (source, destination), values in sorted(
            performance_dfg.items()
        )
    ]

    pd.DataFrame(
        performance_rows,
        columns=["from_activity", "to_activity", "mean_seconds"],
    ).to_csv(output_dir / "pm4py_performance_dfg.csv", index=False)

    # 3. Discover an Inductive Miner process tree
    process_tree = pm4py.discover_process_tree_inductive(event_log)

    # Save the discovered process tree representation
    with (output_dir / "pm4py_process_tree.txt").open(
        "w", encoding="utf-8"
    ) as file:
        file.write(str(process_tree))

   # 4. Save process visualization when Graphviz is available
    visualization_status = "not generated"
    visualization_file = output_dir / "pm4py_process_map.svg"

    try:
        pm4py.save_vis_dfg(
            dfg,
            start_activities,
            end_activities,
            str(visualization_file),
        )
        visualization_status = "generated"
    except Exception as exc:
        print(f"DFG visualization unavailable: {exc}")

    print("PM4Py PROCESS DISCOVERY COMPLETED")
    print(f"Events: {len(event_log)}")
    print(f"Patient cases: {event_log['case:concept:name'].nunique()}")
    print(f"DFG transitions: {len(dfg)}")
    print(f"Start activities: {len(start_activities)}")
    print(f"End activities: {len(end_activities)}")
    print(f"Visualization: {visualization_status}")
    print(f"Outputs: {output_dir.resolve()}")

    return {
        "total_events": len(event_log),
        "unique_cases": event_log["case:concept:name"].nunique(),
        "dfg_transitions": len(dfg),
        "start_activities": len(start_activities),
        "end_activities": len(end_activities),
        "output_directory": str(output_dir),
    }


def main():
    discover_process()


if __name__ == "__main__":
    main()
