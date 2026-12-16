import numpy as np
import rasterio

path = r"C:\Browser_images\ndvi.tif"

with rasterio.open(path) as src:
  data = src.read(1).astype("float32")

valid = data[~np.isnan(data)]
total = valid.size

low = np.sum(valid < 0.2) / total * 100
mid = np.sum((valid >= 0.2) & (valid <= 0.5)) / total * 100
high = np.sum(valid > 0.5) / total * 100

print(f"Low (< 0.2): {low:.2f}%")
print(f"Moderate (0.2 - 0.5): {mid:.2f}%")
print(f"High (> 0.5): {high:.2f}%")