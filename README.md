# Sentinel-2 NDVI Raster & Area Analysis

Automated Python pipeline to inspect a single-band NDVI GeoTIFF (`519 x 417` pixels), classify vegetation density, compute real-world area in hectares, export summary CSVs, and generate a visual NDVI map.

## Key Results
- **Total Analyzed Area:** ~1,943.59 hectares (~19.44 sq. km)
- **Low (< 0.2):** 20.72% (402.67 ha)
- **Moderate (0.2 - 0.5):** 45.80% (890.14 ha)
- **High (> 0.5):** 33.48% (650.78 ha)

## Tech Stack
- Python (`rasterio`, `numpy`, `pandas`, `matplotlib`)

## Project Files
- `save_csv.py` — Reads raster band, filters `NaN` values, calculates NDVI category shares, and exports `ndvi_summary.csv`.
- `analyze_area.py` — Reads pixel resolution and CRS, converts geographic pixel dimensions to ground area in hectares, and exports `ndvi_area_summary.csv`.
- `save_map.py` — Renders and saves `ndvi_map.png` using `RdYlGn` colormap.

## How to Run
```bash
python save_csv.py
python analyze_area.py
python save_map.py