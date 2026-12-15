# GENESIS Radiation Environment

MSc Individual Research Project for  Masters in Space Science and Engineering (Space Technology) at UCL

## Project Overview

This project investigates the radiation environment of ESA's
GENESIS mission through computational modelling, orbital
mechanics, and radiation environment analysis.

## Project Status

Currently working on: 
 *Data Extraction* and *Coordinate Transformation and Time Tagging*

The `data_extraction.py` script uses a modular programming approach to locate, inspect and extract the GENESIS orbital (SP3) and attitude (ATT) data.

Four reusable functions have been developed:

- `check_data()`: Checks the availability of data folders and files.
- `inspect_file()`: Inspects the structure and contents of raw data files.
- `read_orbit()`: Extracts GPS timestamps, position, and velocity components.
- `read_attitude()`: Extracts GPS timestamps, quaternion components, attitude mode, and source information.

The extracted data is stored in Pandas DataFrames, allowing these functions to be imported into separate Python scripts for future analysis.

The original units and reference frames are preserved during extraction. Raw data is stored locally and excluded from this repository.

The `coordinate_transformation.py` script imports the orbital
data extracted using `data_extraction.py` and implements
two reusable functions:

- `add_time_tags()` – Converts GPS timestamps to UTC and
  calculates elapsed time from the initial epoch.
- `ecef_to_eci()` – Transforms the orbital position and
  velocity components from ECEF (ITRF) to ECI (GCRS)
  using Astropy.

The transformation was successfully tested on 1,441 epochs
from the first daily orbital file. Initial validation
confirmed preservation of the geocentric radius, with a
maximum difference of approximately 7.28 × 10⁻¹² km.
