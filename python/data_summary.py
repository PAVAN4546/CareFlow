from pathlib import Path

import pandas as pd


CSV_PATH = Path("data/raw/patient_events.csv")


def main():
    # Check whether the dataset exists
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {CSV_PATH}. Run the data generator first."
        )

    # Load the dataset
    df = pd.read_csv(CSV_PATH, keep_default_na=False)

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

    if "Case_ID" in df.columns:
        print(f"Unique patient cases: {df['Case_ID'].nunique()}")

    if "Event_ID" in df.columns:
        print(f"Unique event IDs: {df['Event_ID'].nunique()}")
        print(f"Duplicate event IDs: {df['Event_ID'].duplicated().sum()}")

    print(f"Missing required columns: {missing_columns}")

    # Display events by activity
    if "Activity_Name" in df.columns:
        print("\nEvents by activity:")
        print(df["Activity_Name"].value_counts(dropna=False).to_string())

    # Display missing and blank values in available columns
    available_columns = [
        column for column in required_columns if column in df.columns
    ]

    if available_columns:
        missing_counts = {}

        for column in available_columns:
            values = df[column].astype("string").str.strip()
            missing_counts[column] = int(
                (values.isna() | values.eq("").fillna(False)).sum()
            )

        print("\nMissing or blank values by column:")
        print(pd.Series(missing_counts).to_string())

    # Report Doctor_ID completeness for each activity
    if {"Activity_Name", "Doctor_ID"}.issubset(df.columns):
        doctor_id = df["Doctor_ID"].astype("string").str.strip()

        missing_doctor_id = (
            doctor_id.isna() | doctor_id.eq("").fillna(False)
        )

        report_data = df[["Activity_Name"]].copy()
        report_data["Missing_Doctor_ID"] = missing_doctor_id.astype(int)

        activity_report = (
            report_data.groupby("Activity_Name", dropna=False)
            .agg(
                Total_Events=("Activity_Name", "size"),
                Missing_Doctor_ID=("Missing_Doctor_ID", "sum"),
            )
            .reset_index()
        )

        activity_report["Doctor_ID_Completeness_Percent"] = (
            (
                activity_report["Total_Events"]
                - activity_report["Missing_Doctor_ID"]
            )
            / activity_report["Total_Events"]
            * 100
        ).round(2)

        print("\nDoctor ID quality by activity:")
        print(activity_report.to_string(index=False))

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