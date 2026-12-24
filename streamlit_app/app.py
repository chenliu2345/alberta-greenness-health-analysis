from pathlib import Path

import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
COURSES = ROOT / "courses"
ASSETS = Path(__file__).resolve().parent / "assets"

st.set_page_config(
    page_title="Alberta Greenness and Health",
    page_icon="🌿",
    layout="wide",
)


def metric_row(items: list[tuple[str, str, str]]) -> None:
    columns = st.columns(len(items))
    for column, (label, value, help_text) in zip(columns, items):
        column.metric(label, value, help=help_text)


def evidence_download(relative_path: str, label: str) -> None:
    path = ROOT / relative_path
    if path.exists():
        st.download_button(
            f"Download {label}",
            data=path.read_bytes(),
            file_name=path.name,
            mime="text/markdown",
            key=f"download-{relative_path}",
        )


def overview() -> None:
    st.title("Greenness and Chronic Disease Across Alberta")
    st.subheader("An exploratory study across 132 local geographic areas")
    st.write(
        "This project connects image analysis, exploratory statistics, and GIS "
        "to describe 2023 area-level patterns across Alberta."
    )
    metric_row(
        [
            ("Spatial units", "132 LGAs", "Official Alberta local geographic areas"),
            ("Study period", "2023", "Greenness and health measures"),
            ("Contributions", "3", "Image analysis, EDA, and GIS"),
            ("Use", "Descriptive", "Research and teaching only"),
        ]
    )
    st.divider()
    st.header("Project question")
    st.info(
        "Can a reproducible image-derived greenness measure support a careful, "
        "area-level description of chronic-disease patterns across Alberta LGAs?"
    )
    st.warning(
        "These results do not estimate individual exposure, establish causation, "
        "rank communities, or support clinical or operational decisions."
    )
    st.header("From pixels to maps")
    cols = st.columns(3)
    for col, number, title, detail in zip(
        cols,
        ("01", "02", "03"),
        ("Measure", "Explore", "Map"),
        (
            "Validate raster-derived Green % and inspect failure cases.",
            "Describe associations and test alternate specifications.",
            "Communicate area-level patterns with GIS maps and checks.",
        ),
    ):
        with col:
            st.markdown(f"### {number} · {title}")
            st.write(detail)
    evidence_download("PROJECT_OVERVIEW.md", "full project overview")


def image_analysis() -> None:
    st.title("Image analysis · Checking the Green % measure")
    st.write(
        "A deterministic image-analysis workflow calculates the proportion of "
        "valid GGC class-2 pixels inside each LGA. It does not train a predictive model."
    )
    metric_row(
        [
            ("LGAs checked", "132", "One record per official LGA"),
            ("Corrected MAE", "0.00 pp", "Versus the existing Green % table"),
            ("Maximum difference", "0.00 pp", "After NoData value 3 was excluded"),
        ]
    )
    st.markdown(
        "**Green % = green pixels / valid pixels × 100.** The workflow transforms "
        "LGA polygons to the raster CRS, applies a pixel-centre inclusion rule, "
        "and excludes NoData. The correction resolved the apparent discrepancy "
        "across all 132 LGAs."
    )
    st.markdown(
        "| Run | Mean absolute difference | Maximum absolute difference |\n"
        "|---|---:|---:|\n"
        "| Before NoData correction | 2.28 percentage points | 18.24 percentage points |\n"
        "| After NoData correction | 0.00 percentage points | 0.00 percentage points |"
    )
    st.success(
        "The NDVI comparison is a consistency check, not ground truth. "
        "Large rank disagreements still need contextual review."
    )
    st.subheader("What the measure does and does not represent")
    st.write(
        "The 230 m classification includes natural and agricultural green "
        "surfaces. It does not measure access to usable green space or individual exposure."
    )
    evidence_download(
        "courses/AIDA-2154/validation-and-failure-analysis.md",
        "image validation notes",
    )


def exploratory_analysis() -> None:
    st.title("Exploratory analysis · Associations and sensitivity")
    st.write(
        "The EDA describes 2023 relationships between Green % and age-standardized "
        "prevalence rates for diabetes, hypertension, COPD, and ischemic heart disease."
    )
    metric_row(
        [
            ("LGAs", "132", "Area-level observations"),
            ("Outcomes", "4", "Diabetes, hypertension, COPD, and IHD"),
            ("Urban split", "40 / 92", "Urban-dominant / other LGAs"),
        ]
    )
    st.subheader("Full-sample association summary")
    st.markdown(
        "| Outcome | Pearson r | Spearman rho |\n"
        "|---|---:|---:|\n"
        "| Diabetes | 0.069 | 0.172 |\n"
        "| Hypertension | 0.227 | 0.358 |\n"
        "| COPD | 0.376 | 0.538 |\n"
        "| Ischemic heart disease | 0.355 | 0.591 |"
    )
    st.image(
        ASSETS.parent.parent / "courses/AIDA-2156/output/eda_green_by_urban_classification.png",
        caption="Green % by urban classification",
        use_container_width=True,
    )
    st.markdown(
        "The full-sample correlations were positive for all four outcomes. "
        "The 5% trimming sensitivity preserved the positive direction. The urban "
        "split changed interpretation: COPD and IHD associations were much weaker "
        "in the urban-dominant subset. These are exploratory signals, not causal findings."
    )
    scatter = ROOT / "courses/AIDA-2156/output/eda_green_disease_scatterplots.png"
    if scatter.exists():
        st.image(scatter, caption="Green % and four health outcomes", use_container_width=True)
    st.caption(
        "Bootstrap intervals resample LGA records and should not be treated as "
        "causal population confidence intervals. Spatial dependence and urban "
        "context also limit interpretation."
    )
    evidence_download("courses/AIDA-2156/app-or-report/report.md", "EDA report")


def maps() -> None:
    st.title("GIS · Area-level maps")
    st.write(
        "The GIS contribution documents geometry, CRS, identifier, join, and "
        "output checks. These choropleths show area-level patterns only."
    )
    options = {
        "Green percentage": "green-percentage-map.png",
        "Diabetes prevalence": "diabetes-map.png",
        "Hypertension prevalence": "hypertension-map.png",
        "COPD prevalence": "copd-map.png",
        "IHD prevalence": "ihd-map.png",
    }
    selected = st.selectbox("Choose a map", list(options))
    st.image(ASSETS / options[selected], caption=f"{selected} · 2023 Alberta LGAs", use_container_width=True)
    st.warning(
        "Maps do not show individual health, prove causation, or justify "
        "community ranking. Green % is not a measure of usable green-space access."
    )
    evidence_download("courses/AIDA-2362/gis-decision-brief.md", "GIS decision brief")


def project_documents() -> None:
    st.title("Project documents")
    st.write(
        "Read the full project narrative, analysis plans, validation notes, "
        "source information, and interpretation limits. The original source datasets are not included."
    )
    documents = {
        "Full project overview": "PROJECT_OVERVIEW.md",
        "Data sources and attribution": "DATA_SOURCES.md",
        "Image-analysis plan": "courses/AIDA-2154/analysis-plan.md",
        "Image validation and failure analysis": "courses/AIDA-2154/validation-and-failure-analysis.md",
        "Image model and data card": "courses/AIDA-2154/model-and-data-card.md",
        "EDA report": "courses/AIDA-2156/app-or-report/report.md",
        "EDA limitations and next evidence": "courses/AIDA-2156/limitations-and-next-evidence.md",
        "GIS decision brief": "courses/AIDA-2362/gis-decision-brief.md",
        "Accessibility notes": "courses/AIDA-2156/app-or-report/accessibility-notes.md",
    }
    label = st.selectbox("Choose a document", list(documents))
    relative_path = documents[label]
    document = ROOT / relative_path
    st.divider()
    st.markdown(document.read_text(encoding="utf-8"))
    evidence_download(relative_path, label.lower())


pages = {
    "Overview": overview,
    "Image analysis": image_analysis,
    "Exploratory analysis": exploratory_analysis,
    "GIS maps": maps,
    "Project documents": project_documents,
}
selection = st.sidebar.radio("Explore the project", list(pages))
pages[selection]()
st.sidebar.caption("Public portfolio edition · Source datasets are not included.")
