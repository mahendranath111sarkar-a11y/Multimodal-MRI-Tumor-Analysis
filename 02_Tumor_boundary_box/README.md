# Tumor Spatial Localization and Boundary Box Analysis Using Brain MRI

## Overview

This project focuses on identifying the location and spatial distribution of a brain tumor using MRI data and tumor segmentation masks.

Python was used to extract tumor coordinates, draw a bounding box around the tumor, calculate its area across different MRI slices and visualize its position in 3D space.

## Work Done

- Extracted tumor coordinates from the segmentation mask using NumPy.
- Identified the minimum and maximum coordinates of the tumor.
- Created a bounding box to show the tumor location on the MRI image.
- Calculated tumor area across different MRI slices.
- Identified the slice containing the largest tumor area.
- Created a 3D visualization using tumor coordinates.
- Calculated and visualized the tumor centroid.

## Tools and Libraries

- Python
- NumPy
- Matplotlib
- NiBabel
- Matplotlib 3D Toolkit

## Results

### 1. Tumor Bounding Box

The bounding box was created using the minimum and maximum tumor coordinates to show its approximate location on the MRI image.

![Tumor Bounding Box](Results/01_output_of_tumor_bounding_box.png)

### 2. Tumor Area Across MRI Slices

The tumor area was calculated for different slices to observe how its size changes across the MRI volume. The slice with the maximum tumor area was also identified.

![Tumor Area Across Slices](Results/02_Tumor_variation_accross_slice.png)

### 3. 3D Tumor Visualization

Tumor coordinates were plotted in 3D space to visualize the spatial distribution of the segmented tumor.

![3D Tumor Visualization](Results/03_3D_tumor_shape.png)

### 4. Tumor Centroid

The centroid was calculated from the tumor coordinates and displayed as a point in the 3D visualization.

![Tumor Centroid](Results/Tumor_centroid.png)

## What I Learned

Through this project, I learned how to extract spatial information from tumor segmentation masks, calculate tumor boundaries and area, and visualize tumor coordinates in 3D space.

This work helped me understand how basic mathematical operations and Python libraries can be used to study the location and shape of a tumor in brain MRI data.

It also provided a foundation for my next project involving brain atlas registration and identification of anatomical regions containing tumor.
