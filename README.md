# Road Safety & Traffic Accident Analysis in India

This project performs a full end-to-end data analysis of state-wise road accident statistics in India.  
It includes data cleaning, feature engineering, visualization, geospatial analysis, and an interactive dashboard.

---

## Project Structure

```
Road_Safety_India/
│── data/
│   ├── raw/
│   ├── cleaned/
│   └── geo/
│── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_EDA.ipynb
│   ├── 04_visualizations.ipynb
│   ├── 05_geospatial_heatmap.ipynb
│── visuals/
│── dashboard/
│   └── app.py
│── report/
│   ├── Road_Safety_Full_Project_Report.pdf
│   
│── README.md
```

---

## Project Goals

- Identify accident-prone states  
- Compute fatality & severity indicators  
- Detect accident hotspots using maps  
- Build an interactive analytical dashboard  
- Present insights via reports & visuals  

---

## Dataset

Contains state-wise data for:

- Road accident cases
- Injuries
- Deaths
- Railway accidents
- Railway crossing accidents

Processed files:

- `state_wise_accidents_india_cleaned.csv`
- `accidents_statewise_featured.csv`

---

## Data Cleaning

Performed in `01_data_cleaning.ipynb`:

- Renamed inconsistent columns
- Converted numeric columns
- Removed null and invalid values
- Standardized state names
- Saved clean dataset

---

## Feature Engineering

Created in `02_feature_engineering.ipynb`:

- Fatality Rate (%)
- Injury Rate (%)
- Road Severity Index
- Fatalities per 100 Cases
- Accident Share %
- Ranking indicators
- High-Risk Flag

---

## Exploratory Data Analysis (EDA)

Performed in `03_EDA.ipynb`:

- Correlation heatmap
- Distribution analysis
- State-wise accident comparisons
- Fatality patterns
- Road vs Rail accident comparisons

---

## Visualizations

All charts saved inside `visuals/`.

Includes:

- Top accident states
- Top fatality states
- Severity distribution
- Cases vs Deaths scatter
- Stacked bar charts
- Trend visuals

---

## Geospatial Mapping

Notebook: `05_geospatial_heatmap.ipynb`

Maps built using:

- **Folium**
- **GeoJSON** (India states)
- **HeatMap**
- **Choropleth**
- **Bubble markers**

Outputs saved in:

```
visuals/interactive/
```

---

## Dashboard (Streamlit)

File: `dashboard/app.py`

Features:

- KPIs (Total cases, deaths, avg fatality)
- State filters
- Top-15 accident states
- Cases vs Fatality scatterplot
- Integrated interactive accident map

Run:

```
cd dashboard
streamlit run app.py
```

---

## Key Insights

- Uttar Pradesh, Tamil Nadu, Maharashtra → highest number of road accidents  
- North-East states → lower accidents but very **high fatality rates**  
- Railway crossing accidents concentrated in rural belts  
- Fatality correlates strongly with poor medical response (Golden Hour delay)

---

## Conclusion

This project provides a complete analytical view of India's road safety situation, including data processing, insight generation, visualization, and interactive tools.  
The results are helpful for government authorities, researchers, and road safety planners.

---

## Tools Used

- Python  
- Pandas, NumPy  
- Matplotlib, Seaborn, Plotly  
- GeoPandas, Folium  
- Streamlit  
- ReportLab  

---

## Author

**Akash Sen**  
Road Safety Data Analytics Project  
