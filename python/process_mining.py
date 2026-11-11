import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


def main(
    input_file=Path("data/raw/patient_events.csv"),
    output_dir=Path("outputs"),
):
    """Analyze patient event logs and generate process-mining outputs."""

    input_file = Path(input_file)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    if not input_file.exists() or input_file.stat().st_size == 0:
        raise FileNotFoundError(f"Dataset missing or empty: {input_file}")

    with input_file.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        required = {"Event_ID", "Case_ID", "Activity_Name", "Timestamp"}

        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(f"Dataset must contain these columns: {sorted(required)}")

        events = list(reader)

    if not events:
        raise ValueError("Dataset contains no events.")

    # Normalize values and parse timestamps.
    for event in events:
        event["Event_ID"] = (event.get("Event_ID") or "").strip()
        event["Case_ID"] = (event.get("Case_ID") or "").strip()
        event["Activity_Name"] = (event.get("Activity_Name") or "").strip()
        event["Timestamp"] = (event.get("Timestamp") or "").strip()

        if not event["Case_ID"] or not event["Activity_Name"]:
            raise ValueError("Every event must have a Case_ID and Activity_Name.")

        # Preserve support for UTC timestamps ending in Z.
        event["_datetime"] = datetime.fromisoformat(
            event["Timestamp"].replace("Z", "+00:00")  # noqa: FURB162
        )

    # Sort chronologically within each patient case.
    events.sort(
        key=lambda event: (
            event["Case_ID"],
            event["_datetime"],
            event["Event_ID"],
        )
    )

    journeys = defaultdict(list)
    activity_counts = Counter()
    activity_cases = defaultdict(set)
    transitions = Counter()
    retriage_rows = []

    for event in events:
        case_id = event["Case_ID"]
        activity = event["Activity_Name"]
        journeys[case_id].append(event)
        activity_counts[activity] += 1
        activity_cases[activity].add(case_id)

    # Analyze consecutive activities and re-triage events.
    for case_id, case_events in journeys.items():
        for index, event in enumerate(case_events):
            if index > 0:
                previous = case_events[index - 1]
                transitions[
                    (
                        previous["Activity_Name"],
                        event["Activity_Name"],
                    )
                ] += 1

                if event["Activity_Name"].casefold() == "re-triage":
                    minutes = (event["_datetime"] - previous["_datetime"]).total_seconds() / 60

                    retriage_rows.append(
                        {
                            "Event_ID": event["Event_ID"],
                            "Case_ID": case_id,
                            "Timestamp": event["Timestamp"],
                            "previous_activity": previous["Activity_Name"],
                            "minutes_since_previous_event": minutes,
                        }
                    )

    # 1. Activity counts.
    write_csv(
        output_dir / "activity_counts.csv",
        ["Activity_Name", "event_count", "unique_cases"],
        [
            {
                "Activity_Name": activity,
                "event_count": count,
                "unique_cases": len(activity_cases[activity]),
            }
            for activity, count in activity_counts.most_common()
        ],
    )

    # 2. Patient journeys and elapsed time.
    journey_rows = []
    variants = Counter()

    for case_id, case_events in journeys.items():
        activities = [event["Activity_Name"] for event in case_events]
        elapsed = (case_events[-1]["_datetime"] - case_events[0]["_datetime"]).total_seconds() / 60

        journey_rows.append(
            {
                "Case_ID": case_id,
                "event_count": len(case_events),
                "activities": " > ".join(activities),
                "elapsed_minutes": elapsed,
            }
        )

        variants[" -> ".join(activities)] += 1

    write_csv(
        output_dir / "patient_journeys.csv",
        ["Case_ID", "event_count", "activities", "elapsed_minutes"],
        journey_rows,
    )

    # 3. Activity transitions.
    write_csv(
        output_dir / "activity_transitions.csv",
        ["from_activity", "to_activity", "transition_count"],
        [
            {
                "from_activity": source,
                "to_activity": target,
                "transition_count": count,
            }
            for (source, target), count in transitions.most_common()
        ],
    )

    # 4. Re-triage analysis.
    write_csv(
        output_dir / "retriage_analysis.csv",
        [
            "Event_ID",
            "Case_ID",
            "Timestamp",
            "previous_activity",
            "minutes_since_previous_event",
        ],
        retriage_rows,
    )

    # Preserve the original output filenames for compatibility.
    write_csv(
        output_dir / "activity_frequency.csv",
        ["Activity_Name", "Event_Count"],
        [
            {"Activity_Name": activity, "Event_Count": count}
            for activity, count in activity_counts.most_common()
        ],
    )

    write_csv(
        output_dir / "process_variants.csv",
        ["Process_Variant", "Patient_Count"],
        [
            {"Process_Variant": variant, "Patient_Count": count}
            for variant, count in variants.most_common()
        ],
    )

    print(f"Patients analyzed: {len(journeys)}")
    print(f"Events analyzed: {len(events)}")
    print(f"Distinct process variants: {len(variants)}")
    print(f"Patients with re-triage: {len({row['Case_ID'] for row in retriage_rows})}")
    print(f"Outputs saved to: {output_dir.resolve()}")

    patients_with_retriage = {row["Case_ID"] for row in retriage_rows}

    return {
        # Member 4 compatibility
        "patients": len(journeys),
        "events": len(events),
        "variants": len(variants),
        # Member 3 compatibility
        "total_events": len(events),
        "unique_patient_cases": len(journeys),
        "distinct_activities": len(activity_counts),
        "retriage_events": len(retriage_rows),
        "patients_with_retriage": len(patients_with_retriage),
        "output_directory": str(output_dir),
    }


def write_csv(path, fieldnames, rows):
    """Write dictionaries to a CSV file with a consistent header."""
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
