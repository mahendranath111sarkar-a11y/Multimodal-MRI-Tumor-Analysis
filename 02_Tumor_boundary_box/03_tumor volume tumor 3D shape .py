total_tumor_pixels=np.sum(mask_data>0)
print(total_tumor_pixels)
voxels_sizes=mask.header.get_zooms()
print(voxels_sizes)
voxel_volume=(voxels_sizes[0]*voxels_sizes[1]*voxels_sizes[2])
tumor_volume=(total_tumor_pixels*voxel_volume)
print(tumor_volume)


from mpl_toolkits.mplot3d import Axes3D
coords=np.where(mask_data>0)
fig=plt.figure(figsize=(6,6))
ax=fig.add_subplot(111,projection="3d")
ax.scatter(coords[0],coords[1],coords[2],s=1)
ax.set_title("3D visualisation")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
plt.show()

from mpl_toolkits.mplot3d import Axes3D
coords=np.where(mask_data>0)
c_x=np.mean(coords[0])
c_y=np.mean(coords[1])
c_z=np.mean(coords[2])
fig=plt.figure(figsize=(8,8))
ax=fig.add_subplot(111,projection="3d")
ax.scatter(c_x,c_y,c_z,color="red",s=100)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
ax.set_title("tumor centroid")
plt.show()
    
