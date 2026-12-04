import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np
from ipywidgets import interact
t1 = nib.load("TCGA-02-0009_1997.06.14_t1.nii.gz")
t1_data=t1.get_fdata()

mask = nib.load("TCGA-02-0009_1997.06.14_GlistrBoost.nii.gz")
mask_data = mask.get_fdata()

t2=nib.load("TCGA-02-0009_1997.06.14_t2.nii.gz")
t2_data=t2.get_fdata()

t1gd=nib.load("TCGA-02-0009_1997.06.14_t1Gd.nii.gz")
t1gd_data=t1gd.get_fdata()

t2flair=nib.load("TCGA-02-0009_1997.06.14_flair.nii.gz")
t2flair_data=t2flair.get_fdata()
def show_overlay(slice_num):
    tumor_mask=np.ma.masked_where(mask_data[:,:,slice_num]==0,mask_data[:,:,slice_num])
    fig,ax=plt.subplots(2,2,figsize=(6,6))
    
    ax[0,0].imshow(np.flipud(np.rot90(t1_data[:,:,slice_num])),cmap="gray")
    ax[0,0].imshow(np.flipud(np.rot90(tumor_mask)),cmap="jet",alpha=0.5)
    ax[0,0].set_title("t1 overlay")
    ax[0,0].axis("off")

    ax[0,1].imshow(np.flipud(np.rot90(t2_data[:,:,slice_num])),cmap="gray")
    ax[0,1].imshow(np.flipud(np.rot90(tumor_mask)),cmap="jet",alpha=0.5)
    ax[0,1].set_title("t2 overlay")
    ax[0,1].axis("off")

    ax[1,0].imshow(np.flipud(np.rot90(t1gd_data[:,:,slice_num])),cmap="gray")
    ax[1,0].imshow(np.flipud(np.rot90(tumor_mask)),cmap="jet",alpha=0.5)
    ax[1,0].set_title("t1gd overlay")
    ax[1,0].axis("off")


    ax[1,1].imshow(np.flipud(np.rot90(t2flair_data[:,:,slice_num])),cmap="gray")
    ax[1,1].imshow(np.flipud(np.rot90(tumor_mask)),cmap="jet",alpha=0.5)
    ax[1,1].set_title("t2 flair overlap")
    ax[1,1].axis("off")

    plt.tight_layout()
    plt.show()
interact(show_overlay,slice_num=(0,154))
