
"""
CareFlow - Power BI Export Quality Validator
Member 4: Power BI and Project Integration

Validates exported dashboard datasets against source events.
"""

from pathlib import Path
import sys
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

SOURCE = ROOT / "data" / "raw" / "patient_events.csv"
OUTPUT = ROOT / "outputs" / "powerbi"

FILES = {
    "patients": OUTPUT / "patient_journey_summary.csv",
    "activities": OUTPUT / "activity_kpi_summary.csv",
    "daily": OUTPUT / "daily_activity_trend.csv",
}


class PowerBIValidator:

    def __init__(self):
        self.passed = 0
        self.failed = 0

    def check(self, condition, description):
        if condition:
            print(f"[PASS] {description}")
            self.passed += 1
        else:
            print(f"[FAIL] {description}")
            self.failed += 1

    def load_data(self):

        for name, path in FILES.items():
            if not path.exists():
                raise FileNotFoundError(
                    f"Missing {name} export: {path}"
                )

        if not SOURCE.exists():
            raise FileNotFoundError(
                f"Source dataset missing: {SOURCE}"
            )

        source = pd.read_csv(SOURCE)
        patients = pd.read_csv(FILES["patients"])
        activities = pd.read_csv(FILES["activities"])
        daily = pd.read_csv(FILES["daily"])

        return source, patients, activities, daily

    def validate_source(self, source):

        required = {
            "Event_ID",
            "Case_ID",
            "Activity_Name",
            "Timestamp",
            "Department",
        }

        self.check(
            required.issubset(source.columns),
            "Source contains all required columns"
        )

        self.check(
            not source.empty,
            "Source dataset is not empty"
        )

        self.check(
            source["Event_ID"].is_unique,
            "Source event IDs are unique"
        )

    def validate_patients(self, source, patients):

        required = [
            "Case_ID",
            "total_events",
            "journey_duration_min",
            "retriage_count",
            "lab_test_count",
            "xray_count",
            "consultation_count",
        ]

        self.check(
            set(required).issubset(patients.columns),
            "Patient export has required columns"
        )

        if not set(required).issubset(patients.columns):
            return

        self.check(
            len(patients) == source["Case_ID"].nunique(),
            "Patient count matches source"
        )

        self.check(
            patients["Case_ID"].is_unique,
            "Patient IDs contain no duplicates"
        )

        self.check(
            patients[required].notna().all().all(),
            "Required patient fields contain no nulls"
        )

        self.check(
            (patients["journey_duration_min"] >= 0).all(),
            "Patient journey durations are non-negative"
        )

        count_fields = required[1:2] + required[3:]

        self.check(
            (patients[count_fields] >= 0).all().all(),
            "Patient activity counts are non-negative"
        )

        self.check(
            patients["total_events"].sum()
            == source["Event_ID"].nunique(),
            "Patient event totals match source"
        )

    def validate_activities(self, source, activities):

        required = [
            "Activity_Name",
            "total_events",
            "unique_patients",
            "patient_coverage_pct",
        ]

        self.check(
            set(required).issubset(activities.columns),
            "Activity KPI export has required columns"
        )

        if not set(required).issubset(activities.columns):
            return

        self.check(
            activities["Activity_Name"].is_unique,
            "Activity categories are unique"
        )

        self.check(
            activities["total_events"].sum()
            == source["Event_ID"].nunique(),
            "Activity event totals match source"
        )

        self.check(
            activities["patient_coverage_pct"].between(
                0, 100
            ).all(),
            "Patient coverage percentages are valid"
        )

        self.check(
            (activities["unique_patients"] > 0).all(),
            "Activity patient counts are positive"
        )

    def validate_daily(self, source, daily):

        required = [
            "event_date",
            "Activity_Name",
            "total_events",
            "unique_patients",
        ]

        self.check(
            set(required).issubset(daily.columns),
            "Daily trend export has required columns"
        )

        if not set(required).issubset(daily.columns):
            return

        self.check(
            daily["total_events"].sum()
            == source["Event_ID"].nunique(),
            "Daily event totals match source"
        )

        self.check(
            not daily.duplicated(
                ["event_date", "Activity_Name"]
            ).any(),
            "Daily activity combinations are unique"
        )

        self.check(
            daily["event_date"].notna().all(),
            "Daily trend dates are populated"
        )

        self.check(
            (daily["total_events"] > 0).all(),
            "Daily event counts are positive"
        )

    def run(self):

        print("\nCAREFLOW POWER BI VALIDATION")
        print("=" * 48)

        source, patients, activities, daily = (
            self.load_data()
        )

        self.validate_source(source)
        self.validate_patients(source, patients)
        self.validate_activities(source, activities)
        self.validate_daily(source, daily)

        print("\n" + "=" * 48)
        print("VALIDATION RESULTS")
        print("=" * 48)

        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")

        if self.failed == 0:
            print("\nALL VALIDATION CHECKS PASSED!")
            return True

        print("\nPlease investigate the failed checks.")
        return False


def main():

    try:
        validator = PowerBIValidator()

        if not validator.run():
            sys.exit(1)

    except Exception as error:
        print(f"\nERROR: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
