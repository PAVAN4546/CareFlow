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

    missing_columns = set(required_columns) - set(df.columns)

    print("CAREFLOW DATA QUALITY SUMMARY")
    print("-" * 40)
    print(f"Total events: {len(df)}")
    print(f"Unique patient cases: {df['Case_ID'].nunique()}")
    print(f"Unique event IDs: {df['Event_ID'].nunique()}")
    print(f"Duplicate event IDs: {df['Event_ID'].duplicated().sum()}")
    print(f"Missing required columns: {missing_columns}")

    print("\nEvents by activity:")
    print(df["Activity_Name"].value_counts().to_string())

    available_columns = [
        column for column in required_columns if column in df.columns
    ]

    print("\nMissing values by column:")
    print(df[available_columns].isna().sum().to_string())

    if {"Activity_Name", "Doctor_ID"}.issubset(df.columns):
        doctor_id = df["Doctor_ID"].astype("string").str.strip()
        missing_doctor_id = df["Doctor_ID"].isna() | doctor_id.eq("").fillna(False)

        is_consultation = df["Activity_Name"].eq("Doctor Consultation")

        missing_consultation_ids = int(
            (missing_doctor_id & is_consultation).sum()
        )
        missing_other_activity_ids = int(
            (missing_doctor_id & ~is_consultation).sum()
        )

        print("\nDoctor ID quality checks:")
        print(
            "Missing Doctor_ID during Doctor Consultation: "
            f"{missing_consultation_ids}"
        )
        print(
            "Missing Doctor_ID during other activities "
            "(review according to activity rules): "
            f"{missing_other_activity_ids}"
        )


    if __name__ == "__main__":
     main()