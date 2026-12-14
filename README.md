# Hyderabad Urban Growth Monitoring and Prediction

# Project Overview

This project focuses on monitoring historical urban growth and predicting future built-up area expansion in Hyderabad, Telangana, India, using Remote Sensing, GIS, and Geo AI/ML techniques.

The project analyses annual built-up area changes from 1990 to 2026 using satellite-derived land-cover information. It also estimates future built-up area for 2027–2030 using Linear Regression.

An interactive web-based dashboard has been developed using Python and Streamlit to visualize satellite imagery, land-cover maps, historical urban growth, and future predictions.

# Objectives

To monitor the historical urban expansion of Hyderabad.

To analyse changes in built-up areas over time.

To visualize RGB satellite images and land-cover classification maps.

To calculate and display annual built-up area statistics.

To compare urban growth between selected years.

To predict future built-up area expansion for 2027–2030.

To develop an interactive dashboard for visualizing urban growth patterns.

# Technologies Used

Google Earth Engine (GEE): Satellite data processing and analysis.

Bhoonidhi (NRSC/ISRO): Satellite data access and exploration.

QGIS: Geospatial analysis and land-cover visualization.

Python: Data processing and analysis.

Streamlit: Interactive dashboard development.

Pandas & NumPy: Data manipulation and numerical calculations.

Matplotlib: Graphs and visualization.

Pillow (PIL): Image reading and processing.

Rasterio: Reading and displaying satellite raster datasets.

GitHub: Source code management and project hosting.

# Project Workflow

Study Area Identification

AOI Boundary Preparation

Satellite Data Collection

Image Preprocessing

Spectral Index Calculation (NDVI, NDBI, MNDWI)

Training Sample Preparation

Supervised Land-Cover Classification

Historical Urban Growth Analysis

Built-up Area Calculation

Future Built-up Area Prediction

Interactive Dashboard Development

# Dashboard Features

Year Selection
Select a year between 1990 and 2030 to view the corresponding built-up area and data status.

RGB Satellite Images
Displays RGB satellite imagery for historical years.

Land-Cover Maps
Displays land-cover classification maps to visualize the spatial distribution of built-up areas and other land-cover classes.

Year Comparison
Compare RGB satellite images and land-cover maps between two selected historical years.

Built-up Area Growth Graph
Visualizes annual built-up area changes from 1990 to 2026 and future area predictions for 2027–2030.

Future Prediction
Uses Linear Regression on historical annual built-up area values to estimate future built-up area expansion.

CSV Download
Allows users to download historical and predicted built-up area statistics in CSV format.

Urban Growth Video
Displays a video illustrating the changes in urban land-cover patterns over time.

# Study Period

Historical Analysis: 1990–2026

Future Prediction: 2027–2030

# Project Structure

Hyderabad-Urban-Growth/ │ ├── data/ │ ├── rgb/ │ ├── landcover/ │ └── video.mp4 │ ├── app.py ├── requirements.txt └── README.md
