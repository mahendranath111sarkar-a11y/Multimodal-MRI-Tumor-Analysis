largest_slice=np.argmax(areas)


plt.figure(figsize=(10,5))
plt.axvline(largest_slice,color="red")
plt.plot(areas)
plt.xlabel("slice number")
plt.ylabel("tumor area")
plt.title("tumor Area across MRI slice")
plt.show()
