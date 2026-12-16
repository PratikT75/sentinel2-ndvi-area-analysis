import numpy as np
import pandas as pd
import rasterio

path = r"C:\Browser_images\ndvi.tif"

with rasterio.open(path) as src:
  data = src.read(1).astype("float32")

valid = data[~np.isnan(data)]
total = valid.size

low = np.sum(valid < 0.2) / total * 100
mid = np.sum((valid >= 0.2) & (valid <= 0.5)) / total * 100
high = np.sum(valid > 0.5) / total * 100

summary = pd.DataFrame([
    {"category": "Low (< 0.2)", "percentage": round(low, 2)},
    {"category": "Moderate (0.2 - 0.5)", "percentage": round(mid, 2)},
    {"category": "High (> 0.5)", "percentage": round(high, 2)},
])

summary.to_csv(r"C:\Browser_images\ndvi_summary.csv", index=False)
print("Saved ndvi_summary.csv successfully!")