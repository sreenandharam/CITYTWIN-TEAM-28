
from pathlib import Path

import streamlit as st
import pandas as pd
import folium
import plotly.express as px
import plotly.graph_objects as go

from streamlit_folium import st_folium
from folium.plugins import HeatMap

from city_map import render_intervention_map
from cooling_simulator import simulate_cooling
from heat_risk import analyze_heat_risk


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="CityTwin | Urban Heat Intelligence",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# CITYTWIN LIGHT GREEN THEME
# ==========================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #EAF5E9;
    color: #244B32;
}

[data-testid="stAppViewContainer"] {
    background-color: #EAF5E9;
}

/* MAIN TEXT */
.stMarkdown p,
.stMarkdown li,
.stMarkdown span {
    color: #244B32;
    opacity: 1;
}

/* HEADINGS */
h1, h2, h3, h4, h5, h6 {
    color: #245C3A !important;
    opacity: 1 !important;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #245C3A !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] .stMarkdown {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* SIDEBAR RADIO */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #FFFFFF !important;
}

/* CARDS */
.info-card,
.feature-card,
.step-card,
.platform-card {
    background-color: #D5EAD2;
    border: 1px solid #B8DDB5;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.info-card h3,
.feature-card h3,
.step-card h3,
.platform-card h3 {
    color: #245C3A !important;
}

.info-card p,
.feature-card p,
.step-card p,
.platform-card p {
    color: #244B32 !important;
}

/* HERO */
.hero {
    background: linear-gradient(120deg, #245C3A, #4B9560);
    border-radius: 18px;
    padding: 35px;
    margin-bottom: 25px;
}

.hero h1,
.hero h2,
.hero p {
    color: #FFFFFF !important;
}

/* METRICS */
[data-testid="stMetric"] {
    background-color: #D5EAD2 !important;
    border: 1px solid #B8DDB5 !important;
    border-radius: 12px !important;
    padding: 16px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricDelta"] {
    color: #245C3A !important;
    opacity: 1 !important;
}

/* CHART BACKGROUNDS */
[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"] {
    background-color: #EAF5E9 !important;
    border-radius: 12px;
}

/* TABLES */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background-color: #D5EAD2 !important;
}

/* INPUTS */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #244B32 !important;
    border: 1px solid #A8CDA5 !important;
}

/* SELECT BOX */
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #244B32 !important;
}

/* BUTTONS */
.stButton button {
    background-color: #367A4B !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 8px 18px !important;
}

.stButton button p {
    color: #FFFFFF !important;
}

/* SLIDERS */
.stSlider [data-baseweb="slider"] {
    color: #367A4B !important;
}

/* BOTTOM BANNER */
.bottom-banner {
    background-color: #245C3A;
    color: #FFFFFF;
    padding: 24px;
    border-radius: 14px;
}

.bottom-banner * {
    color: #FFFFFF !important;
}

/* DIVIDERS */
hr {
    border-color: #B8DDB5 !important;
}

/* EXPANDERS */
[data-testid="stExpander"] {
    background-color: #D5EAD2;
    border: 1px solid #B8DDB5;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# CONSTANTS AND HELPERS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "heat_points.csv"

GREEN = "#367A4B"
LIGHT_GREEN = "#79B982"
DARK_GREEN = "#245C3A"
PALE_GREEN = "#EAF5E9"
SAGE_GREEN = "#B8DDB5"


def style_chart(fig, title=None):
    """Apply the CityTwin light green theme to Plotly charts."""

    fig.update_layout(
        template="plotly_white",
        title=title,
        paper_bgcolor=PALE_GREEN,
        plot_bgcolor=PALE_GREEN,
        font=dict(
            color=DARK_GREEN,
            size=13
        ),
        title_font=dict(
            color=DARK_GREEN,
            size=19
        ),
        legend=dict(
            font=dict(color=DARK_GREEN)
        ),
        margin=dict(l=25, r=25, t=55, b=35),
        xaxis=dict(
            title_font=dict(color=DARK_GREEN),
            tickfont=dict(color=DARK_GREEN),
            gridcolor="#D5EAD2",
            zerolinecolor="#B8DDB5"
        ),
        yaxis=dict(
            title_font=dict(color=DARK_GREEN),
            tickfont=dict(color=DARK_GREEN),
            gridcolor="#D5EAD2",
            zerolinecolor="#B8DDB5"
        )
    )

    return fig


def show_card(title, description):
    st.markdown(
        f"""
        <div class="info-card">
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def load_heat_data():
    if not DATA_FILE.exists():
        return None

    try:
        df = pd.read_csv(DATA_FILE)

        required = ["latitude", "longitude", "lst_c", "zone"]

        if not all(column in df.columns for column in required):
            st.error(
                "heat_points.csv must contain: "
                "latitude, longitude, lst_c and zone."
            )
            return None

        for column in ["latitude", "longitude", "lst_c"]:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

        df = df.dropna(
            subset=["latitude", "longitude", "lst_c"]
        )

        return df

    except Exception as error:
        st.error(f"Could not load heat_points.csv: {error}")
        return None


def show_dataframe_download(df, filename="citytwin_data.csv"):
    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download CSV",
        data=csv,
        file_name=filename,
        mime="text/csv"
    )


def show_risk_analysis():
    try:
        result = analyze_heat_risk()

        st.subheader("Heat Risk Analysis")

        if isinstance(result, pd.DataFrame):
            st.dataframe(result, use_container_width=True)

        elif isinstance(result, dict):
            st.json(result)

        elif result is not None:
            st.write(result)

        else:
            st.info("No risk analysis results available.")

    except Exception as error:
        st.warning(f"Risk analysis could not be displayed: {error}")


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

st.sidebar.markdown("""
<div style="text-align:center; padding:15px 5px;">
    <h1 style="color:white;">🌿 CityTwin</h1>
    <p style="color:white;">Urban Heat Intelligence</p>
</div>
""", unsafe_allow_html=True)

pages = [
    "Home",
    "Dashboard",
    "Heat Map",
    "Environmental Analysis",
    "Cooling Simulator",
    "Intervention Map",
    "Recommendations",
    "About Us"
]

selected_page = st.sidebar.radio(
    "NAVIGATION",
    pages
)

st.sidebar.markdown("---")

st.sidebar.markdown("""
<p style="font-size:12px; text-align:center;">
    Building cooler and greener cities.
</p>
""", unsafe_allow_html=True)


# ==========================================================
# HOME PAGE
# ==========================================================

if selected_page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🌿 CityTwin</h1>
        <h2>Urban Heat Intelligence Platform</h2>
        <p>
        Understanding urban heat through environmental data,
        interactive maps and sustainable cooling solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Making Cities Cooler and Smarter")

    st.write("""
    CityTwin is an urban heat intelligence platform designed
    to identify heat-prone areas, understand environmental
    conditions and explore sustainable cooling interventions.
    """)

    col1, col2 = st.columns(2)

    with col1:
        show_card(
            "🌡️ Heat Monitoring",
            "Identify urban heat zones using land surface temperature data."
        )

        show_card(
            "🌳 Environmental Analysis",
            "Understand environmental conditions and their relationship with urban heat."
        )

    with col2:
        show_card(
            "🗺️ Interactive Mapping",
            "Explore heat distribution and identify areas that need attention."
        )

        show_card(
            "🌱 Cooling Solutions",
            "Explore green cover, treated roofs and cooling corridors."
        )

    st.markdown("---")

    st.subheader("Explore CityTwin")

    if st.button("Open Dashboard", use_container_width=True):
        st.info("Select Dashboard from the sidebar to continue.")


# ==========================================================
# DASHBOARD PAGE
# ==========================================================

elif selected_page == "Dashboard":

    st.title("📊 CityTwin Dashboard")

    st.write(
        "An overview of urban heat conditions and environmental data."
    )

    df = load_heat_data()

    if df is not None and not df.empty:

        total_points = len(df)
        average_temp = df["lst_c"].mean()
        maximum_temp = df["lst_c"].max()
        minimum_temp = df["lst_c"].min()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Locations", total_points)
        col2.metric("Average Temperature", f"{average_temp:.2f} °C")
        col3.metric("Highest Temperature", f"{maximum_temp:.2f} °C")
        col4.metric("Lowest Temperature", f"{minimum_temp:.2f} °C")

        st.markdown("---")

        left, right = st.columns(2)

        with left:
            st.subheader("Temperature Distribution")

            fig = px.histogram(
                df,
                x="lst_c",
                nbins=15,
                color_discrete_sequence=[LIGHT_GREEN]
            )

            fig.update_traces(
                marker_line_color=GREEN,
                marker_line_width=1
            )

            st.plotly_chart(
                style_chart(fig, "Temperature Distribution"),
                use_container_width=True
            )

        with right:
            st.subheader("Temperature by Zone")

            zone_data = (
                df.groupby("zone", as_index=False)["lst_c"]
                .mean()
                .sort_values("lst_c", ascending=False)
            )

            fig = px.bar(
                zone_data,
                x="zone",
                y="lst_c",
                color="lst_c",
                color_continuous_scale=[
                    "#D5EAD2",
                    "#79B982",
                    "#367A4B"
                ]
            )

            st.plotly_chart(
                style_chart(fig, "Average Temperature by Zone"),
                use_container_width=True
            )

        st.subheader("Dataset Overview")
        show_dataframe_download(df)

    else:
        st.warning(
            "No heat data found. Please check that heat_points.csv "
            "is present in the project folder."
        )


# ==========================================================
# HEAT MAP PAGE
# ==========================================================

elif selected_page == "Heat Map":

    st.title("🌡️ Urban Heat Map")

    st.write(
        "Explore the geographical distribution of land surface temperatures."
    )

    df = load_heat_data()

    if df is not None and not df.empty:

        zones = sorted(df["zone"].dropna().astype(str).unique())

        selected_zones = st.multiselect(
            "Select zones",
            zones,
            default=zones
        )

        filtered_df = df[
            df["zone"].astype(str).isin(selected_zones)
        ]

        if filtered_df.empty:
            st.warning("No locations available for the selected zones.")

        else:

            col1, col2, col3 = st.columns(3)

            col1.metric("Locations", len(filtered_df))
            col2.metric(
                "Average Temperature",
                f"{filtered_df['lst_c'].mean():.2f} °C"
            )
            col3.metric(
                "Maximum Temperature",
                f"{filtered_df['lst_c'].max():.2f} °C"
            )

            center_lat = filtered_df["latitude"].mean()
            center_lon = filtered_df["longitude"].mean()

            heat_map = folium.Map(
                location=[center_lat, center_lon],
                zoom_start=12,
                tiles="CartoDB positron"
            )

            heat_values = filtered_df[
                ["latitude", "longitude", "lst_c"]
            ].values.tolist()

            HeatMap(
                heat_values,
                radius=20,
                blur=15,
                min_opacity=0.35
            ).add_to(heat_map)

            for _, row in filtered_df.iterrows():

                folium.CircleMarker(
                    location=[
                        row["latitude"],
                        row["longitude"]
                    ],
                    radius=5,
                    popup=(
                        f"Zone: {row['zone']}<br>"
                        f"Temperature: {row['lst_c']} °C"
                    ),
                    color="#367A4B",
                    fill=True,
                    fill_color="#79B982",
                    fill_opacity=0.8
                ).add_to(heat_map)

            st.subheader("Interactive Heat Distribution")

            st_folium(
                heat_map,
                width=None,
                height=550,
                use_container_width=True
            )

            st.markdown("---")

            st.subheader("Temperature by Zone")

            zone_data = (
                filtered_df.groupby("zone", as_index=False)["lst_c"]
                .mean()
                .sort_values("lst_c", ascending=False)
            )

            fig = px.bar(
                zone_data,
                x="zone",
                y="lst_c",
                color="lst_c",
                color_continuous_scale=[
                    "#D5EAD2",
                    "#79B982",
                    "#367A4B"
                ],
                text_auto=".2f"
            )

            st.plotly_chart(
                style_chart(fig, "Average Temperature by Zone"),
                use_container_width=True
            )

            st.subheader("Heat Data")
            show_dataframe_download(filtered_df)

    else:
        st.warning("Heat data is not available.")


# ==========================================================
# ENVIRONMENTAL ANALYSIS PAGE
# ==========================================================

elif selected_page == "Environmental Analysis":

    st.title("🌳 Environmental Analysis")

    st.write("""
    Analyse urban heat conditions and understand the
    environmental information available in CityTwin.
    """)

    df = load_heat_data()

    if df is not None and not df.empty:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Temperature",
            f"{df['lst_c'].mean():.2f} °C"
        )

        col2.metric(
            "Maximum Temperature",
            f"{df['lst_c'].max():.2f} °C"
        )

        col3.metric(
            "Minimum Temperature",
            f"{df['lst_c'].min():.2f} °C"
        )

        st.markdown("---")

        st.subheader("Environmental Temperature Analysis")

        fig = px.box(
            df,
            x="zone",
            y="lst_c",
            color="zone",
            color_discrete_sequence=[
                "#79B982",
                "#367A4B",
                "#A8CDA5",
                "#B8DDB5",
                "#4B9560"
            ]
        )

        st.plotly_chart(
            style_chart(fig, "Temperature Variation Across Zones"),
            use_container_width=True
        )

        st.subheader("Temperature Distribution")

        fig = px.histogram(
            df,
            x="lst_c",
            color_discrete_sequence=["#79B982"],
            nbins=15
        )

        fig.update_traces(
            marker_line_color=GREEN,
            marker_line_width=1
        )

        st.plotly_chart(
            style_chart(fig, "Land Surface Temperature Distribution"),
            use_container_width=True
        )

        st.markdown("---")

    show_risk_analysis()


# ==========================================================
# COOLING SIMULATOR PAGE
# ==========================================================

elif selected_page == "Cooling Simulator":

    st.title("🌱 Urban Cooling Simulator")

    st.write("""
    Explore how different sustainable interventions can
    contribute to reducing urban heat.
    """)

    col1, col2 = st.columns(2)

    with col1:
        green_cover = st.slider(
            "Increase in Green Cover (%)",
            min_value=0,
            max_value=100,
            value=30
        )

        treated_roofs = st.slider(
            "Treated Roofs (%)",
            min_value=0,
            max_value=100,
            value=30
        )

    with col2:
        corridors = st.slider(
            "Cooling Corridors (%)",
            min_value=0,
            max_value=100,
            value=30
        )

    st.markdown("---")

    if st.button("Run Cooling Simulation", use_container_width=True):

        try:
            result = simulate_cooling(
                green_cover,
                treated_roofs,
                corridors
            )

            st.subheader("Simulation Results")

            if isinstance(result, dict):
                for key, value in result.items():
                    st.write(f"**{key.replace('_', ' ').title()}:** {value}")

            elif isinstance(result, pd.DataFrame):
                st.dataframe(result, use_container_width=True)

            elif result is not None:
                st.write(result)

            else:
                st.info("The simulation did not return a result.")

        except Exception as error:
            st.error(
                f"Simulation error: {error}. "
                "Please check the parameters expected by simulate_cooling()."
            )

    st.markdown("---")

    st.subheader("Selected Intervention Levels")

    intervention_df = pd.DataFrame({
        "Intervention": [
            "Green Cover",
            "Treated Roofs",
            "Cooling Corridors"
        ],
        "Selected Percentage": [
            green_cover,
            treated_roofs,
            corridors
        ]
    })

    fig = px.bar(
        intervention_df,
        x="Intervention",
        y="Selected Percentage",
        color="Intervention",
        color_discrete_sequence=[
            "#367A4B",
            "#79B982",
            "#B8DDB5"
        ],
        range_y=[0, 100],
        text_auto=True
    )

    st.plotly_chart(
        style_chart(fig, "Intervention Levels"),
        use_container_width=True
    )


# ==========================================================
# INTERVENTION MAP PAGE
# ==========================================================

elif selected_page == "Intervention Map":

    st.title("🗺️ Cooling Intervention Map")

    st.write("""
    Explore potential locations for sustainable urban
    cooling interventions.
    """)

    try:
        render_intervention_map()

    except Exception as error:
        st.error(f"Unable to render intervention map: {error}")


# ==========================================================
# RECOMMENDATIONS PAGE
# ==========================================================

elif selected_page == "Recommendations":

    st.title("🌿 Urban Cooling Recommendations")

    st.write("""
    Sustainable strategies that can help reduce urban heat
    and improve environmental conditions.
    """)

    col1, col2 = st.columns(2)

    with col1:
        show_card(
            "🌳 Increase Green Cover",
            "Planting trees and creating green spaces can provide shade "
            "and help reduce heat in urban areas."
        )

        show_card(
            "🏢 Cool Roofs",
            "Using reflective roofing materials can reduce the amount "
            "of heat absorbed by buildings."
        )

    with col2:
        show_card(
            "🌱 Urban Green Spaces",
            "Parks and vegetation can improve the local environment "
            "and provide cooler public spaces."
        )

        show_card(
            "🚶 Cooling Corridors",
            "Green pathways and connected vegetation can support "
            "more comfortable outdoor environments."
        )

    st.markdown("---")

    st.subheader("Priority Areas")

    df = load_heat_data()

    if df is not None and not df.empty:

        priority = (
            df.groupby("zone", as_index=False)
            .agg(
                Average_Temperature=("lst_c", "mean"),
                Maximum_Temperature=("lst_c", "max"),
                Number_of_Locations=("lst_c", "count")
            )
            .sort_values(
                "Average_Temperature",
                ascending=False
            )
        )

        fig = px.bar(
            priority,
            x="zone",
            y="Average_Temperature",
            color="Average_Temperature",
            color_continuous_scale=[
                "#D5EAD2",
                "#79B982",
                "#367A4B"
            ],
            text_auto=".2f"
        )

        st.plotly_chart(
            style_chart(fig, "Zones Ranked by Average Temperature"),
            use_container_width=True
        )

        st.subheader("Priority Zone Data")
        show_dataframe_download(priority)

    st.markdown("---")

    show_risk_analysis()

    st.markdown("""
    <div class="bottom-banner">
        <h3>Building Cooler Cities Together 🌍</h3>
        <p>
        Data-driven planning and sustainable interventions
        can support healthier urban environments.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================================
# ABOUT US PAGE
# ==========================================================

elif selected_page == "About Us":

    st.title("🌿 About CityTwin")

    st.write("""
    CityTwin is an Urban Heat Intelligence Platform developed
    to explore urban temperature patterns and sustainable
    cooling strategies through data and interactive visualisation.
    """)

    st.markdown("---")

    st.subheader("Our Objectives")

    col1, col2 = st.columns(2)

    with col1:
        show_card(
            "🌡️ Identify Heat Zones",
            "Understand temperature variations across different urban locations."
        )

        show_card(
            "📊 Analyse Data",
            "Present environmental information through charts and interactive dashboards."
        )

    with col2:
        show_card(
            "🗺️ Visualise Locations",
            "Use geographical maps to explore heat distribution."
        )

        show_card(
            "🌳 Explore Solutions",
            "Study sustainable interventions for urban cooling."
        )

    st.markdown("---")

    st.subheader("Technology Stack")

    tech1, tech2, tech3, tech4 = st.columns(4)

    tech1.metric("Frontend", "Streamlit")
    tech2.metric("Data Analysis", "Pandas")
    tech3.metric("Visualisation", "Plotly")
    tech4.metric("Mapping", "Folium")

    st.markdown("---")

    st.markdown("""
    <div class="bottom-banner">
        <h3>CityTwin</h3>
        <p>Urban Heat Intelligence Platform</p>
        <p>Building a greener and cooler urban future.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    background-color:#D5EAD2;
    padding:15px;
    border-radius:12px;
">
    <p style="color:#245C3A; margin:0;">
        🌿 CityTwin | Urban Heat Intelligence Platform
    </p>
</div>
""", unsafe_allow_html=True)
