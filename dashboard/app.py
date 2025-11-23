import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Load Data
# -------------------------------
DATA_PATH = r"C:\Users\senak\FS DATA SCIENCE\Road_Safety_India\data\cleaned\accidents_statewise_featured.csv"
df = pd.read_csv(DATA_PATH)

st.set_page_config(page_title="Road Safety in India Dashboard",
                   layout="wide",
                   initial_sidebar_state="expanded")

st.title("Road Safety & Accident Analytics – India")

# -------------------------------
# KPI Cards
# -------------------------------
col1, col2, col3, col4 = st.columns(4)

total_acc = int(df["Road_Accidents__Cases"].sum())
total_deaths = int(df["Road_Accidents__Died"].sum())
avg_fatality_rate = round(df["Road_Fatality_Rate_pct"].mean(), 2)
highest_state = df.loc[df["Road_Accidents__Cases"].idxmax(), "State"]

col1.metric("Total Road Accident Cases", f"{total_acc:,}")
col2.metric("Total Deaths", f"{total_deaths:,}")
col3.metric("Avg Fatality Rate (%)", avg_fatality_rate)
col4.metric("Most Accident-Prone State", highest_state)

# -------------------------------
# Select State Filter
# -------------------------------
states = df["State"].unique()
selected_states = st.multiselect("Select States", states, default=states)

df_filtered = df[df["State"].isin(selected_states)]

# -------------------------------
# Bar Chart - Road Cases
# -------------------------------
st.subheader("Top Road Accident States")

fig_cases = px.bar(
    df_filtered.sort_values("Road_Accidents__Cases", ascending=False).head(15),
    x="Road_Accidents__Cases",
    y="State",
    orientation="h",
    color="Road_Accidents__Cases",
    color_continuous_scale="OrRd",
    title="Top 15 States by Road Accident Cases",
)
st.plotly_chart(fig_cases, use_container_width=True)

# -------------------------------
# Scatter Plot Cases vs Fatality
# -------------------------------
st.subheader("Fatality Rate vs Road Accident Cases")

fig_scatter = px.scatter(
    df_filtered,
    x="Road_Accidents__Cases",
    y="Road_Fatality_Rate_pct",
    size="Road_Accidents__Died",
    color="State",
    title="Cases vs Fatality Rate (%)",
    hover_name="State"
)
st.plotly_chart(fig_scatter, use_container_width=True)

# -------------------------------
# Map – Using Choropleth PNG
# -------------------------------
st.subheader("Accident Hotspots (Choropleth + Heatmap)")

map_path = r"C:\Users\senak\FS DATA SCIENCE\Road_Safety_India\visuals\india_accident_choropleth.html"

st.components.v1.html(open(map_path, 'r').read(), height=600)
