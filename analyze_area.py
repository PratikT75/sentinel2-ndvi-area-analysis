import numpy as np
import pandas as pd
import rasterio

path = r"C:\Browser_images\ndvi.tif"

with rasterio.open(path) as src:
  data = src.read(1).astype("float32")
  crs = src.crs
  res_x, res_y = src.res

print("CRS:", crs)
print("Pixel Size:", res_x, "x", res_y)

valid = data[~np.isnan(data)]
total = valid.size

# Agar CRS projected (meters) mein hai toh pixel_area_m2 = abs(res_x * res_y)
# Agar CRS Geographic (degrees, jaise EPSG:4326) hai toh degree ko approximate meters mein convert karein
if crs and crs.is_geographic:
  lat_deg = (src.bounds.top + src.bounds.bottom) / 2
  m_per_deg_lat = 111320
  m_per_deg_lon = 111320 * np.cos(np.radians(lat_deg))
  pixel_area_m2 = abs(res_x * m_per_deg_lon * res_y * m_per_deg_lat)
else:
  pixel_area_m2 = abs(res_x * res_y)

low_px = np.sum(valid < 0.2)
mid_px = np.sum((valid >= 0.2) & (valid <= 0.5))
high_px = np.sum(valid > 0.5)

summary = pd.DataFrame([
    {
        "category": "Low (< 0.2)",
        "percentage": round(low_px / total * 100, 2),
        "area_hectares": round(low_px * pixel_area_m2 / 10000, 2),
    },
    {
        "category": "Moderate (0.2 - 0.5)",
        "percentage": round(mid_px / total * 100, 2),
        "area_hectares": round(mid_px * pixel_area_m2 / 10000, 2),
    },
    {
        "category": "High (> 0.5)",
        "percentage": round(high_px / total * 100, 2),
        "area_hectares": round(high_px * pixel_area_m2 / 10000, 2),
    },
])

print(summary)
summary.to_csv(r"C:\Browser_images\ndvi_area_summary.csv", index=False)