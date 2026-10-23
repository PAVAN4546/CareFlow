import csv
from collections import Counter, defaultdict
from pathlib import Path

source = Path("data/raw/patient_events.csv")
output = Path("outputs")
output.mkdir(parents=True, exist_ok=True)

if not source.exists() or source.stat().st_size == 0:
    raise SystemExit("Dataset missing. Generate data before running process mining.")

with source.open("r", newline="", encoding="utf-8-sig") as file:
    events = list(csv.DictReader(file))

required = {"Case_ID", "Activity_Name", "Timestamp"}
if not events or not required.issubset(events[0].keys()):
    raise SystemExit("Dataset is empty or required columns are missing.")

for event in events:
    event["Timestamp"] = event["Timestamp"].strip()

events.sort(key=lambda event: (event["Case_ID"], event["Timestamp"]))

activity_counts = Counter(event["Activity_Name"].strip() for event in events)
journeys = defaultdict(list)

for event in events:
    journeys[event["Case_ID"]].append(event["Activity_Name"].strip())

variants = Counter(
    " -> ".join(activities) for activities in journeys.values()
)

with (output / "activity_frequency.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Activity_Name", "Event_Count"])
    writer.writerows(activity_counts.most_common())

with (output / "process_variants.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Process_Variant", "Patient_Count"])
    writer.writerows(variants.most_common())

retriage_cases = sum(
    any(activity == "Re-Triage" for activity in activities)
    for activities in journeys.values()
)

print(f"Patients analyzed: {len(journeys)}")
print(f"Events analyzed: {len(events)}")
print(f"Distinct process variants: {len(variants)}")
print(f"Patients with re-triage: {retriage_cases}")
print("Outputs saved in outputs/activity_frequency.csv and outputs/process_variants.csv")
