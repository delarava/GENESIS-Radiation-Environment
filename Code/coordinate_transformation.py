# COORDINATE TRANSFORMATION: GENESIS MISSION

# Import the existing orbital file reader to use the functions made previously
from data_extraction import read_orbit, orbit_files

# Import required libraries
import numpy as np
import pandas as pd

from astropy import units as u
from astropy.time import Time

from astropy.coordinates import (
    ITRS,
    GCRS,
    CartesianRepresentation,
    CartesianDifferential
)

# FUNCTION 1: Add time tags to the trajectory

def add_time_tags(orbit_df):

    # Copy the original DataFrame
    df = orbit_df.copy()

    # Convert GPS time to UTC
    # GPS-UTC difference is 18 seconds for the 2025 dataset
    df["UTC_time"] = (
        df["GPS_time"] - pd.Timedelta(seconds=18)
    )

    # Calculate elapsed time from the first epoch (therefore starts at zero)
    df["Elapsed_time_s"] = (
        df["GPS_time"] - df["GPS_time"].iloc[0]
    ).dt.total_seconds()

    return df

# FUNCTION 2: Convert ECEF coordinates to ECI
# ITRS represents the terrestrial frame
# GCRS represents a geocentric celestial frame

def ecef_to_eci(orbit_df):

    df = orbit_df.copy()

    # Define the observation time for every epoch
    times = Time(
        df["UTC_time"].to_numpy(),
        format="datetime64",
        scale="utc"
    )

    # Convert velocity from dm/s to km/s
    velocity = CartesianDifferential(
        df["U_dm_s"].to_numpy() / 10000 * u.km / u.s,
        df["V_dm_s"].to_numpy() / 10000 * u.km / u.s,
        df["W_dm_s"].to_numpy() / 10000 * u.km / u.s
    )

    # Define the ECEF Cartesian state vector
    position = CartesianRepresentation(
        df["X_km"].to_numpy() * u.km,
        df["Y_km"].to_numpy() * u.km,
        df["Z_km"].to_numpy() * u.km,
        differentials=velocity
    )

    # Construct the Earth-fixed reference frame
    ecef = ITRS(position, obstime=times)

    # Transform to the geocentric celestial frame
    eci = ecef.transform_to(GCRS(obstime=times))

    # Store the transformed position components
    df["X_ECI_km"] = eci.cartesian.x.to_value(u.km)
    df["Y_ECI_km"] = eci.cartesian.y.to_value(u.km)
    df["Z_ECI_km"] = eci.cartesian.z.to_value(u.km)

    # Store the transformed velocity components
    df["U_ECI_km_s"] = eci.velocity.d_x.to_value(u.km/u.s)
    df["V_ECI_km_s"] = eci.velocity.d_y.to_value(u.km/u.s)
    df["W_ECI_km_s"] = eci.velocity.d_z.to_value(u.km/u.s)

    return df

# TESTING THE COORDINATE TRANSFORMATION

if __name__ == "__main__":

    # Extract the first day of orbital data
    orbit_df = read_orbit(orbit_files[0])

    # Add time tags
    orbit_df = add_time_tags(orbit_df)

    # Perform ECEF to ECI transformation
    orbit_df = ecef_to_eci(orbit_df)

    # Display time tags
    print("\nTime tags:")
    print(orbit_df[
        ["GPS_time", "UTC_time", "Elapsed_time_s"]
    ].head())

    # Display transformed position components
    print("\nECI position (km):")
    print(orbit_df[
        ["X_ECI_km", "Y_ECI_km", "Z_ECI_km"]
    ].head())

    # Display transformed velocity components
    print("\nECI velocity (km/s):")
    print(orbit_df[
        ["U_ECI_km_s", "V_ECI_km_s", "W_ECI_km_s"]
    ].head())

    print("\nNumber of transformed epochs:", len(orbit_df))

    # Now, validating the position transformation
    # The geocentric radius should remain unchanged

    radius_ecef = np.linalg.norm(
        orbit_df[["X_km", "Y_km", "Z_km"]].to_numpy(),
        axis=1
    )

    radius_eci = np.linalg.norm(
        orbit_df[
            ["X_ECI_km", "Y_ECI_km", "Z_ECI_km"]
        ].to_numpy(),
        axis=1
    )

    print("\nMaximum radius difference (km):")
    print(np.max(np.abs(radius_ecef - radius_eci)))