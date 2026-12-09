import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

coords = np.where(mask_data[:,:,80] > 0)

x_min = np.min(coords[1])
x_max = np.max(coords[1])

y_min = np.min(coords[0])
y_max = np.max(coords[0])

plt.figure(figsize=(6,6))

plt.imshow(
    t1_data[:,:,80],
    cmap="gray"
)

rect = patches.Rectangle(
    (x_min, y_min),
    x_max - x_min,
    y_max - y_min,
    linewidth=1,
    edgecolor='red',
    facecolor='none'
)

plt.gca().add_patch(rect)

plt.axis("off")

plt.show()
