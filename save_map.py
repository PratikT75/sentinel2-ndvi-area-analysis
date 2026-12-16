import matplotlib.pyplot as plt
import numpy as np
import rasterio

path = r"C:\Browser_images\ndvi.tif"

with rasterio.open(path) as src:
  data = src.read(1).astype("float32")

plt.figure(figsize=(8, 6))
img = plt.imshow(data, cmap="RdYlGn", vmin=-0.2, vmax=0.8)
plt.colorbar(img, label="NDVI")
plt.title("NDVI Vegetation Map")
plt.axis("off")
plt.tight_layout()
plt.savefig(r"C:\Browser_images\ndvi_map.png", dpi=200)
plt.close()

print("Saved ndvi_map.png successfully!")