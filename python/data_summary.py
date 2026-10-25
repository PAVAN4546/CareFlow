from pathlib import Path

import pandas as pd


CSV_PATH = Path("data/raw/patient_events.csv")


def main():
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {CSV_PATH}. Run the data generator first."
        )

    df = pd.read_csv(CSV_PATH)

    required_columns = [
        "Event_ID",
        "Case_ID",
        "Activity_Name",
        "Timestamp",
        "Department",
        "Doctor_ID",
        "Paperwork_Status",
    ]

    print("CAREFLOW DATA QUALITY SUMMARY")
    print("-" * 40)
    print(f"Total events: {len(df)}")
    print(f"Unique patient cases: {df['Case_ID'].nunique()}")
    print(f"Unique event IDs: {df['Event_ID'].nunique()}")
    print(f"Duplicate event IDs: {df['Event_ID'].duplicated().sum()}")
    print(f"Missing required columns: {set(required_columns) - set(df.columns)}")
    print("\nEvents by activity:")
    print(df["Activity_Name"].value_counts().to_string())
    print("\nMissing values by column:")
    print(df[required_columns].isna().sum().to_string())


if __name__ == "__main__":
    main()