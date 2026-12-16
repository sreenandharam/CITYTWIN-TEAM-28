
from pathlib import Path
from folium.plugins import HeatMap
import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

from city_map import render_intervention_map
from cooling_simulator import simulate_cooling
from heat_risk import analyze_heat_risk


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="CityTwin | Urban Heat Intelligence",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CLEAR AND SHARP TEXT STYLING
# ==================================================

st.markdown("""
<style>

/* MAIN WEBSITE TEXT */
.stApp,
[data-testid="stAppViewContainer"] {
    color: #26352B !important;
}

/* NORMAL TEXT */
.stMarkdown,
.stMarkdown p,
.stMarkdown li,
.stMarkdown span,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #26352B !important;
    opacity: 1 !important;
    filter: none !important;
}

/* HEADINGS */
h1, h2, h3, h4, h5, h6 {
    color: #174D35 !important;
    opacity: 1 !important;
    filter: none !important;
    text-shadow: none !important;
}

/* WIDGET LABELS AND TEXT */
label,
[data-testid="stWidgetLabel"],
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
.stCaption {
    color: #26352B !important;
    opacity: 1 !important;
    filter: none !important;
}

/* SIDEBAR BACKGROUND */
[data-testid="stSidebar"] {
    background-color: #143D2B !important;
    opacity: 1 !important;
    filter: none !important;
    backdrop-filter: none !important;
}

/* SIDEBAR TEXT */
[data-testid="stSidebar"] .stMarkdown,
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
    color: #FFFFFF !important;
    opacity: 1 !important;
    filter: none !important;
    text-shadow: none !important;
}

/* SIDEBAR NAVIGATION - HOME, DASHBOARD, HEAT MAP */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    opacity: 1 !important;
    filter: none !important;
    color: #FFFFFF !important;
    text-shadow: none !important;
}

/* RADIO NAVIGATION TEXT */
[data-testid="stSidebar"] [data-testid="stRadio"] label p,
[data-testid="stSidebar"] [data-testid="stRadio"] label span {
    color: #FFFFFF !important;
    opacity: 1 !important;
    filter: none !important;
    font-weight: 500 !important;
}

/* RADIO NAVIGATION CONTAINER */
[data-testid="stSidebar"] [data-testid="stRadio"],
[data-testid="stSidebar"] [data-testid="stRadio"] * {
    filter: none !important;
    text-shadow: none !important;
}

/* SIDEBAR TITLE */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* HERO SECTION */
.hero h1,
.hero p {
    color: #FFFFFF !important;
}

.hero h3 {
    color: #B9E5C7 !important;
}

/* CARDS */
.info-card h3,
.feature-card h3,
.step-card h3 {
    color: #174D35 !important;
}

.info-card p,
.feature-card p,
.step-card p {
    color: #26352B !important;
}

/* REMOVE FADED EFFECTS */
* {
    text-shadow: none;
}

/* BACKGROUND */
.stApp {
    background: #F5F8F5 !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# IMAGE URLS
# ==================================================
