# DATA EXTRACTION: GENESIS MISSION
# First will import the necessary libraries

from pathlib import Path
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

# Then will locate the raw GENESIS data and its folder
project_dir = Path(__file__).resolve().parents[1]
data_dir = project_dir / "Genesis Data"

# Locate the orbit and attitude data folders
orbit_dir = data_dir / "orbits" / "orb"
attitude_dir = data_dir / "quaternions" / "att"

# Identify available orbit and attitude data files

# SP3 (Standard Product 3): standardised satellite orbit
# file format containing timestamps, positions (km)
# and, in this dataset, velocities (dm/s).

# ATT: attitude data files containing information
# about the spacecraft's orientation.

orbit_files = sorted(orbit_dir.glob("*.sp3"))
attitude_files = sorted(attitude_dir.glob("*.att"))

# will do modular coding so will creat functions in this scrip that
# i will call onto in other scripts for analysis

# FUNCTION 1: Check available data
def check_data():

    # Check if the folders exist
    print("Data folder exists:", data_dir.exists())
    print("Orbit folder exists:", orbit_dir.exists())
    print("Attitude folder exists:", attitude_dir.exists())

    # Display the number of available files
    print("\nNumber of orbit files:", len(orbit_files))
    print("Number of attitude files:", len(attitude_files))

    # Display the first and last files
    if orbit_files:
        print("\nFirst orbit file:", orbit_files[0].name)
        print("Last orbit file:", orbit_files[-1].name)

    if attitude_files:
        print("\nFirst attitude file:", attitude_files[0].name)
        print("Last attitude file:", attitude_files[-1].name)


# FUNCTION 2: Inspect the contents of a data file
# It will display teh first 30 lines of the file
def inspect_file(file_path, number_of_lines=30):

    print(f"\nFirst {number_of_lines} lines of {file_path.name}:\n")

    with file_path.open("r") as file:
        for i, line in enumerate(file):
            if i == number_of_lines:
                break

            print(line.rstrip())


# FUNCTION 3: Extract orbital data from an SP3 file

# Using notions *, PL01, and VL01 prefixes identified previous output
# to identify the epoch (timestamp in GPS time), position components (km),
# and velocity components (dm/s)

def read_orbit(file_path):

    # Create an empty list to store the extracted data
    records = []
    record = None

    with file_path.open("r") as file:
        for line in file:

            # Extract the epoch (timestamp in GPS time)
            if line.startswith("*"):

                # Save the previous epoch's data
                if record is not None:
                    records.append(record)

                parts = line.split()

                # Extract date and time components
                year, month, day, hour, minute = map(
                    int, parts[1:6]
                )

                seconds = float(parts[6])

                # Construct the GPS timestamp
                timestamp = datetime(
                    year, month, day, hour, minute
                ) + timedelta(seconds=seconds)

                record = {"GPS_time": timestamp}

            # Extract position components (km)
            elif line.startswith("PL01") and record is not None:

                parts = line.split()

                record["X_km"] = float(parts[1])
                record["Y_km"] = float(parts[2])
                record["Z_km"] = float(parts[3])

            # Extract velocity components (dm/s)
            elif line.startswith("VL01") and record is not None:

                parts = line.split()

                record["U_dm_s"] = float(parts[1])
                record["V_dm_s"] = float(parts[2])
                record["W_dm_s"] = float(parts[3])

        # Save the final epoch's data
        if record is not None:
            records.append(record)

    # Convert the extracted data into a Pandas DataFrame
    orbit_df = pd.DataFrame(records)

    return orbit_df

# FUNCTION 4: Extract attitude data from an ATT file

def read_attitude(file_path):

    # Create an empty list to store attitude records
    records = []

    with file_path.open("r") as file:
        for line in file:

            # Skip header information and empty lines
            if line.startswith("#") or not line.strip():
                continue

            # Separate the individual parameters
            parts = line.split()

            # Construct the GPS timestamp
            timestamp = datetime.strptime(
                parts[0] + " " + parts[1],
                "%Y/%m/%d %H:%M:%S.%f"
            )

            # Extract attitude parameters
            record = {
                "GPS_time": timestamp,
                "Q_COMPR": float(parts[2]),
                "Q_COMP1": float(parts[3]),
                "Q_COMP2": float(parts[4]),
                "Q_COMP3": float(parts[5]),
                "ATT_MODE": int(parts[6]),
                "SOURCE": parts[7]
            }

            # Store the extracted epoch
            records.append(record)

    # Convert the extracted records into a DataFrame
    attitude_df = pd.DataFrame(records)

    return attitude_df

# Now, will test these extraction functions here
# to see how they will work in other scripts when called:

# to ensure that this testing section only when data_extraction.py
# is directly instructed to run
if __name__ == "__main__":

    # Check available data
    check_data()

    # Select the first orbit and attitude files
    orbit_file = orbit_files[0]
    attitude_file = attitude_files[0]

    # Inspect the first orbit file
    inspect_file(orbit_file, 30)

    # Extract orbital data
    orbit_df = read_orbit(orbit_file)

    # Display the first five extracted epochs
    print("\nExtracted orbital data:")
    print(orbit_df.head())

    # Display the number of extracted epochs
    print("\nNumber of extracted epochs:", len(orbit_df))

    # Inspect the first attitude file
    inspect_file(attitude_file, 30)

    # Extract attitude data
    attitude_df = read_attitude(attitude_file)

    # Display the first five extracted epochs
    print("\nExtracted attitude data:")
    print(attitude_df.head())

    # Display the number of extracted attitude epochs
    print("\nNumber of attitude epochs:", len(attitude_df))