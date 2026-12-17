# CityTwin – Smart City Intelligence & Urban Heat Management Platform

**CityTwin** is a smart city intelligence platform designed to help understand, visualize, and manage urban heat risks. It uses structured environmental datasets, heat-risk analysis, interactive maps, and cooling strategies to support better urban planning and decision-making.

The project aims to make urban heat information easier to understand and help identify areas where cooling interventions may be useful.

---

## Problem Statement

Urban areas are becoming increasingly vulnerable to high temperatures due to factors such as:

- Rapid urbanization and increasing concrete surfaces.
- Reduction in trees and green spaces.
- Heat absorption by roads, buildings, and other infrastructure.
- Limited access to location-based environmental insights.
- Difficulty identifying areas that may benefit from cooling interventions.

CityTwin addresses these challenges by bringing heat-risk visualization, environmental analysis, cooling simulation, and intervention planning together in one platform.

---

## Proposed Solution

CityTwin provides an interactive dashboard that allows users to explore urban heat conditions, understand area-wise risk levels, simulate cooling strategies, and plan possible interventions.

The platform follows five major steps:

**Identify → Analyse → Simulate → Recommend → Plan**

---

## Key Features

### 1. Home
Provides an introduction to CityTwin and its purpose.

### 2. Dashboard
Displays an overview of available urban heat information and key indicators.

### 3. Heat Map
Visualizes heat-related information across different locations and helps identify areas with higher heat risk.

### 4. Environmental Analysis
Provides insights into environmental conditions using the available structured datasets and visualizations.

### 5. Cooling Simulator
Allows users to explore potential cooling strategies, including:
- Tree Plantation
- Cool Roofs
- Shaded Corridors

The simulator is intended for exploring possible strategies. Its estimates should not be treated as validated real-world predictions.

### 6. Intervention Map
Allows users to mark and save proposed cooling interventions for selected locations.

Intervention records are stored using SQLite.

### 7. Recommendations
Displays heat-risk summaries, location-based information, suggested cooling actions, and possible urban planning strategies.

### 8. About Us
Provides information about the project and its objectives.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| Plotly | Interactive charts and visualizations |
| Folium | Interactive map visualization |
| SQLite | Storage of proposed interventions |
| CSV | Storage of structured sample datasets |

---

## Project Workflow

```text
       Structured CSV Datasets
                 |
                 v
          Python + Pandas
                 |
                 v
          Heat Risk Analysis
                 |
                 v
          Risk Classification
                 |
                 v
          Streamlit Dashboard
                 |
       +---------+----------+
       |         |          |
       v         v          v
    Heat Map  Environmental  Cooling
              Analysis      Simulator
       |         |          |
       +---------+----------+
                 |
                 v
           Recommendations
                 |
                 v
          Intervention Map
                 |
                 v
             SQLite
```

---

## Heat Risk Analysis

CityTwin uses a normalized heat-risk indicator based on Land Surface Temperature (LST).

The implemented formula is:

\[
RiskScore = \frac{LST - 30.9}{44.0 - 30.9} \times 100
\]

The resulting score is clipped to a range of 0–100.

The platform uses its implemented dataset and zone rules to organize locations into four risk categories:

- **Very High Risk**
- **High Risk**
- **Moderate Risk**
- **Low Risk**

This formula is a prototype indicator for comparing the available sample data. It is not a scientifically validated heat-risk prediction model.

---

## Project Structure

The project is organized around a main Streamlit application and supporting analysis, mapping, database, and data files.

```text
citytwin/
│
├── app.py
├── heat_risk.py
├── city_map.py
│
├── database/
│   └── ...
│
├── data/
│   ├── areas.csv
│   └── heat_points.csv
│
├── requirements.txt
└── README.md
```

*Note: Update this structure to match the exact folders and filenames in your final project repository.*

---

## Installation and Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or later
- Visual Studio Code (recommended)
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd citytwin
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application should open in your browser at the local Streamlit address shown in the terminal.

---

## Current Implementation

The current prototype includes:

- CSV-based environmental and heat-related sample data.
- Heat-risk analysis and risk classification.
- Interactive dashboard and visualizations.
- Heat map and environmental analysis.
- Cooling strategy exploration.
- Intervention marking and storage using SQLite.
- Location-based recommendations.

**Important:** The current prototype does not claim to use live satellite imagery, real-time IoT sensor feeds, or a fully trained machine-learning prediction model.

---

## Future Enhancements

The project can be expanded with:

1. **Satellite Data Integration:** Integrate Landsat data from sources such as USGS EarthExplorer to obtain real-world Land Surface Temperature information.
2. **Machine Learning:** Develop models for more advanced heat-risk classification and prediction.
3. **Vegetation Analysis:** Use vegetation indicators such as NDVI to study the relationship between green cover and urban heat.
4. **Real-Time Sensors:** Integrate IoT temperature and environmental sensors.
5. **Intervention Optimization:** Develop intelligent methods to identify suitable locations for cooling interventions.
6. **Advanced Analytics:** Add historical comparisons, trend analysis, and improved environmental insights.

---

## Team Contributions

| Team Member | Responsibility |
|---|---|
| Member 1 | Heat Map and Spatial Visualization |
| Member 2 | Heat Risk Analysis and Recommendations |
| Member 3 | Intervention Map and SQLite Database |
| Member 4 | Dashboard, Environmental Analysis, and Integration |

*Update the member responsibilities to reflect the final work completed by each team member.*

---

## Expected Impact

CityTwin aims to support:

- Better awareness of urban heat conditions.
- Identification of potentially high-risk areas.
- Improved understanding of environmental patterns.
- Exploration of practical cooling strategies.
- More informed urban intervention planning.

---

## Conclusion

CityTwin brings together data analysis, interactive visualization, and urban cooling strategies in a single platform.

By helping users identify heat-prone areas, explore possible solutions, and plan interventions, the project demonstrates how technology can support smarter and more sustainable cities.

**Building cooler, smarter, and more sustainable cities with CityTwin.**

---

## Authors

**CityTwin – Smart City Intelligence & Urban Heat Management Platform**

Developed as a hackathon project.


