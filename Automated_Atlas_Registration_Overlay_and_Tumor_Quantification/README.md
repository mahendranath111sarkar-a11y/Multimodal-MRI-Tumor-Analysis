# Automated Brain Atlas Registration, Overlay and Tumor Quantification

## Overview

This project focuses on aligning a brain anatomical atlas with patient MRI data and identifying the brain regions affected by a tumor.

The atlas was registered to the patient's MRI space using SimpleITK. After registration, the atlas, tumor segmentation mask and T1 MRI were used together to visualize the tumor location and identify the anatomical regions containing tumor.

The tumor distribution across different brain regions was also calculated using Python.

## Work Done

- Loaded patient MRI data, tumor segmentation masks and a brain anatomical atlas.
- Registered the anatomical atlas to the patient MRI space using SimpleITK.
- Applied the registration transformation to align the atlas with the MRI.
- Created an automated overlay of the registered atlas, tumor mask and T1 MRI.
- Identified anatomical brain regions containing tumor.
- Counted tumor voxels belonging to different anatomical regions.
- Calculated the percentage distribution of tumor voxels across these regions.
- Generated a quantitative report showing the affected brain regions.

## Tools and Libraries

- Python
- NumPy
- SimpleITK
- NiBabel
- Matplotlib
- Collections (Counter)

## Workflow

1. Load the patient MRI, anatomical atlas and tumor segmentation mask.
2. Register the atlas to the patient MRI space.
3. Apply the transformation to obtain the registered atlas.
4. Overlay the registered atlas and tumor segmentation on the MRI.
5. Extract atlas labels corresponding to tumor voxels.
6. Count the tumor voxels in each anatomical region.
7. Calculate the percentage distribution and generate a report.

## Results
### 1. Registration Transform
Image (00000240202ABB10)
  RTTI typeinfo:   class itk::Image<unsigned char,3>
  Reference Count: 1
  Modified Time: 1789649
  Debug: Off
  Object Name: 
  Observers: 
    none
  Source: (none)
  Source output name: (none)
  Release Data: Off
  Data Released: False
  Global Release Data: Off
  PipelineMTime: 1789636
  UpdateMTime: 1789648
  RealTimeStamp: 0 seconds 
  LargestPossibleRegion: 
    Dimension: 3
    Index: [0, 0, 0]
    Size: [240, 240, 155]
  BufferedRegion: 
    Dimension: 3
    Index: [0, 0, 0]
    Size: [240, 240, 155]
  RequestedRegion: 
    Dimension: 3
    Index: [0, 0, 0]
    Size: [240, 240, 155]
  Spacing: [1, 1, 1]
  Origin: [0, -239, 0]
  Direction: 
1 0 0
0 1 0
0 0 1

  IndexToPointMatrix: 
1 0 0
0 1 0
0 0 1

  PointToIndexMatrix: 
1 0 0
0 1 0
0 0 1

  Inverse Direction: 
1 0 0
0 1 0
0 0 1

  PixelContainer: 
    ImportImageContainer (0000024020631FE0)
      RTTI typeinfo:   class itk::ImportImageContainer<unsigned __int64,unsigned char>
      Reference Count: 1
      Modified Time: 1789646
      Debug: Off
      Object Name: 
      Observers: 
        none
      Pointer: 0000024027109040
      Container manages memory: true
      Size: 8928000
      Capacity: 8928000

itk::simple::Euler3DTransform
 Euler3DTransform (000002401FFA98E0)
   RTTI typeinfo:   class itk::Euler3DTransform<double>
   Reference Count: 1
   Modified Time: 1789442
   Debug: Off
   Object Name: 
   Observers: 
     none
   Matrix: 
     0.935239 0.228632 -0.270289 
     -0.322906 0.863892 -0.386551 
     0.145122 0.448795 0.881772 
   Offset: [-67.9994, 65.4203, 42.0232]
   Center: [118.633, -98.0592, 77.0941]
   Translation: [-118.939, 10.6587, 6.11634]
   Inverse: 
     0.935239 -0.322906 0.145122 
     0.228632 0.863892 0.448795 
     -0.270289 -0.386551 0.881772 
   Singular: 0
   AngleX: 0.465417
   AngleY: -0.163118
   AngleZ: -0.258722
   ComputeZYX: Off

<class 'SimpleITK.SimpleITK.Image'>
[ 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23
 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47
 48]



### 2. Automated Atlas and Tumor Overlay

The registered atlas, tumor segmentation and MRI were combined to visualize the tumor location in relation to anatomical brain regions.

![Atlas and Tumor Overlay](Results/03_Tumor_overlay.png)

### 3. Tumor Distribution Across Brain Regions

Tumor voxels were counted according to their corresponding anatomical atlas labels. Their percentage distribution was then calculated.

![Quantitative Report](Results/02_quantative_Report.png)


## What I Learned

Through this project, I learned how to perform image registration using SimpleITK, work with anatomical atlas labels and combine MRI data with tumor segmentation masks.
I also learned how to use Python to count tumor voxels in different anatomical regions and calculate their percentage distribution.
This project helped me understand how MRI processing, image registration and basic quantitative analysis can be combined to study tumor location in the brain.
