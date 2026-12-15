# 🌍 Tourism Experience Analytics

An interactive tourism analytics dashboard developed using Python, Pandas, Plotly, and Streamlit. The project explores visitor behaviour, attraction popularity, visitor ratings, travel modes, and tourism trends.

## 🎯 Project Objectives

- Analyze historical tourism transaction data.
- Identify the most frequently recorded tourist attractions.
- Explore visitor ratings and attraction categories.
- Analyze visit modes and geographical patterns.
- Identify yearly and monthly trends.
- Provide rule-based attraction recommendations.
- Enable interactive data exploration and CSV exports.

## ✨ Features

### 📊 Tourism Dashboard
- Total recorded visits
- Average attraction rating
- Number of unique attractions
- Number of countries represented

### 🏝️ Attraction Analysis
- Top 10 most visited attractions
- Highest-rated attractions with at least 50 ratings
- Attraction category analysis

### 🌎 Geographical Analysis
- Recorded visits by visitors' home country
- Recorded visits by visitors' home continent

### 📅 Tourism Trends
- Yearly recorded visit counts
- Monthly recorded visit counts
- Visitor travel-mode analysis

### 🔎 Interactive Filters
Filter the dashboard by:
- Country
- Attraction type
- Rating
- Visit mode
- Year

### 🎯 Attraction Recommendations
Ranks attractions using historical average ratings and recorded visit counts. The recommendations are rule-based and do not use a trained machine-learning model.

### 📥 Data Export
Download filtered tourism records in CSV format.

## 🛠️ Technologies Used

- Python
- Pandas
- Plotly
- Streamlit
- Jupyter Notebook
- SQL (if included in the completed project workflow)

## 📂 Project Structure

```text
Tourism_Experience_Analytics/
├── app.py
├── clean_data.py
├── merge_data.py
├── validate_cleaned_data.py
├── README.md
├── data/
│   └── cleaned/
│       ├── tourism_merged.csv
│       └── eda_results/
├── notebooks/
│   └── tourism_eda.ipynb
└── requirements.txt
```

The structure above represents the main project files. Additional raw datasets and scripts may also be present.

## 📈 Dataset Overview

The merged dataset contains 52,930 tourism transaction records and 27 columns.

Important fields include:
- `UserId`
- `VisitYear`
- `VisitMonth`
- `VisitMode_y`
- `Attraction`
- `AttractionType`
- `Rating`
- `Country`
- `Continent`

The country and continent fields describe the recorded home locations of visitors, not necessarily the locations of the attractions.

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace the placeholder with your actual repository URL.

### 2. Open the project folder

```bash
cd Tourism_Experience_Analytics
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
python -m streamlit run app.py
```

The local application will open in your browser.

## 🔬 Methodology

1. Inspect the source datasets.
2. Clean and validate the data.
3. Merge tourism transactions with visitor and attraction information.
4. Perform exploratory data analysis.
5. Build interactive visualizations.
6. Apply filters and rule-based attraction ranking.
7. Export filtered data for further analysis.

## ⚠️ Limitations

- Recommendations are based on historical ratings and recorded visit counts.
- The application does not currently train machine-learning models.
- Recorded visits represent transaction records and should not be interpreted as unique tourists.
- Historical patterns do not guarantee future visitor behaviour.

## 🔮 Future Improvements

- Rating prediction using regression.
- Visit-mode classification.
- Content-based or collaborative-filtering recommendations.
- More detailed attraction-location mapping.
- Additional model evaluation and recommendation metrics.

## 👩‍💻 Project Status

The interactive dashboard, exploratory analytics, filters, rule-based recommendations, and CSV export are implemented in the current version.

Machine-learning features remain future improvements.