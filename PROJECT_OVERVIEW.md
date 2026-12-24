# Project overview

## Question and scope

This project asks whether a reproducible image-derived measure of greenness can support a careful, area-level description of chronic-disease patterns across Alberta Local Geographic Areas (LGAs). The study covers 132 LGAs and uses 2023 greenness and health measures. Its intended use is exploratory research and teaching.

The project does not estimate individual exposure, establish that greenness causes health outcomes, rank communities, or support clinical, funding, or operational decisions.

## Three connected contributions

### 1. Measure greenness from imagery

The image-analysis workflow transforms each LGA polygon into the raster coordinate system and calculates the proportion of valid pixels classified as green:

`Green % = green pixels / valid pixels × 100`

It applies a pixel-centre inclusion rule and excludes GGC NoData value 3. The corrected result matched the existing Green % table to the reported precision across all 132 LGAs. The apparent pre-correction discrepancy was 2.28 percentage points MAE, with an 18.24 point maximum difference; excluding NoData removed that difference. The NDVI raster is a consistency reference, not ground truth.

### 2. Explore area-level health associations

The EDA compares Green % with age-standardized prevalence rates for diabetes, hypertension, COPD, and ischemic heart disease. It uses descriptive summaries, Pearson and Spearman associations, bootstrap intervals, a trimmed-value sensitivity check, urban-group comparisons, and spatial-dependence diagnostics.

| Outcome | Pearson r | Spearman rho |
|---|---:|---:|
| Diabetes | 0.069 | 0.172 |
| Hypertension | 0.227 | 0.358 |
| COPD | 0.376 | 0.538 |
| Ischemic heart disease | 0.355 | 0.591 |

The overall directions were positive, and trimming the most extreme 5% of Green % values preserved those directions. The urban split changed interpretation: COPD Pearson r was 0.082 in 40 urban-dominant LGAs and 0.300 in 92 other LGAs; IHD was 0.047 and 0.118, respectively. These differences make the overall patterns exploratory and context-dependent.

### 3. Communicate spatial patterns

The GIS contribution prepared five choropleth maps for Green %, diabetes, hypertension, COPD, and IHD. The original spatial package checked geometry, CRS, identifiers, joins, and output counts. The maps describe LGA-level patterns; they do not show individual health or prove causality.

## Measurement and interpretation limits

- Green % uses 230 m pixels and includes natural and agricultural green surfaces. It is not a measure of access to usable green space.
- An LGA average does not describe any one person's exposure or health.
- The raster classification, mixed pixels, and boundary scale affect the measurement. Patterns can change under different geographic units or classification rules.
- Nearby LGAs may be spatially dependent, and urban and non-urban areas differ in more than greenness.
- Bootstrap intervals and correlations do not remove ecological, confounding, or spatial limitations.

## Reproduction and included materials

The Streamlit walkthrough uses static figures and maps and can run without source data. The image-analysis and EDA scripts are included for inspection, but their source rasters, boundary layer, health workbook, and row-level tables are not included. Obtain permitted inputs from the official pages in [DATA_SOURCES.md](DATA_SOURCES.md) before rerunning the pipelines. The original QGIS project is not included because its linked spatial inputs are absent.

Browse the [image-analysis details](courses/AIDA-2154/README.md), [EDA report](courses/AIDA-2156/app-or-report/report.md), and [GIS decision brief](courses/AIDA-2362/gis-decision-brief.md) for more evidence and limitations.
