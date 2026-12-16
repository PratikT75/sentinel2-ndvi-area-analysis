# checking bands or pixels
import numpy as np
import rasterio

path = r"C:\Browser_images\ndvi.tif"

with rasterio.open(path) as src:
  print("Kitne bands hain:", src.count)
  print("Size (Width x Height):", src.width, "x", src.height)
  data = src.read(1).astype("float32")
  print(
      "Min / Average / Max:",
      np.nanmin(data),
      np.nanmean(data),
      np.nanmax(data),
  ) 
