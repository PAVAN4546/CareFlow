import argparse
from pathlib import Path

import numpy as np
import pandas as pd

COLUMNS = [
    "Event_ID",
    "Case_ID",
    "Activity_Name",
    "Timestamp",
    "Department",
    "Doctor_ID",
    "Paperwork_Status",
]


def generate_patient_data(
    patients: int = 1000,
    seed: int = 42,
    loopback_probability: float = 0.25,
) -> pd.DataFrame:
    """Generate synthetic emergency-room patient event data."""

    if patients < 1:
        raise ValueError("patients must be at least 1")

    if not 0 <= loopback_probability <= 1:
        raise ValueError("loopback_probability must be between 0 and 1")

    rng = np.random.default_rng(seed)
    events = []

    for patient_num in range(1, patients + 1):
        case_id = f"CASE_{patient_num:05d}"

        # Patients arrive at different times.
        current_time = pd.Timestamp("2026-01-01") + pd.Timedelta(
            minutes=int(rng.integers(0, 30 * 24 * 60))
        )

        # Each patient follows an emergency-room pathway.
        activities = [
            ("Registration", "Reception"),
            ("Triage", "Emergency"),
            ("Doctor Consultation", "Emergency"),
        ]

        # Some patients require diagnostic tests.
        if rng.random() < 0.35:
            activities.append(("Lab Test", "Laboratory"))

        elif rng.random() < 0.15:
            activities.append(("X-Ray", "Radiology"))

        # Some patients return to triage for reassessment.
        if rng.random() < loopback_probability:
            activities.extend(
                [
                    ("Re-Triage", "Emergency"),
                    ("Doctor Consultation", "Emergency"),
                ]
            )

        activities.extend(
            [
                ("Treatment", "Emergency"),
                ("Discharge", "Emergency"),
            ]
        )

        for activity, department in activities:
            current_time += pd.Timedelta(minutes=int(rng.integers(5, 46)))

            paperwork = (
                "Pending"
                if activity == "Registration" and rng.random() < 0.10
                else "Complete"
            )

            doctor_id = (
                f"DOC_{int(rng.integers(1, 11)):03d}"
                if activity in ("Doctor Consultation", "Re-Triage", "Treatment")
                else None
            )

            events.append(
                {
                    "Event_ID": f"EVT_{len(events) + 1:07d}",
                    "Case_ID": case_id,
                    "Activity_Name": activity,
                    "Timestamp": current_time,
                    "Department": department,
                    "Doctor_ID": doctor_id,
                    "Paperwork_Status": paperwork,
                }
            )

    df = pd.DataFrame(events, columns=COLUMNS)

    # Keep the event log in chronological order within each patient case.
    df = df.sort_values(
        ["Case_ID", "Timestamp"],
        kind="stable",
    ).reset_index(drop=True)

    return df


def main():
    parser = argparse.ArgumentParser(
        description="Generate synthetic CareFlow patient event data."
    )
    parser.add_argument("--patients", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--loopback-probability", type=float, default=0.25)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/raw/patient_events.csv"),
    )

    args = parser.parse_args()

    df = generate_patient_data(
        patients=args.patients,
        seed=args.seed,
        loopback_probability=args.loopback_probability,
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.output, index=False)

    print(f"Generated {len(df)} events for {args.patients} patients.")
    print(f"Saved to: {args.output}")
    print(f"Unique patients: {df['Case_ID'].nunique()}")
    print(f"Activities: {df['Activity_Name'].nunique()}")
    print("\nFirst five events:")
    print(df.head().to_string(index=False))


if __name__ == "__main__":
    main()
