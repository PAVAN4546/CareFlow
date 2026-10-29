
import csv
from collections import Counter, defaultdict
from datetime import datetime
from itertools import pairwise
from pathlib import Path


def parse_timestamp(value):
    """Parse an event timestamp, including ISO-format UTC timestamps."""
    return datetime.fromisoformat(value.strip())


def main(
    input_file=Path("data/raw/patient_events.csv"),
    output_dir=Path("outputs"),
):
    """Analyze patient event logs and generate process-mining outputs."""
    input_file = Path(input_file)
    output_dir = Path(output_dir)

    if not input_file.exists() or input_file.stat().st_size == 0:
        raise FileNotFoundError(f"Dataset missing or empty: {input_file}")

    required = {"Event_ID", "Case_ID", "Activity_Name", "Timestamp"}

    with input_file.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(
                f"Dataset must contain these columns: {sorted(required)}"
            )

        events = list(reader)

    if not events:
        raise ValueError("Dataset contains no events.")

    cases = defaultdict(list)

    for event in events:
        case_id = (event.get("Case_ID") or "").strip()
        activity = (event.get("Activity_Name") or "").strip()
        timestamp = (event.get("Timestamp") or "").strip()

        if not case_id or not activity or not timestamp:
            raise ValueError(
                "Every event must have Case_ID, Activity_Name, and Timestamp."
            )

        cases[case_id].append(
            {
                **event,
                "Case_ID": case_id,
                "Activity_Name": activity,
                "_datetime": parse_timestamp(timestamp),
            }
        )

    activity_events = defaultdict(list)
    transitions = Counter()
    retriage_rows = []
    patient_rows = []

    for case_id, case_events in cases.items():
        case_events.sort(key=lambda event: event["_datetime"])
        activities = [event["Activity_Name"] for event in case_events]

        elapsed_minutes = (
            case_events[-1]["_datetime"] - case_events[0]["_datetime"]
        ).total_seconds() / 60

        patient_rows.append(
            {
                "Case_ID": case_id,
                "event_count": len(case_events),
                "activities": " > ".join(activities),
                "elapsed_minutes": round(elapsed_minutes, 2),
            }
        )

        for event in case_events:
            activity_events[event["Activity_Name"]].append(case_id)

        for previous, current in pairwise(case_events):
            transitions[
                (previous["Activity_Name"], current["Activity_Name"])
            ] += 1

            if current["Activity_Name"].casefold() == "re-triage":
                minutes_since_previous = (
                    current["_datetime"] - previous["_datetime"]
                ).total_seconds() / 60

                retriage_rows.append(
                    {
                        "Case_ID": case_id,
                        "Event_ID": current.get("Event_ID", ""),
                        "previous_activity": previous["Activity_Name"],
                        "minutes_since_previous_event": round(
                            minutes_since_previous, 2
                        ),
                    }
                )

    activity_rows = [
        {
            "Activity_Name": activity,
            "event_count": len(case_ids),
            "unique_cases": len(set(case_ids)),
        }
        for activity, case_ids in sorted(activity_events.items())
    ]

    transition_rows = [
        {
            "from_activity": source,
            "to_activity": destination,
            "transition_count": count,
        }
        for (source, destination), count in sorted(transitions.items())
    ]

    output_files = {
        "activity_counts.csv": (
            ["Activity_Name", "event_count", "unique_cases"],
            activity_rows,
        ),
        "patient_journeys.csv": (
            ["Case_ID", "event_count", "activities", "elapsed_minutes"],
            patient_rows,
        ),
        "activity_transitions.csv": (
            ["from_activity", "to_activity", "transition_count"],
            transition_rows,
        ),
        "retriage_analysis.csv": (
            [
                "Case_ID",
                "Event_ID",
                "previous_activity",
                "minutes_since_previous_event",
            ],
            retriage_rows,
        ),
    }

    output_dir.mkdir(parents=True, exist_ok=True)

    for filename, (columns, rows) in output_files.items():
        output_file = output_dir / filename

        with output_file.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writeheader()
            writer.writerows(rows)

        print(f"Saved {filename}: {len(rows)} rows")

    patients_with_retriage = {row["Case_ID"] for row in retriage_rows}

    print(f"Events analyzed: {len(events)}")
    print(f"Patients analyzed: {len(cases)}")
    print(f"Patients with re-triage: {len(patients_with_retriage)}")
    print(f"Outputs saved to: {output_dir.resolve()}")

    return {
        "total_events": len(events),
        "unique_patient_cases": len(cases),
        "distinct_activities": len(activity_events),
        "retriage_events": len(retriage_rows),
        "patients_with_retriage": len(patients_with_retriage),
        "output_directory": str(output_dir),
    }


if __name__ == "__main__":
    main()