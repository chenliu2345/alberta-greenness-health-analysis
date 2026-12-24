# Greenness and Chronic Disease Across Alberta LGAs

An exploratory 2023 environmental health project linking image analysis, statistical exploration, and GIS across 132 Alberta Local Geographic Areas (LGAs). Browse the project with a lightweight Streamlit walkthrough, or inspect the methods, code, maps, and results in the course contribution folders.

> **Scope:** descriptive research and teaching only. The results are area-level associations. They do not estimate individual exposure, establish causation, rank communities, or support clinical, funding, or operational decisions.

For the full project narrative, methods, key results, and limitations, start with the [project overview](PROJECT_OVERVIEW.md).

## Interactive walkthrough

```powershell
python -m pip install -r streamlit_app/requirements.txt
streamlit run streamlit_app/app.py
```

The walkthrough uses static figures and narrative summaries. Source datasets and row-level analysis tables are not included. The maps and saved evidence are available for viewing; rerunning the pipelines requires downloading the permitted source inputs listed in [DATA_SOURCES.md](DATA_SOURCES.md).

## Project contributions

| Contribution | Summary | Documentation |
|---|---|---|
| Image analysis | Validates raster-derived Green % across 132 LGAs, including NoData handling and consistency checks | [AIDA 2154](courses/AIDA-2154/README.md) |
| Exploratory analysis | Describes associations with four chronic-disease prevalence measures and checks sensitivity to alternate specifications | [AIDA 2156](courses/AIDA-2156/README.md) |
| GIS | Communicates area-level patterns through five maps and documents spatial validation and limitations | [AIDA 2362](courses/AIDA-2362/README.md) |

## Data and reuse

Raw source data are not included. See [DATA_SOURCES.md](DATA_SOURCES.md) for source pages, years, and attribution notes. The code and original project documentation are available under the [MIT License](LICENSE); third-party datasets and derived materials retain their own terms.

Green % is the share of valid 230 m raster pixels classified as green within an LGA. It is not a measure of residents' access to usable green space. Health prevalence values describe areas rather than individuals. Urban context, spatial dependence, measurement choices, and ecological interpretation limit what can be concluded.

This project began as final coursework for AIDA 2154, AIDA 2156, and AIDA 2362. It is an independent portfolio presentation, not an official product of the instructors, institutions, Alberta Health Services, Alberta Open Government, or Statistics Canada.
