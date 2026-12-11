"""
Industrial Air Quality Monitor
Intermediate Python project using OOP, CSV file handling, validation,
exception handling, filtering, and threshold-based alerts.

Run:
    python main.py
"""

import csv
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Optional

DATA_FILE = Path(__file__).with_name("air_quality_data.csv")

# Example demonstration thresholds (not workplace safety limits).
THRESHOLDS = {
    "mq2_smoke": 300.0,
    "mq9_co": 200.0,
    "mq135_air_quality": 250.0,
}


@dataclass
class Reading:
    timestamp: str
    area: str
    mq2_smoke: float
    mq9_co: float
    mq135_air_quality: float

    def alert_messages(self) -> List[str]:
        alerts = []
        for sensor, limit in THRESHOLDS.items():
            value = getattr(self, sensor)
            if value > limit:
                alerts.append(f"{sensor.upper()} reading {value:g} exceeds demo threshold {limit:g}")
        return alerts


class AirQualityMonitor:
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.readings: List[Reading] = []

    def load_data(self) -> None:
        """Load readings from CSV and validate each row."""
        self.readings.clear()
        try:
            with self.file_path.open("r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                required = {
                    "timestamp", "area", "mq2_smoke",
                    "mq9_co", "mq135_air_quality"
                }
                if not required.issubset(reader.fieldnames or []):
                    raise ValueError("CSV file is missing one or more required columns.")

                for row_number, row in enumerate(reader, start=2):
                    try:
                        datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M")
                        reading = Reading(
                            timestamp=row["timestamp"].strip(),
                            area=row["area"].strip(),
                            mq2_smoke=float(row["mq2_smoke"]),
                            mq9_co=float(row["mq9_co"]),
                            mq135_air_quality=float(row["mq135_air_quality"]),
                        )
                        self.readings.append(reading)
                    except (ValueError, TypeError) as error:
                        print(f"Skipping invalid CSV row {row_number}: {error}")
        except FileNotFoundError:
            print(f"Data file not found: {self.file_path}")
        except OSError as error:
            print(f"Could not read data file: {error}")

    def show_all_readings(self) -> None:
        if not self.readings:
            print("\nNo readings available.")
            return

        print("\n--- AIR QUALITY READINGS ---")
        for item in self.readings:
            print(
                f"{item.timestamp} | {item.area} | "
                f"MQ-2: {item.mq2_smoke:g} | "
                f"MQ-9: {item.mq9_co:g} | "
                f"MQ-135: {item.mq135_air_quality:g}"
            )

    def show_alerts(self) -> None:
        print("\n--- ALERT REPORT ---")
        alert_count = 0
        for item in self.readings:
            messages = item.alert_messages()
            if messages:
                alert_count += 1
                print(f"\n{item.timestamp} - {item.area}")
                for message in messages:
                    print(f"  WARNING: {message}")

        if alert_count == 0:
            print("No readings crossed the demonstration thresholds.")
        else:
            print(f"\nReadings with alerts: {alert_count}")

    def area_summary(self, area: str) -> None:
        selected = [
            item for item in self.readings
            if item.area.casefold() == area.casefold()
        ]
        if not selected:
            print(f"\nNo data found for area: {area}")
            return

        print(f"\n--- SUMMARY: {area} ---")
        fields = ["mq2_smoke", "mq9_co", "mq135_air_quality"]
        for field in fields:
            average = sum(getattr(item, field) for item in selected) / len(selected)
            print(f"Average {field.upper()}: {average:.2f}")

    def add_reading(self) -> None:
        print("\n--- ADD NEW READING ---")
        area = input("Enter plant area: ").strip()
        if not area:
            print("Area cannot be empty.")
            return

        try:
            timestamp = input("Enter date and time (YYYY-MM-DD HH:MM): ").strip()
            datetime.strptime(timestamp, "%Y-%m-%d %H:%M")
            mq2 = self._read_non_negative_number("Enter MQ-2 smoke value: ")
            mq9 = self._read_non_negative_number("Enter MQ-9 CO value: ")
            mq135 = self._read_non_negative_number("Enter MQ-135 air-quality value: ")
        except ValueError as error:
            print(f"Invalid input: {error}")
            return

        new_reading = Reading(timestamp, area, mq2, mq9, mq135)
        file_exists = self.file_path.exists()

        try:
            with self.file_path.open("a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=[
                        "timestamp", "area", "mq2_smoke",
                        "mq9_co", "mq135_air_quality"
                    ],
                )
                if not file_exists or self.file_path.stat().st_size == 0:
                    writer.writeheader()
                writer.writerow(new_reading.__dict__)

            self.readings.append(new_reading)
            print("Reading saved successfully.")
        except OSError as error:
            print(f"Could not save reading: {error}")

    @staticmethod
    def _read_non_negative_number(prompt: str) -> float:
        value = float(input(prompt))
        if value < 0:
            raise ValueError("Sensor values cannot be negative.")
        return value


def display_menu() -> None:
    print("\n========== INDUSTRIAL AIR QUALITY MONITOR ==========")
    print("1. View all readings")
    print("2. View threshold alerts")
    print("3. View summary for an area")
    print("4. Add a new reading")
    print("5. Reload CSV data")
    print("0. Exit")


def main() -> None:
    monitor = AirQualityMonitor(DATA_FILE)
    monitor.load_data()

    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            monitor.show_all_readings()
        elif choice == "2":
            monitor.show_alerts()
        elif choice == "3":
            area = input("Enter area name: ").strip()
            monitor.area_summary(area)
        elif choice == "4":
            monitor.add_reading()
        elif choice == "5":
            monitor.load_data()
            print(f"Loaded {len(monitor.readings)} readings.")
        elif choice == "0":
            print("Thank you for using the monitor.")
            break
        else:
            print("Invalid choice. Please select 0 to 5.")


if __name__ == "__main__":
    main()
