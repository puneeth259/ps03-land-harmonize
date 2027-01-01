# GitHub Push – Module 2

From the existing ps03-land-harmonize repository root:

```powershell
git status
git add data/raw/cadastral data/raw/google_open_buildings data/raw/land_register data/raw/osm_buildings data/raw/sentinel2 data/metadata/module2_manifest.csv docs/data_collection
git commit -m "Add Module 2 geospatial test datasets"
git push origin main
```

Do not stage or overwrite your completed Module 1 files.
If your branch is not main, use the branch shown by `git branch --show-current`.
