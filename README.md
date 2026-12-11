# Industrial Air Quality Monitor (Python)

## Project overview
A menu-driven Python application that reads industrial air-quality sensor sample
values from a CSV file, displays readings, checks demonstration thresholds,
calculates area-wise averages, and allows a user to add new readings.

## Features
- Object-oriented design using `Reading` and `AirQualityMonitor` classes
- CSV file reading and writing
- Input validation and exception handling
- Threshold-based warning messages
- Area-wise average calculations
- Menu-driven user interface

## Requirements
- Python 3.8 or later
- No third-party packages required

## Run the project
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

## CSV format
The sample file `air_quality_data.csv` contains:
`timestamp, area, mq2_smoke, mq9_co, mq135_air_quality`

## Important note
The sensor values and thresholds are sample demonstration values only.
They are not calibrated measurements, certified exposure limits, or a
replacement for industrial safety equipment.

## Skills demonstrated
Python fundamentals, classes and objects, functions, lists, loops,
conditionals, CSV file handling, validation, and exception handling.
