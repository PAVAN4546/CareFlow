import csv
from collections import Counter, defaultdict
from datetime import UTC, datetime
from itertools import pairwise
from pathlib import Path


def parse_timestamp(value):
    """Parse timestamps consistently, including UTC-aware timestamps."""
    parsed = datetime.fromisoformat(value.strip())

    if parsed.tzinfo is not None:
        parsed = parsed.astimezone(UTC).replace(tzinfo=None)

    return parsed


def analyze_process_insights(
    input_file=Path("data/raw/patient_events.csv"),
    output_file=Path("outputs/process_insights.csv"),
):
    """Calculate case-level process insights from the event log."""
    input_file = Path(input_file)
    output_file = Path(output_file)

    if not input_file.exists() or input_file.stat().st_size == 0:
        raise FileNotFoundError(f"Dataset missing or empty: {input_file}")

    required = {"Event_ID", "Case_ID", "Activity_Name", "Timestamp"}

    with input_file.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            raise ValueError(f"Dataset must contain these columns: {sorted(required)}")

        events = list(reader)

    if not events:
        raise ValueError("Dataset contains no events.")

    journeys = defaultdict(list)
    activity_counts = Counter()
    transitions = Counter()
    retriage_cases = set()
    retriage_events = 0

    for event in events:
        case_id = (event.get("Case_ID") or "").strip()
        activity = (event.get("Activity_Name") or "").strip()
        timestamp = (event.get("Timestamp") or "").strip()

        if not case_id or not activity or not timestamp:
            raise ValueError(
                "Every event must have Case_ID, Activity_Name, and Timestamp."
            )

        journeys[case_id].append(
            {
                "activity": activity,
                "timestamp": parse_timestamp(timestamp),
            }
        )

        activity_counts[activity] += 1

        if activity.casefold() == "re-triage":
            retriage_events += 1
            retriage_cases.add(case_id)

    durations = []
    variant_counts = Counter()

    for case_events in journeys.values():
        case_events.sort(key=lambda item: item["timestamp"])

        activities = [event["activity"] for event in case_events]
        variant_counts[" > ".join(activities)] += 1

        for previous, current in pairwise(case_events):
            transitions[(previous["activity"], current["activity"])] += 1

        duration = (
            case_events[-1]["timestamp"] - case_events[0]["timestamp"]
        ).total_seconds() / 60

        durations.append(duration)

    total_cases = len(journeys)
    total_events = len(events)

    top_transition = transitions.most_common(1)
    top_variant = variant_counts.most_common(1)

    metrics = [
        (
            "total_events",
            total_events,
            "Number of event rows in the input dataset.",
        ),
        (
            "unique_patient_cases",
            total_cases,
            "Number of distinct Case_ID values.",
        ),
        (
            "distinct_activities",
            len(activity_counts),
            "Number of distinct activity names.",
        ),
        (
            "retriage_events",
            retriage_events,
            "Number of event rows named Re-Triage.",
        ),
        (
            "patients_with_retriage",
            len(retriage_cases),
            "Distinct cases containing at least one Re-Triage event.",
        ),
        (
            "patients_with_retriage_pct",
            round(len(retriage_cases) / total_cases * 100, 2),
            "Cases with Re-Triage divided by all cases, multiplied by 100.",
        ),
        (
            "average_events_per_case",
            round(total_events / total_cases, 2),
            "Total event rows divided by distinct cases.",
        ),
        (
            "distinct_process_variants",
            len(variant_counts),
            "Number of distinct ordered activity sequences.",
        ),
        (
            "most_common_transition",
            (
                f"{top_transition[0][0][0]} > {top_transition[0][0][1]}"
                if top_transition
                else "None"
            ),
            "Most frequent consecutive activity pair across cases.",
        ),
        (
            "most_common_transition_count",
            top_transition[0][1] if top_transition else 0,
            "Count of the most frequent consecutive activity pair.",
        ),
        (
            "most_common_variant",
            top_variant[0][0] if top_variant else "None",
            "Most frequent complete activity sequence.",
        ),
        (
            "most_common_variant_patient_count",
            top_variant[0][1] if top_variant else 0,
            "Number of cases following the most frequent complete sequence.",
        ),
        (
            "average_recorded_journey_minutes",
            round(sum(durations) / len(durations), 2),
            "Mean first-to-last recorded event interval per case, in minutes.",
        ),
    ]

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["metric_name", "metric_value", "definition"])
        writer.writerows(metrics)

    print(f"Cases analyzed: {total_cases}")
    print(f"Events analyzed: {total_events}")
    print(f"Cases with re-triage: {len(retriage_cases)}")
    print(f"Insights saved to: {output_file.resolve()}")

    return {name: value for name, value, _ in metrics}


def main():
    analyze_process_insights()


if __name__ == "__main__":
    main()
