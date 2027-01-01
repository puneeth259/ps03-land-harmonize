# Module 2 Data Dictionary

All fields and geometries in this package are synthetic.

## Cadastral
- parcel_id: synthetic parcel key
- survey_no: synthetic survey number
- plot_no: synthetic plot identifier
- recorded_area_sqm: synthetic parcel area in square metres
- ward_id: synthetic ward key

## Building footprints
- building_id: synthetic building key
- building: synthetic building category (OSM-style file)
- confidence: synthetic confidence score (Google-style file)
- parcel_ref: synthetic reference to a parcel

## Land register
- record_id: synthetic register row key
- survey_no: synthetic survey number
- recorded_extent_sqm: synthetic recorded land extent
- land_type: synthetic land-use category
- owner_name: anonymized placeholder
- test_case: intended match/conflict test category
