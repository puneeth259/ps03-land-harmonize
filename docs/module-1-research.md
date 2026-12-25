
# MODULE 1: RESEARCH ON LAND-RECORD MISMATCHES AND CONFLICT TYPES

## 1. Introduction

Urban land records are maintained through multiple sources, including cadastral maps, satellite imagery and textual land registers.

Each source provides different information about land parcels. Cadastral maps represent parcel boundaries, satellite imagery provides visual information about ground conditions, and textual land registers contain parcel identifiers, recorded areas and other land-related attributes.

However, these sources may contain inconsistencies because of differences in data collection, digitization, coordinate systems, update periods and record maintenance.

The purpose of this module is to research the causes of land-record mismatches and define conflict types that can be identified during the integration of multiple geospatial data sources.

## 2. Project Objective

The main objective is to establish a research-based classification of land-record mismatches before developing an automated integration and conflict detection system.

This research focuses on:

- Understanding the causes of inconsistencies.
- Studying differences between spatial and textual information.
- Identifying possible conflicts between multiple data sources.
- Establishing conflict categories for subsequent modules.
- Maintaining traceability to original source records.

## 3. Primary Data Sources

### 3.1 Cadastral Maps

Cadastral maps represent individual land parcels and their boundaries.

Important information includes:

- Parcel boundaries.
- Parcel identification numbers.
- Parcel shapes and locations.
- Spatial relationships between adjacent parcels.

Possible problems include outdated boundaries, digitization errors, inaccurate georeferencing and incomplete spatial information.

### 3.2 Satellite Imagery

Satellite imagery provides visual information about the Earth's surface.

It can help identify:

- Buildings and constructed areas.
- Roads and other visible features.
- Changes in land cover.
- Visible differences between mapped and observed features.

Possible problems include:

- Differences in image acquisition dates.
- Cloud cover and image quality limitations.
- Spatial resolution limitations.
- Building shadows in urban areas.
- Misalignment between imagery and cadastral maps.
- Vegetation obstructing visible ground features.

Satellite imagery is useful for identifying possible discrepancies, but visible features should not automatically be treated as legally established parcel boundaries. Ground verification and authoritative survey records may be necessary.

### 3.3 Textual Land Registers

Textual land registers contain descriptive and administrative information about land parcels.

Important information includes:

- Parcel identification numbers.
- Recorded land area.
- Address or location descriptions.
- Owner references.
- Land-related attributes.

Possible problems include spelling differences, incomplete records, outdated information, duplicate entries and inconsistent parcel identifiers.

## 4. Causes of Land-Record Mismatches

### 4.1 Outdated Records

Land records may not be updated after property transactions, subdivision, inheritance or parcel merging.

### 4.2 Digitization Errors

Errors may occur while scanning, georeferencing or converting paper cadastral maps into digital GIS data.

### 4.3 Coordinate Reference System Differences

Different spatial datasets may use different coordinate reference systems, projections or datums, causing alignment problems.

### 4.4 Boundary Changes

Land parcels may be subdivided, merged or modified over time. Older maps may not represent updated parcel configurations.

### 4.5 Attribute Errors

Information such as parcel area, identification number, address or land classification may be incorrect or inconsistent.

### 4.6 Incomplete Records

Some datasets may contain missing parcel identifiers, incomplete boundaries or missing attribute values.

### 4.7 Duplicate Records

The same parcel may be represented multiple times due to repeated data entry or integration errors.

### 4.8 Naming Inconsistencies

Different spellings, abbreviations and formatting conventions may make matching parcel names and addresses difficult.

### 4.9 Satellite Imagery Limitations

Different image dates, resolution, cloud cover, shadows and vegetation can make it difficult to compare visible ground features with cadastral boundaries.

### 4.10 Georeferencing and Alignment Errors

Incorrect control points, transformation errors or inaccurate spatial alignment can cause cadastral boundaries to appear in incorrect positions.

## 5. Types of Land-Record Conflicts

### 5.1 Geometric Conflict

Occurs when the spatial boundaries or shapes of the same parcel differ between datasets.

Example: Two cadastral maps represent different boundary positions for the same parcel.

### 5.2 Area Conflict

Occurs when the recorded land area differs between spatial and textual records.

Example: A cadastral map shows 500 square metres, while the textual register records 550 square metres.

### 5.3 Identifier Conflict

Occurs when different parcel identification numbers are associated with records that may represent the same parcel.

Example: A map contains parcel ID P101, while the register contains P110.

### 5.4 Attribute Conflict

Occurs when non-spatial information associated with a parcel differs between sources.

Example: Two sources contain different land-use classifications for the same parcel.

### 5.5 Temporal Conflict

Occurs when datasets represent information from different dates or update periods.

Example: A land register reflects a recent subdivision, but an older cadastral map still shows the original parcel.

### 5.6 Missing-Data Conflict

Occurs when important information required for parcel identification or comparison is unavailable.

Example: A parcel record has no recorded area or parcel identification number.

### 5.7 Duplicate Conflict

Occurs when the same parcel or record appears multiple times in a dataset.

Example: Two records contain the same parcel identifier and refer to the same land parcel.

### 5.8 Coordinate-System Conflict

Occurs when spatial datasets use incompatible or incorrectly interpreted coordinate reference systems.

Example: Two spatial layers do not align because their coordinate reference information is inconsistent.

### 5.9 Topological Conflict

Occurs when parcel geometries violate expected spatial relationships.

Example: Two adjacent parcel polygons contain an unintended overlap or gap.

## 6. Relationship Between Data Sources and Conflicts

| Data source | Possible mismatch |
|---|---|
| Cadastral maps | Boundary differences and topology errors |
| Satellite imagery | Image-date differences and visible-feature misalignment |
| Textual land registers | Missing attributes and identifier differences |
| Cadastral maps and registers | Area and parcel ID conflicts |
| Cadastral maps and satellite imagery | Spatial alignment and visible-feature discrepancies |

## 7. Disaster Management Relevance

The project theme is Disaster Management.

Consistent geospatial land information can support disaster-related planning and recovery activities.

Examples include:

1. Identifying affected land parcels using spatial information.
2. Supporting the mapping of buildings and properties in affected areas.
3. Comparing land information before and after a disaster.
4. Supporting recovery planning through consistent parcel information.
5. Helping identify discrepancies in land records used during recovery-related assessments.

Accurate land information can support planning, but this project does not independently establish legal ownership or determine compensation eligibility.

## 8. Source Traceability

Every record used during integration should retain information about its original source.

Important traceability fields include:

- Source dataset name.
- Original parcel identifier.
- Source record identifier.
- Data acquisition or update date.
- Original attribute values.
- Original coordinate reference system.
- Processing or transformation history.

Every proposed merge or conflict resolution should retain links to the original source records.

The system should flag discrepancies for investigation instead of automatically treating one source as legally correct.

## 9. Proposed Conflict Classification

The proposed system classifies mismatches into:

- Geometric conflicts.
- Area conflicts.
- Identifier conflicts.
- Attribute conflicts.
- Temporal conflicts.
- Missing-data conflicts.
- Duplicate conflicts.
- Coordinate-system conflicts.
- Topological conflicts.

This classification provides a foundation for designing the conflict detection and record matching components in subsequent modules.

## 10. Importance of Module 1

This module is important because:

1. It establishes an understanding of land-record inconsistencies.
2. It identifies the major causes of mismatches.
3. It defines different conflict categories.
4. It explains the relationship between spatial and textual data.
5. It establishes the importance of source traceability.
6. It provides a research foundation for subsequent data collection and integration.
7. It connects consistent land information with disaster-management applications.

## 11. Conclusion

Module 1 researches the causes of land-record mismatches and defines a classification of conflicts that may occur during the integration of cadastral maps, satellite imagery and textual land registers.

The research identifies nine major conflict types and explains the importance of source traceability, spatial consistency and data quality.

These findings will serve as the foundation for data collection, preprocessing, parcel boundary extraction, record matching and conflict detection in the subsequent modules.

## 12. References

1. Department of Land Resources, Government of India. Revised Guidelines on Implementation of the Scheme on Computerisation of Land Records and related DILRMP guidelines.

2. Department of Land Resources, Government of India. Guidelines for digitization, georeferencing and integration of cadastral maps with textual land records.

3. INSPIRE. Data Specification on Cadastral Parcels.

4. International Association of Assessing Officers (IAAO). Standard on Digital Cadastral Maps and Parcel Identifiers, 2015.

5. PRS Legislative Research. Land Records and Titles in India.

6. Survey of India. Guidelines for acquiring and producing geospatial data and geospatial data services.

Note: This document is a research and classification deliverable. Actual data collection, model development, automated conflict detection and validation are reserved for subsequent modules.