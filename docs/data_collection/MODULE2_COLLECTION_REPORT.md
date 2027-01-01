# PS03 – Module 2 Dataset Collection Report

## Dataset status
All files in this package are SYNTHETIC, generated for development and testing.
They are not real government cadastral data, OSM extracts, Google Open Buildings data,
or Sentinel-2 satellite imagery.

## Study area
Synthetic Ward 01 with illustrative coordinates near Kurnool, Andhra Pradesh.
This is not an official ward boundary.

## Layers prepared
1. Ward boundary: 1 GeoJSON polygon.
2. Cadastral: 100 parcel polygons and 100 attribute rows.
3. OSM-style building footprints: 120 polygons (synthetic, not OSM).
4. Google Open Buildings-style footprints: 120 polygons (synthetic, not Google data).
5. Land register: 103 anonymized synthetic records.
6. Satellite-style raster: 512x512 RGB PNG and optional 4-band GeoTIFF.
   A 4-band GeoTIFF is included. It is synthetic and is NOT Sentinel-2.

## Intentional test cases in land register
- 6 area mismatches.
- 3 survey-number mismatches.
- 3 register-only records without a matching cadastral parcel.
- Remaining records are baseline match candidates.

## Purpose
This package lets the team test Module 3 reprojection/alignment, Module 4 baseline matching,
Module 5 advanced matching, Module 6 evaluation, and Module 7 GIS viewer.

## Limitations
Do not describe these files as real datasets in a mentor review or project paper.
Replace them with authorized real source datasets before claiming real-world validation.
