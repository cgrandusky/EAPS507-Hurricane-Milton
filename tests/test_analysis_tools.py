# EAPS 507 Final Project - Hurricane Milton
# Chloe Grandusky
# testing reusable functions

import numpy as np
import pandas as pd
import xarray as xr
import pytest

from pathlib import Path
import sys

# access functions from src folder
project_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_dir / "src"))

# import functions for testing
from analysis_tools import calculate_wind_shear
from analysis_tools import distance_from_center
from analysis_tools import environmental_mean
from analysis_tools import read_hurdat
#------------------------------------------------------------------------------------------------------------------
# Test 1 - Normal wind shear calculation

def test_wind_shear():

    # known wind components
    u_200 = 3
    v_200 = 4

    u_850 = 0
    v_850 = 0

    # expected wind shear
    expected = 5

    # calculate wind shear
    result = calculate_wind_shear(
        u_200, v_200, u_850, v_850
    )

    # compare results
    assert np.isclose(result, expected)
#------------------------------------------------------------------------------------------------------------------
# Test 2 - Vectorized wind shear calculation

def test_vectorized_wind_shear():

    # arrays of wind components
    u_200 = np.array([3, 0, 5])
    v_200 = np.array([4, 0, 12])

    u_850 = np.array([0, 0, 0])
    v_850 = np.array([0, 0, 0])

    # expected wind shear values
    expected = np.array([5, 0, 13])

    # calculate wind shear
    result = calculate_wind_shear(
        u_200, v_200, u_850, v_850
    )

    # compare arrays
    assert np.allclose(result, expected)
#------------------------------------------------------------------------------------------------------------------
# Test 3 - Distance from hurricane center

def test_distance_from_center():

    # known coordinates
    latitude = 0
    longitude = 1

    center_lat = 0
    center_lon = 0

    # expected distance in km
    expected = 111.195

    # calculate distance
    result = distance_from_center(
        latitude, longitude, center_lat, center_lon
    )

    # compare results
    assert np.isclose(result, expected, atol=0.01)
#------------------------------------------------------------------------------------------------------------------
# Test 4 - Environmental average

def test_environmental_mean():

    # create small dataset
    data = xr.DataArray(
        [[100, 10], [40, 100]],
        coords={
            "latitude": [0, 60],
            "longitude": [0, 1]
        },
        dims=["latitude", "longitude"]
    )

    # distance of each grid point in km
    distance = xr.DataArray(
        [[100, 300], [300, 600]],
        coords=data.coords,
        dims=data.dims
    )

    # expected weighted average
    expected = 20

    # calculate environmental mean
    result = environmental_mean(
        data, distance, 200, 500
    )

    # compare results
    assert np.isclose(float(result), expected)
#------------------------------------------------------------------------------------------------------------------
# Test 5 - Invalid radius values

def test_invalid_radius():

    # create small dataset
    data = xr.DataArray(
        [[10, 20]],
        coords={
            "latitude": [0],
            "longitude": [0, 1]
        },
        dims=["latitude", "longitude"]
    )

    # distances in km
    distance = xr.DataArray(
        [[300, 400]],
        coords=data.coords,
        dims=data.dims
    )

    # inner radius greater than outer radius
    with pytest.raises(ValueError):
        environmental_mean(data, distance, 500, 200)
#------------------------------------------------------------------------------------------------------------------
# Test 6 - Extract hurricane best-track data

def test_read_hurdat(tmp_path):

    # create temporary hurricane data file
    file_path = tmp_path / "test_hurdat.txt"

    # sample hurricane data
    sample_data = (
        "AL142024, MILTON, 2,\n"
        "20241007, 1200, , HU, 22.0N, 91.0W, 120, 943,\n"
        "20241007, 1800, , HU, 22.0N, 90.0W, 150, 908,\n"
    )

    # write sample data to file
    file_path.write_text(sample_data)

    # extract hurricane data
    track = read_hurdat(file_path, "AL142024")

    # check number of records
    assert len(track) == 2

    # check first timestamp
    assert track.index[0] == pd.Timestamp("2024-10-07 12:00")

    # check coordinates
    assert track.iloc[0]["latitude"] == 22.0
    assert track.iloc[0]["longitude"] == -91.0

    # check wind speed and pressure
    assert track.iloc[1]["wind_kt"] == 150
    assert track.iloc[1]["pressure_hpa"] == 908
#------------------------------------------------------------------------------------------------------------------
# yay!