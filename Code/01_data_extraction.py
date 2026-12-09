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

# CONDUCTING CHECKS if the folders exist
print("Data folder exists:", data_dir.exists())
print("Orbit folder exists:", orbit_dir.exists())
print("Attitude folder exists:", attitude_dir.exists())

# Identify available orbit and attitude data files

# SP3 (Standard Product 3): standardised satellite orbit
# file format containing timestamps, positions (km)
# and, in this dataset, velocities (dm/s).

# ATT: attitude data files containing information
# about the spacecraft's orientation.
orbit_files = sorted(orbit_dir.glob("*.sp3"))
attitude_files = sorted(attitude_dir.glob("*.att"))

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

# Now, will inspect the first SP3 file to understand its header,
# timestamp, position and velocity record structure
# before implementing the data extraction function

# *It's a standardised plain-text file format used to store
# precise satellite orbital information (ephemerides)
# such as positions, optional velocities, and clock information.
orbit_file = orbit_dir / "genREF_25001.sp3"

print("\nFirst 30 lines of the orbit file:\n")

with orbit_file.open("r") as file:
    for i, line in enumerate(file):
        if i == 30:
            break

        print(line.rstrip())