# Environmental Wind Shear and Midlevel Relative Humidity During the Rapid Intensification of Hurricane Milton (2024)

**Author:** Chloe Grandusky  
**Institution:** Purdue University  
**Department:** Earth, Atmospheric, and Planetary Sciences  
**Course:** EAPS 50700 — Introduction to Analysis and Computing with Geoscience Data  
**Semester:** Fall 2026

## Project Overview

Rapid intensification remains a significant challenge in tropical cyclone forecasting. This project investigates the atmospheric environment surrounding Hurricane Milton during its rapid intensification and weakening in October 2024.

### Research Question

How did 200–850 hPa environmental vertical wind shear and 700 hPa relative humidity change as Hurricane Milton rapidly intensified into a Category 5 hurricane?

## Data Sources

- ECMWF ERA5 atmospheric reanalysis, accessed through the Copernicus Climate Data Store.
- NOAA National Hurricane Center Atlantic Hurricane Database (HURDAT2).

The analysis covers October 5th–9th, 2024, using atmospheric data sampled at six-hour intervals.

Detailed data acquisition instructions are provided in [data/README.md](data/README.md).

## Methodology

- Data inspection, validation, and quality control.
- Calculation of 200–850 hPa vertical wind shear.
- Storm-centered environmental sampling between 200 and 500 km.
- Cosine-of-latitude area-weighted environmental averaging.
- Identification of 24-hour rapid intensification windows.
- Sensitivity analysis of relative humidity quality control and environmental sampling boundaries.

## Main Findings

Between October 6th at 1800 UTC and October 7th at 1800 UTC:

- Maximum sustained winds increased from 70 to 150 kt.
- Minimum central pressure decreased from 986 to 908 hPa.
- Environmental wind shear increased from 3.05 to 5.62 m/s.
- Environmental relative humidity decreased from 78.61% to 71.22%.

These results suggest that Milton rapidly intensified while relatively modest environmental wind shear and substantial midlevel moisture were present, despite neither variable becoming continuously more favorable.

Environmental wind shear increased to approximately 16.09 m/s during the later weakening stage.

## Scientific Figures

1. [Deep-layer vertical wind shear maps](figures/01_wind_shear_maps.png)
2. [Midlevel relative humidity maps](figures/02_relative_humidity_maps.png)
3. [Hurricane intensity and environmental time series](figures/03_environment_time_series.png)

[Processed environmental results](figures/environmental_summary.csv)

![Hurricane Milton environmental time series](figures/03_environment_time_series.png)

## Repository Structure

```text
EAPS507-Hurricane-Milton/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── README.md
├── notebooks/
│   └── EAPS507_Milton2024.ipynb
├── src/
│   └── analysis_tools.py
├── tests/
│   └── test_analysis_tools.py
└── figures/
    ├── 01_wind_shear_maps.png
    ├── 02_relative_humidity_maps.png
    ├── 03_environment_time_series.png
    └── environmental_summary.csv
```

## Reproducing the Analysis

This project was developed using Python 3.13.15 within Purdue University's Scholar computing environment.

### 1. Clone the repository

```bash
git clone https://github.com/cgrandusky/EAPS507-Hurricane-Milton.git
cd EAPS507-Hurricane-Milton
```

### 2. Install Python dependencies

Use a compatible Python environment and install the dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install jupyterlab
```

### 3. Obtain the original datasets

Follow the instructions in `data/README.md`.

The original meteorological datasets are intentionally excluded from GitHub.

### 4. Run the automated tests

From the repository root:

```bash
python -m pytest tests/
```

### 5. Execute the notebook

Launch JupyterLab:

```bash
jupyter lab
```

Open `notebooks/EAPS507_Milton2024.ipynb`.

Select the appropriate Python kernel, restart the kernel, and execute all cells in order.

The scientific figures and processed environmental results will be generated in the `figures/` directory.

## Limitations

This investigation is limited by ERA5 grid spacing, six-hour atmospheric sampling, environmental averaging, and the analysis of a single tropical cyclone. Ocean heat content, sea surface temperature, and internal hurricane dynamics were not directly investigated.

## References

- [Copernicus Climate Data Store — ERA5 Pressure-Level Reanalysis](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels)
- [NOAA National Hurricane Center — HURDAT2](https://www.nhc.noaa.gov/data/#hurdat)
- [National Hurricane Center — Hurricane Milton Tropical Cyclone Report](https://www.nhc.noaa.gov/data/tcr/AL142024_Milton.pdf)
- [Natural Earth Geographic Data](https://www.naturalearthdata.com/)

## Acknowledgments

Acknowledgments and details regarding AI assistance are provided in the main scientific notebook.