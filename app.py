import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Tourism Experience Analytics",
    page_icon="🌍",
    layout="wide"
)
# CUSTOM DASHBOARD STYLING
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: #0B0B0F !important;
        color: #F5F0FF !important;
    }

    [data-testid="stAppViewContainer"] {
        background: #0B0B0F !important;
    }

    [data-testid="stSidebar"] {
        background: #17111F !important;
    }
</style>
""", unsafe_allow_html=True)
# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "data" / "cleaned" / "tourism_merged.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    # Convert columns to numeric where needed
    for col in ["VisitYear", "VisitMonth", "Rating"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Clean text columns
    for col in ["Country", "Continent", "Attraction", "AttractionType", "VisitMode_y"]:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()

    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Dataset not found. Please check data/cleaned/tourism_merged.csv")
    st.stop()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("🌍 Tourism Analytics")
st.sidebar.write("Explore tourism data interactively.")

st.sidebar.success("Dataset loaded successfully")

# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------
st.title("🌍 Tourism Experience Analytics")
st.markdown(
    "Explore visitor behaviour, attraction popularity, ratings, "
    "and tourism trends through interactive data visualizations."
)

st.divider()

# --------------------------------------------------
# INTERACTIVE FILTERS
# --------------------------------------------------
st.sidebar.header("🔎 Filter Tourism Data")

filtered_df = df.copy()

# Country filter
countries = sorted(df["Country"].dropna().unique().tolist())
selected_countries = st.sidebar.multiselect(
    "Select Country",
    countries,
    default=[]
)

if selected_countries:
    filtered_df = filtered_df[
        filtered_df["Country"].isin(selected_countries)
    ]

# Attraction type filter
attraction_types = sorted(df["AttractionType"].dropna().unique().tolist())
selected_types = st.sidebar.multiselect(
    "Select Attraction Type",
    attraction_types,
    default=[]
)

if selected_types:
    filtered_df = filtered_df[
        filtered_df["AttractionType"].isin(selected_types)
    ]
# --------------------------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------------------------
st.sidebar.divider()
st.sidebar.subheader("📥 Export Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.sidebar.download_button(
    label="Download Filtered Data (CSV)",
    data=csv_data,
    file_name="tourism_filtered_data.csv",
    mime="text/csv"
)
# Rating filter
ratings = sorted(df["Rating"].dropna().unique().tolist())
selected_ratings = st.sidebar.multiselect(
    "Select Rating",
    ratings,
    default=[]
)

if selected_ratings:
    filtered_df = filtered_df[
        filtered_df["Rating"].isin(selected_ratings)
    ]

# Visit mode filter
visit_modes = sorted(df["VisitMode_y"].dropna().unique().tolist())
selected_modes = st.sidebar.multiselect(
    "Select Visit Mode",
    visit_modes,
    default=[]
)

if selected_modes:
    filtered_df = filtered_df[
        filtered_df["VisitMode_y"].isin(selected_modes)
    ]

# Year filter
years = sorted(df["VisitYear"].dropna().unique().tolist())
selected_years = st.sidebar.multiselect(
    "Select Year",
    years,
    default=[]
)

if selected_years:
    filtered_df = filtered_df[
        filtered_df["VisitYear"].isin(selected_years)
    ]

st.sidebar.caption("Leave a filter empty to include all its values.")

st.info(
    f"Showing {len(filtered_df):,} of {len(df):,} recorded visits "
    "based on your selected filters."
)

# Use filtered data for the dashboard
df = filtered_df

# --------------------------------------------------
# ATTRACTION ANALYSIS
# --------------------------------------------------
st.header("🏝️ Attraction Analysis")

left, right = st.columns(2)

with left:
    st.subheader("Top 10 Most Visited Attractions")

    popular = (
        df.groupby("Attraction")
        .size()
        .reset_index(name="Recorded Visits")
        .sort_values("Recorded Visits", ascending=False)
        .head(10)
    )

    fig = px.bar(
        popular.sort_values("Recorded Visits"),
        x="Recorded Visits",
        y="Attraction",
        orientation="h",
        title="Attractions by Recorded Visit Count",
        labels={"Attraction": "Attraction"}
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Average Rating by Attraction")

    highest_rated = (
        df.groupby("Attraction")
        .agg(
            Average_Rating=("Rating", "mean"),
            Number_of_Ratings=("Rating", "count")
        )
        .query("Number_of_Ratings >= 50")
        .sort_values("Average_Rating", ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        highest_rated.sort_values("Average_Rating"),
        x="Average_Rating",
        y="Attraction",
        orientation="h",
        title="Top-Rated Attractions (Minimum 50 Ratings)",
        labels={"Average_Rating": "Average Rating"}
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# TOURISM CATEGORY ANALYSIS
# --------------------------------------------------
st.header("📊 Tourism Category Analysis")

left, right = st.columns(2)

with left:
    st.subheader("Visits by Attraction Type")

    type_data = (
        df.groupby("AttractionType")
        .size()
        .reset_index(name="Recorded Visits")
        .sort_values("Recorded Visits", ascending=False)
    )

    fig = px.pie(
        type_data,
        names="AttractionType",
        values="Recorded Visits",
        hole=0.4,
        title="Distribution of Recorded Visits by Attraction Type"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Visits by Visit Mode")

    mode_data = (
        df.groupby("VisitMode_y")
        .size()
        .reset_index(name="Recorded Visits")
        .sort_values("Recorded Visits", ascending=False)
    )

    fig = px.bar(
        mode_data,
        x="VisitMode_y",
        y="Recorded Visits",
        title="Visitor Travel Modes",
        labels={
            "VisitMode_y": "Visit Mode",
            "Recorded Visits": "Recorded Visits"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# GEOGRAPHICAL ANALYSIS
# --------------------------------------------------
st.header("🌎 Geographical Analysis")

left, right = st.columns(2)

with left:
    st.subheader("Top 10 Countries by Recorded Visits")

    country_data = (
        df.groupby("Country")
        .size()
        .reset_index(name="Recorded Visits")
        .sort_values("Recorded Visits", ascending=False)
        .head(10)
    )

    fig = px.bar(
        country_data.sort_values("Recorded Visits"),
        x="Recorded Visits",
        y="Country",
        orientation="h",
        title="Visitor Home Countries"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Recorded Visits by Home Continent")

    continent_data = (
        df.groupby("Continent")
        .size()
        .reset_index(name="Recorded Visits")
        .sort_values("Recorded Visits", ascending=False)
    )

    fig = px.bar(
        continent_data,
        x="Continent",
        y="Recorded Visits",
        title="Visitor Home Continents"
    )

    st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Geographical charts describe visitors' recorded home locations, "
    "not the locations of the attractions they visited."
)

# --------------------------------------------------
# TIME-BASED ANALYSIS
# --------------------------------------------------
st.header("📅 Tourism Trends")

left, right = st.columns(2)

with left:
    st.subheader("Recorded Visits by Year")

    yearly = (
        df.groupby("VisitYear")
        .size()
        .reset_index(name="Recorded Visits")
        .sort_values("VisitYear")
    )

    fig = px.line(
        yearly,
        x="VisitYear",
        y="Recorded Visits",
        markers=True,
        title="Yearly Tourism Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Recorded Visits by Month")

    monthly = (
        df.groupby("VisitMonth")
        .size()
        .reset_index(name="Recorded Visits")
        .sort_values("VisitMonth")
    )

    fig = px.bar(
        monthly,
        x="VisitMonth",
        y="Recorded Visits",
        title="Monthly Tourism Pattern"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# DATA PREVIEW
# --------------------------------------------------
with st.expander("🔍 View Dataset Preview"):
    st.write(f"Dataset shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    st.dataframe(df.head(20), use_container_width=True)

st.divider()
# --------------------------------------------------
# ATTRACTION RECOMMENDATION SYSTEM
# --------------------------------------------------
st.divider()
st.header("🎯 Explore Attraction Recommendations")

st.write(
    "Discover popular attractions using recorded visit counts "
    "and visitor ratings. These recommendations use simple ranking, "
    "not machine learning."
)

if filtered_df.empty:
    st.warning("No visits match your current filters. Please change your filters.")
else:
    available_types = sorted(
        filtered_df["AttractionType"].dropna().unique().tolist()
    )

    selected_recommendation_type = st.selectbox(
        "Choose an attraction category",
        ["All Categories"] + available_types
    )

    minimum_rating = st.slider(
        "Minimum average rating",
        min_value=1.0,
        max_value=5.0,
        value=4.0,
        step=0.5
    )

    minimum_visits = st.slider(
        "Minimum recorded visits",
        min_value=1,
        max_value=100,
        value=10,
        step=1
    )

    recommendation_data = filtered_df.copy()

    if selected_recommendation_type != "All Categories":
        recommendation_data = recommendation_data[
            recommendation_data["AttractionType"]
            == selected_recommendation_type
        ]

    recommendations = (
        recommendation_data.groupby(
            ["Attraction", "AttractionType"], dropna=False
        )
        .agg(
            Average_Rating=("Rating", "mean"),
            Recorded_Visits=("Rating", "size")
        )
        .reset_index()
    )

    recommendations = recommendations[
        (recommendations["Average_Rating"] >= minimum_rating)
        & (recommendations["Recorded_Visits"] >= minimum_visits)
    ]

    recommendations = recommendations.sort_values(
        ["Average_Rating", "Recorded_Visits"],
        ascending=[False, False]
    ).head(10)

    if recommendations.empty:
        st.info(
            "No attractions meet these conditions. "
            "Try lowering the minimum rating or visit count."
        )
    else:
        recommendations["Average_Rating"] = (
            recommendations["Average_Rating"].round(2)
        )

        st.subheader("Top Recommended Attractions")

        st.dataframe(
            recommendations.rename(
                columns={
                    "Attraction": "Attraction Name",
                    "AttractionType": "Category",
                    "Average_Rating": "Average Rating",
                    "Recorded_Visits": "Recorded Visits"
                }
            ),
            use_container_width=True,
            hide_index=True
        )

        fig = px.bar(
            recommendations.sort_values("Average_Rating"),
            x="Average_Rating",
            y="Attraction",
            orientation="h",
            color="Recorded_Visits",
            title="Recommended Attractions: Rating and Popularity",
            labels={
                "Average_Rating": "Average Rating",
                "Attraction": "Attraction",
                "Recorded_Visits": "Recorded Visits"
            }
        )

        st.plotly_chart(fig, use_container_width=True)
        # --------------------------------------------------
# PROJECT INFORMATION AND KEY INSIGHTS
# --------------------------------------------------
st.divider()

st.header("📘 About This Project")

st.markdown("""
**Tourism Experience Analytics** is a data analytics project designed
to explore tourism patterns, visitor preferences, attraction popularity,
and visitor ratings.

### 🎯 Project Objectives
- Analyze visitor behaviour and travel preferences.
- Identify popular tourist attractions and attraction categories.
- Study visitor ratings and tourism trends over time.
- Explore tourism data across visitors' home countries and continents.
- Provide rule-based attraction recommendations using historical data.

### 🛠️ Technologies Used
- **Python:** Data processing and analysis.
- **Pandas:** Data cleaning, merging, and aggregation.
- **Plotly:** Interactive data visualizations.
- **Streamlit:** Interactive dashboard development.
- **CSV:** Storage and export of processed data.

### 📊 Key Findings
- Recorded ratings are concentrated around 4 and 5.
- Nature & Wildlife Areas have the highest recorded visit count among attraction categories.
- Couples represent the largest recorded visitor travel-mode category.
- August has the highest recorded monthly visit count.
- Recorded visits vary across years, with a peak in 2016.
- Sacred Monkey Forest Sanctuary is the most frequently recorded attraction in this dataset.

### 💡 Business Value
This dashboard helps tourism analysts explore visitor preferences,
compare attraction performance, identify seasonal patterns, and
discover highly rated attractions.

### ⚙️ Methodology
The project uses data cleaning, dataset merging, exploratory data
analysis, interactive visualization, and rule-based ranking.
Machine learning models are not included in the current version.
""")

with st.expander("📂 Dataset Details"):
    st.write("**Source:** Project-provided tourism datasets.")
    st.write(f"**Total records:** {len(df):,} after applying dashboard filters.")
    st.write(f"**Dataset columns:** {len(df.columns)}")
    st.write("**Target variable available for analysis:** Rating (1–5).")
    st.write("**Analysis type:** Descriptive and exploratory data analytics.")
    st.write("**Recommendation method:** Historical ratings and recorded visit counts.")
st.caption("Tourism Experience Analytics | Interactive Data Analysis Dashboard")