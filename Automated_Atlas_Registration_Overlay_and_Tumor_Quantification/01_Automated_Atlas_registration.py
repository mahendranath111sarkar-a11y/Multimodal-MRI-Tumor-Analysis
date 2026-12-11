import nibabel as nib
import matplotlib.pyplot as plt
import nibabel as nib
from ipywidgets import interact
import imageio.v2 as imageio
import numpy as np
import matplotlib.patches as patches
import SimpleITK as sitk
from collections import Counter
def register_atlas(mri_path,atlas_path):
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
    return registered_atlas,final_transform
registered_atlas,final_transform=register_atlas("TCGA-02-0009_1997.06.14_t1.nii.gz","HarvardOxford-cort-maxprob-thr0-1mm.nii.gz")
print(registered_atlas)
print(final_transform)
registered_atlas_array=sitk.GetArrayFromImage(registered_atlas)
print(type(registered_atlas))
print(np.unique(registered_atlas_array))
