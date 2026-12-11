import nibabel as nib
import matplotlib.pyplot as plt
import nibabel as nib
from ipywidgets import interact
import imageio.v2 as imageio
import numpy as np
import matplotlib.patches as patches
import SimpleITK as sitk
from collections import Counter


import xml.etree.ElementTree as ET

tree = ET.parse("HarvardOxford-Cortical.xml")
root = tree.getroot()

label_names = {}

for label in root.iter("label"):

    xml_index = int(label.attrib["index"])

    region_name = label.text

    atlas_label = xml_index + 1

    label_names[atlas_label] = region_name

print(label_names)

def register_atlas(mri_path,atlas_path,mask_path):
    mri = sitk.ReadImage(mri_path)
    atlas=sitk.ReadImage(atlas_path)
    mri_float = sitk.Cast(mri, sitk.sitkFloat32)
    atlas_float = sitk.Cast(atlas, sitk.sitkFloat32)
    
    transform = sitk.CenteredTransformInitializer(
    mri_float,
    atlas_float,
    sitk.Euler3DTransform()
    )
    
    
    registration = sitk.ImageRegistrationMethod()

    registration.SetMetricAsMattesMutualInformation(
    numberOfHistogramBins=50
    )   
    registration.SetOptimizerAsGradientDescent(
    learningRate=1.0,
    numberOfIterations=100
    )
    registration.SetInitialTransform(transform)
    registration.SetInterpolator(
    sitk.sitkLinear
    )
    registration.SetMetricSamplingPercentage(0.1)

    registration.SetMetricSamplingStrategy(
    registration.RANDOM
    ) 
    final_transform = registration.Execute(
    mri_float,
    atlas_float
    )
    registered_atlas = sitk.Resample(
    atlas,
    mri,
    final_transform,
    sitk.sitkNearestNeighbor,
    0,
    atlas.GetPixelID()
    )
    registered_atlas_array=sitk.GetArrayFromImage(registered_atlas)
    
    tumor_img=sitk.ReadImage(mask_path)
    tumor_array=sitk.GetArrayFromImage(tumor_img)
    tumor_labels = registered_atlas_array[tumor_array>0]
    label_counts = Counter(tumor_labels)
    total = sum(v for k,v in label_counts.items() if k != 0)

    for label,count in sorted(label_counts.items(),
                          key=lambda x:x[1],
                          reverse=True):
        
        if label == 0:
            continue

        pct = 100*count/total
        print (f"{label_names[label]}: {pct:.2f}%")
register_atlas("TCGA-02-0009_1997.06.14_t1.nii.gz","HarvardOxford-cort-maxprob-thr0-1mm.nii.gz","TCGA-02-0009_1997.06.14_GlistrBoost.nii.gz") 
