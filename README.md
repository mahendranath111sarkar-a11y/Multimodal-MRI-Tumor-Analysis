# Multimodal-MRI-Tumor-Analysis
# Multimodal MRI Tumor Analysis

A collection of Python-based projects involving brain MRI visualization, tumor localization and anatomical analysis using MRI data and brain atlas information.

## Overview

This repository contains my work on brain MRI data analysis using Python. The work started with visualizing different MRI sequences and tumor segmentation masks, followed by tumor localization and spatial analysis.

The main focus of this repository is an automated workflow that combines brain atlas registration with tumor segmentation to identify anatomical brain regions containing tumor and calculate the percentage distribution of tumor voxels across those regions.

---

# Featured Project

## 1. Automated Brain Atlas Registration, Overlay and Tumor Quantification

**Folder:** `03_Automated_Atlas_Registration_Overlay_and_Tumor_Quantification/`

This is the main project of this repository.

The aim was to register an anatomical brain atlas to a patient's MRI and use the registered atlas together with a tumor segmentation mask to identify which anatomical brain regions contain tumor.

I combined atlas registration, image resampling and tumor label analysis into a single Python function using SimpleITK and NumPy.

### Main Work

**1. Atlas Registration**

- Loaded patient T1-weighted MRI and the Harvard-Oxford cortical atlas.
- Converted both images to float32 for registration.
- Used `CenteredTransformInitializer` with an Euler 3D transformation for initial alignment.
- Used Mattes Mutual Information as the registration metric.
- Applied Gradient Descent optimization with 100 iterations.
- Used random metric sampling with a sampling percentage of 0.1.

**2. Atlas Resampling and Overlay**

- Applied the final transformation to the anatomical atlas.
- Resampled the atlas into the patient's MRI space.
- Used nearest-neighbor interpolation to preserve the atlas labels.
- Used the registered atlas, tumor segmentation mask and T1 MRI for anatomical visualization.

**3. Tumor Quantification Across Brain Regions**

- Extracted atlas labels at locations where the tumor segmentation mask was present.
- Used Python's `Counter` to count tumor voxels belonging to different anatomical regions.
- Excluded background label 0 from the calculation.
- Calculated the percentage distribution of tumor voxels across the identified brain regions.
- Sorted the results according to their voxel counts and generated a quantitative report.

### Example Result

The analysis identified several anatomical regions containing tumor.

Some of the highest percentage values from the quantitative report were:

| Anatomical brain region | Tumor voxel distribution |
|---|---:|
| Angular Gyrus | 22.96% |
| Middle Temporal Gyrus, temporooccipital part | 17.00% |
| Supramarginal Gyrus, posterior division | 13.91% |
| Precuneous Cortex | 12.70% |
| Lateral Occipital Cortex, superior division | 12.29% |

These percentages represent the distribution of tumor-mask voxels across the identified anatomical regions, not the percentage of each brain region occupied by tumor.

### Results and Visualization

**Atlas and Tumor Overlay**

The registered atlas and tumor segmentation are displayed together with the patient's MRI to visualize tumor location in relation to anatomical brain regions.

![Atlas and Tumor Overlay](03_Automated_Atlas_Registration_Overlay_and_Tumor_Quantification/Results/atlas_overlay.png)

**Quantitative Report**

![Tumor Quantification Report](03_Automated_Atlas_Registration_Overlay_and_Tumor_Quantification/Results/quantitative_report.png)

[Explore Project 3 and its code](./03_Automated_Atlas_Registration_Overlay_and_Tumor_Quantification/)

---

# Other Projects

## 2. Multimodal Brain MRI Visualization and Tumor Overlay

**Folder:** `01_MRI_Visualization/`

This project involved visualizing different brain MRI sequences and displaying tumor segmentation masks.

### Work Performed

- Visualized T1, T2, T1Gd and T2-FLAIR MRI sequences.
- Displayed brain images in axial, sagittal and coronal views.
- Overlaid tumor segmentation masks on MRI images.
- Used an interactive slider to view different image slices.
- Compared tumor appearance across different MRI sequences.

[Explore Project 1](./01_MRI_Visualization/)

## 3. Tumor Spatial Localization and Boundary Box Analysis

**Folder:** `02_Tumor_Boundary_Box/`

This project focused on identifying the location and spatial distribution of a tumor using its segmentation mask.

### Work Performed

- Extracted tumor coordinates using NumPy.
- Identified tumor boundaries using a bounding box.
- Calculated tumor area across different MRI slices.
- Identified the slice with the largest tumor area.
- Visualized tumor coordinates in 3D space.
- Calculated and displayed the tumor centroid.

[Explore Project 2](./02_Tumor_Boundary_Box/)

---

## Tools and Libraries

- **Python** – Main programming language.
- **NumPy** – Array operations and coordinate extraction.
- **Matplotlib** – MRI visualization and plotting.
- **NiBabel** – Loading and working with NIfTI files.
- **SimpleITK** – Image registration and resampling.
- **ipywidgets** – Interactive MRI visualization.
- **Collections (Counter)** – Counting tumor voxels across anatomical regions.

## What I Learned

Through these projects, I gained experience in:

- Working with multimodal brain MRI data.
- Loading and visualizing NIfTI images.
- Understanding tumor segmentation masks.
- Extracting spatial information from medical images.
- Performing image registration using SimpleITK.
- Working with anatomical brain atlas labels.
- Calculating tumor voxel distribution across anatomical regions.
- Using Python for medical image processing and basic quantitative analysis.

## Future Directions

I would like to continue developing these projects by exploring machine learning and deep learning methods for medical image analysis, as well as further applications of computational methods in neuroscience.

## Note

This repository documents my learning and computational work with brain MRI data. The visualizations and quantitative results are intended for educational and research purposes and are not intended for clinical diagnosis.
