Ross Fire Wildfire Risk Analysis

Overview

This project explores wildfire risk using fuel models, weather conditions, and real terrain data from Palo Pinto County, Texas.



The project was inspired by the Ross Fire and was developed to better understand wildfire behavior and geospatial risk modeling.



Research Questions

How do different fuel models respond to weather conditions?

How does vegetation modify wind at the flame front?

How does terrain influence wildfire risk?

Where are the highest-risk locations within the study area?

Methods

Fuel Analysis

Compared:



Fuel Model 1

Fuel Model 4

Fuel Model 101

Fuel Model 145

Weather Analysis

Investigated:



Midflame wind speed

Canopy cover effects

Canopy height effects

Terrain Analysis

Used:



USGS Digital Elevation Model (DEM)

Slope calculations

Terrain risk mapping

Wildfire Risk Modeling

Combined:



Terrain + Fuel + Weather = Wildfire Risk



Key Findings

Fine fuels displayed greater atmospheric sensitivity.

Vegetation significantly reduced midflame wind speed.

Steep terrain strongly influenced wildfire risk.

Highest-risk areas were associated with steep slopes rather than maximum elevation.

Technologies

Python

Jupyter Notebook

Pyretechnics

Rasterio

NumPy

Pandas

Matplotlib

Repository Structure

src/        Python scripts

notebooks/  Jupyter notebooks

figures/    Generated plots

data/       Input data and metadata

docs/       Project notes

Future Work

Incorporate NLCD land-cover data

Add observed weather datasets

Include fuel moisture products

Develop county-scale wildfire hazard maps

Build uncertainty and ensemble-risk analyses

