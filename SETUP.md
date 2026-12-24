# Run the public showcase

The Streamlit walkthrough uses only the checked-in static maps, figures, and short project summaries. It does not download or process source data.

From the repository root:

```powershell
python -m pip install -r streamlit_app/requirements.txt
streamlit run streamlit_app/app.py
```

The image-analysis and EDA scripts are included as technical references. Running those workflows requires the original permitted input datasets listed in [DATA_SOURCES.md](DATA_SOURCES.md). The QGIS project and source geospatial layers are not included in this portfolio edition.
