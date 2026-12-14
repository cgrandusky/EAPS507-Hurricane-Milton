# EAPS 507 Final Project - Hurricane Milton
# Chloe Grandusky
# reusable functions for atmospheric analysis

import numpy as np
import pandas as pd
import xarray as xr

#------------------------------------------------------------------------------------------------------------------
# Function 1 - Load ERA5 data
def load_era5(file_path):
    """Opens ERA5 NetCDF data as an xarray dataset."""

    # check available NetCDF backends
    if "netcdf4" in xr.backends.list_engines() or "h5netcdf" in xr.backends.list_engines():
        return xr.open_dataset(file_path)

    # backup (if NetCDF backend is unavailable, its happened to me before, not again)
    import h5py

    dimensions = ("valid_time", "pressure_level", "latitude", "longitude")

    coordinates = {}
    variables = {}

    with h5py.File(file_path, "r") as file:

        # get coordinates
        for name in dimensions:
            coordinates[name] = file[name][:]

        # convert time into dates
        coordinates["valid_time"] = pd.to_datetime(
            coordinates["valid_time"], unit="s"
        )

        # get atmospheric variables and units
        for name in ["u", "v", "r"]:
            units = file[name].attrs["units"]

            if isinstance(units, bytes):
                units = units.decode()

            variables[name] = (
                dimensions, file[name][:], {"units": units}
            )

    # create xarray dataset
    dataset = xr.Dataset(variables, coords=coordinates)

    return dataset
#------------------------------------------------------------------------------------------------------------------
# Function 2 - Extract hurricane best-track data
def read_hurdat(file_path, storm_id):
    """Extracts best-track data for a selected hurricane."""

    # read lines in text file
    with open(file_path, "r") as file:
        lines = file.readlines()

    # find hurricane (using storm ID)
    for i in range(len(lines)):

        header = lines[i].split(",")

        if header[0].strip() == storm_id:

            # number of records for hurricane
            number = int(header[2])

            # get hurricane records
            storm_lines = lines[i + 1:i + 1 + number]

            break

    else:
        raise ValueError("Storm ID not found")

    # check number of records
    if len(storm_lines) != number:
        raise ValueError("Incomplete storm record")

    # empty list for hurricane data
    records = []

    for line in storm_lines:

        # separate values and remove spaces
        parts = line.split(",")
        parts = [part.strip() for part in parts]

        # combine date and time
        time = pd.to_datetime(
            parts[0] + parts[1],
            format="%Y%m%d%H%M"
        )

        # get latitude and longitude
        latitude = float(parts[4][:-1])
        longitude = float(parts[5][:-1])

        # negative values for south and west
        if parts[4][-1] == "S":
            latitude = -latitude

        if parts[5][-1] == "W":
            longitude = -longitude

        # get wind speed and central pressure
        wind = int(parts[6])
        pressure = int(parts[7])

        # save hurricane data
        records.append([
            time,
            parts[3],
            latitude,
            longitude,
            wind,
            pressure
        ])

    # dataframe column names
    columns = [
        "time",
        "status",
        "latitude",
        "longitude",
        "wind_kt",
        "pressure_hpa"
    ]

    # create dataframe
    track = pd.DataFrame(records, columns=columns)

    # replace missing data values
    track = track.replace(-999, np.nan)

    # set time as index
    track = track.set_index("time")

    # sort by time
    track = track.sort_index()

    return track
#------------------------------------------------------------------------------------------------------------------
# Function 3 - Calculate vertical wind shear
def calculate_wind_shear(u_200, v_200, u_850, v_850):
    """Calculates 200-850 hPa vertical wind shear in m/s."""

    # difference between upper and lower level winds
    u_difference = u_200 - u_850
    v_difference = v_200 - v_850

    # square both differences
    u_squared = u_difference**2
    v_squared = v_difference**2

    # calculate magnitude of wind shear
    wind_shear = np.sqrt(u_squared + v_squared)

    return wind_shear
#------------------------------------------------------------------------------------------------------------------
# Function 4 - Calculate distance from hurricane center
def distance_from_center(latitude, longitude, center_lat, center_lon):
    """Calculates distance from hurricane center in km."""

    # degrees to radians
    lat = np.deg2rad(latitude)
    lon = np.deg2rad(longitude)

    lat_center = np.deg2rad(center_lat)
    lon_center = np.deg2rad(center_lon)

    # differences in radians
    lat_difference = lat - lat_center
    lon_difference = lon - lon_center

    # haversine equation
    a = np.sin(lat_difference / 2)**2

    b = np.cos(lat) * np.cos(lat_center)

    c = np.sin(lon_difference / 2)**2

    total = a + b * c

    # prevent numerical rounding errors
    total = np.clip(total, 0, 1)

    # radius of earth in km
    radius = 6371

    # calculate distance
    distance = 2 * radius * np.arcsin(np.sqrt(total))

    return distance
#------------------------------------------------------------------------------------------------------------------
# Function 5 - Calculate environmental averages
def environmental_mean(data, distance, inner_radius=200, outer_radius=500):
    """Calculates weighted mean within a storm-centered ring."""

    # check radius values
    if inner_radius < 0 or outer_radius <= inner_radius:
        raise ValueError("Invalid radius values")

    # select grid points within ring
    mask = (distance >= inner_radius) & (distance <= outer_radius)

    # check that ring contains grid points
    if not bool(mask.any()):
        raise ValueError("No grid points in selected ring")

    # mask data outside ring
    region = data.where(mask)

    # account for differences in grid cell area
    weights = np.cos(np.deg2rad(data.latitude))

    # average over latitude and longitude
    mean = region.weighted(weights).mean(
        dim=["latitude", "longitude"]
    )

    return mean
#------------------------------------------------------------------------------------------------------------------