def image_overlay(mri_path,mask_path,atlas_path,slice_no=80):
    mri = sitk.ReadImage(mri_path)
    tumor_img=sitk.ReadImage(mask_path)
    mri_array=sitk.GetArrayFromImage(mri)
    tumor_array=sitk.GetArrayFromImage(tumor_img)
    #masking
    modified_atlas=np.ma.masked_where(registered_atlas_array[slice_no,:,:]==0,registered_atlas_array[slice_no,:,:])
    modified_tumor_array=np.ma.masked_where(tumor_array[slice_no,:,:]==0,tumor_array[slice_no,:,:])
    #overlaying
    plt.figure(figsize=(8,8))
    plt.imshow(mri_array[slice_no,:,:],cmap="gray")
    plt.imshow(modified_tumor_array,cmap="Reds",alpha=0.5)
    plt.imshow(modified_atlas,cmap="jet",alpha=0.3)
    plt.axis("off")
    plt.title("total_overlay")
    plt.savefig("overlay.png", bbox_inches="tight")
    print("overlay image save as overlay.png")
image_overlay("TCGA-02-0009_1997.06.14_t1.nii.gz","TCGA-02-0009_1997.06.14_GlistrBoost.nii.gz","HarvardOxford-cort-maxprob-thr0-1mm.nii.gz")    
