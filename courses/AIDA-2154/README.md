# Image analysis and greenness validation

This contribution evaluates a 2023 Green/Grey Classification raster as a source for reproducible LGA-level Green % across 132 Alberta Local Geographic Areas.

## Method

The Python workflow transforms LGA polygons to the raster CRS, uses pixel-centre inclusion, excludes GGC NoData value 3, and calculates the share of valid pixels with class value 2. The corrected run matched the existing Green % table to the reported precision across all 132 LGAs. NDVI is a consistency reference, not ground truth.

The [analysis script](src/run_aida2154_image_baseline.py) and [assertions](src/tests_or_assertions.py) are included for inspection. Source rasters and row-level result tables are not distributed. Consult [data sources](../../DATA_SOURCES.md) before obtaining inputs or running the workflow.

## Limits

Green % describes 230 m pixels and includes natural and agricultural surfaces. It does not measure usable green-space access or individual exposure. This is a measurement-validation exercise, not a trained predictive model. Results support descriptive research and teaching only.
