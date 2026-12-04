import nibabel as nib
import numpy as np
import matplotlib.pyplot as plt
from ipywidgets import interact 
def show_slice(slice_num):
    fig,ax=plt.subplots(2,2,figsize=(6,6))

    
    ax[0,0].imshow(np.rot90(t1_data[slice_num,:,:]),cmap="gray")
    ax[0,0].imshow(np.rot90(mask_data[slice_num,:,:]),cmap="jet",alpha=0.5)
    ax[0,0].set_title("T1 OVERLAY")
    ax[0,0].axis("off") 
    

    
    
    ax[0,1].imshow(np.rot90(t2_data[slice_num,:,:]),cmap="gray")
    ax[0,1].imshow(np.rot90(mask_data[slice_num,:,:]),cmap="jet",alpha=0.5)
    ax[0,1].set_title("T2 OVERLAY")
    ax[0,1].axis("off")
    
    
    
    ax[1,0].imshow(np.rot90(t1gd_data[slice_num,:,:]),cmap="gray")
    ax[1,0].imshow(np.rot90(mask_data[slice_num,:,:]),cmap="jet",alpha=0.5)
    ax[1,0].set_title("T1GD OVERLAY")
    ax[1,0].axis("off")
    

    
    ax[1,1].imshow(np.rot90(t2flair_data[slice_num,:,:]),cmap="gray")
    ax[1,1].imshow(np.rot90(mask_data[slice_num,:,:]),cmap="jet",alpha=0.5)
    ax[1,1].set_title("T2FLAIR OVERLAY")
    ax[1,1].axis("off")
    

    plt.tight_layout()  
    plt.show()
    
    
interact(show_slice,slice_num=(0,239))
    





  
