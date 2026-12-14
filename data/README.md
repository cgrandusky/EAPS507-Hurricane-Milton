# Data Acquisition and Documentation

The original meteorological datasets used in this project are not included in the GitHub repository. The following instructions describe how to obtain the datasets and reproduce the analysis.

## 1. ERA5 Atmospheric Reanalysis

**Provider:** European Centre for Medium-Range Weather Forecasts (ECMWF)

**Source:** Copernicus Climate Data Store

https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels

### Download Parameters

| Parameter | Selection |
|---|---|
| Dataset | ERA5 hourly data on pressure levels |
| Product type | Reanalysis |
| Year | 2024 |
| Month | October |
| Days | 5, 6, 7, 8, 9 |
| Times (UTC) | 00:00, 06:00, 12:00, 18:00 |
| Pressure levels | 200, 700, 850 hPa |
| Variables | U-component of wind, V-component of wind, relative humidity |
| Northern boundary | 35°N |
| Southern boundary | 15°N |
| Western boundary | 105°W |
| Eastern boundary | 75°W |
| Grid spacing | 0.25° × 0.25° |
| File format | NetCDF |

If the downloaded file is compressed, extract the NetCDF file before proceeding.

Rename the file:

```text
era5_milton_oct2024.nc
```

Place it in the `data/` directory.

### Atmospheric Variables

| Variable | Description | Units |
|---|---|---|
| u | Zonal wind component | m/s |
| v | Meridional wind component | m/s |
| r | Relative humidity | % |

The analysis utilizes wind components at 200 and 850 hPa and relative humidity at 700 hPa.

## 2. NOAA Hurricane Best-Track Data

**Provider:** NOAA National Hurricane Center (NHC)

**Dataset:** Atlantic Hurricane Database (HURDAT2)

https://www.nhc.noaa.gov/data/#hurdat

The analysis was developed using the 1851–2025 Atlantic hurricane database, revised September 23rd, 2026.

Download the Atlantic HURDAT2 database and rename the text file:

```text
hurdat2_atlantic.txt
```

Place it in the `data/` directory.

The Python analysis extracts Hurricane Milton using its unique storm identifier:

```text
AL142024
```

The extracted variables include timestamps, storm classification, latitude, longitude, maximum sustained wind speed, and minimum central pressure.

## 3. Hurricane Milton Tropical Cyclone Report

The National Hurricane Center's post-storm report was consulted to provide scientific context for Milton's development, rapid intensification, and subsequent weakening.

https://www.nhc.noaa.gov/data/tcr/AL142024_Milton.pdf

## Required Local Data Directory

Before running the notebook, confirm that the following files are present:

```text
data/
├── README.md
├── era5_milton_oct2024.nc
└── hurdat2_atlantic.txt
```

The original datasets are excluded from Git version control using `.gitignore`.

The analysis notebook reads these files without modifying the original datasets.