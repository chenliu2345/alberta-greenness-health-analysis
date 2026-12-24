# Exploratory analysis of greenness and chronic disease

This contribution describes 2023 area-level relationships between Green % and age-standardized prevalence rates for diabetes, hypertension, COPD, and ischemic heart disease across 132 Alberta LGAs.

## Method and findings

The analysis includes descriptive summaries, Pearson and Spearman associations, bootstrap intervals, 5% trimmed sensitivity, urban-group comparisons, and spatial-dependence diagnostics. The 5% trimming analysis preserved positive directions, while the urban split weakened COPD and IHD associations in urban-dominant LGAs. These patterns are exploratory and context-dependent.

The [analysis code](analysis/.eda_scripts/run_aida2156_eda.py), [report](app-or-report/report.md), and selected static figures are included. Source datasets and row-level tables are not distributed. See [data sources](../../DATA_SOURCES.md) for obtaining the permitted inputs.

## Limits

The unit is an LGA, not an individual. These associations do not establish cause and effect or support individual-risk inference, clinical decisions, community rankings, or policy thresholds. Urban context, spatial dependence, and measurement differences limit interpretation.
