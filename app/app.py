import streamlit as st
import pandas as pd
import os
import folium
from streamlit_folium import st_folium


# Project paths

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATASET_DIR = os.path.join(BASE_DIR, "dataset")


# Page settings

st.set_page_config(
    page_title="Crime Hotspot Prediction",
    page_icon="🚨",
    layout="wide"
)


# Title

st.title("🚨 Crime Hotspot Prediction System")

st.write(
    "Crime hotspot analysis and police monitoring dashboard."
)


# File paths

cluster_file = os.path.join(
    DATASET_DIR,
    "crime_clustered_dataset.csv"
)

alert_file = os.path.join(
    DATASET_DIR,
    "police_alert_data.csv"
)


# Check clustered dataset

if not os.path.exists(cluster_file):
    st.error("Crime clustered dataset not found.")
    st.stop()


# Load clustered dataset

df = pd.read_csv(cluster_file)

print("Dataset loaded successfully!")


# Load police alerts

if os.path.exists(alert_file):
    alert_df = pd.read_csv(alert_file)
else:
    alert_df = pd.DataFrame()


# Dataset information

st.subheader("📊 Dataset Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Records",
        len(df)
    )

with col2:
    st.metric(
        "Total Columns",
        len(df.columns)
    )

with col3:
    st.metric(
        "Number of Clusters",
        df["Cluster"].nunique()
    )


# Cluster distribution

cluster_counts = (
    df["Cluster"]
    .value_counts()
    .sort_index()
)

st.subheader("📍 Crime Cluster Distribution")

st.bar_chart(cluster_counts)


# Find high-risk cluster

high_risk_cluster = cluster_counts.idxmax()
high_risk_count = cluster_counts.max()

st.subheader("🚨 Risk Analysis")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "High Risk Cluster",
        high_risk_cluster
    )

with col2:
    st.metric(
        "High Risk Records",
        high_risk_count
    )


# Select high-risk records

high_risk_df = df[
    df["Cluster"] == high_risk_cluster
].copy()

high_risk_df["Risk Level"] = "High"

high_risk_df["Alert Message"] = (
    "High crime risk detected. "
    "Police monitoring recommended."
)


# Police alert summary

st.subheader("🚨 Police Alert Summary")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Alerts",
        len(high_risk_df)
    )

with col2:
    st.metric(
        "High Risk Alerts",
        len(high_risk_df)
    )


# Alert table

st.subheader("🚨 High Risk Police Alerts")

alert_columns = [
    "Alert ID",
    "Latitude",
    "Longitude",
    "Cluster",
    "Risk Level",
    "Alert Message"
]

if "Alert ID" in alert_df.columns:
    display_alerts = alert_df[alert_columns].head(100)
else:
    display_alerts = high_risk_df[
        [
            "Latitude",
            "Longitude",
            "Cluster",
            "Risk Level",
            "Alert Message"
        ]
    ].head(100)

st.dataframe(
    display_alerts,
    use_container_width=True
)


# Hotspot map

st.subheader("🗺️ Crime Hotspot Map")

map_df = high_risk_df[
    [
        "Latitude",
        "Longitude",
        "Cluster",
        "Risk Level"
    ]
].dropna().copy()

map_df = map_df.sample(
    n=min(3000, len(map_df)),
    random_state=42
)

if len(map_df) > 0:

    center_lat = map_df["Latitude"].mean()
    center_lon = map_df["Longitude"].mean()

    crime_map = folium.Map(
        location=[
            center_lat,
            center_lon
        ],
        zoom_start=11
    )

    for _, row in map_df.iterrows():

        folium.CircleMarker(
            location=[
                row["Latitude"],
                row["Longitude"]
            ],
            radius=4,
            popup=(
                f"Cluster: {row['Cluster']}<br>"
                f"Risk Level: {row['Risk Level']}"
            ),
            tooltip="High Risk Crime Location",
            fill=True
        ).add_to(crime_map)

    st_folium(
        crime_map,
        width=1200,
        height=600
    )

else:
    st.warning(
        "No valid location data available."
    )


# Download alerts

st.subheader("📥 Download Police Alert Data")

if not alert_df.empty:

    alert_csv = alert_df.to_csv(
        index=False
    )

else:

    alert_csv = high_risk_df.to_csv(
        index=False
    )

st.download_button(
    label="📥 Download Police Alerts CSV",
    data=alert_csv,
    file_name="police_alert_data.csv",
    mime="text/csv"
)


# Footer

st.markdown("---")

st.write(
    "Crime Hotspot Prediction using "
    "K-Means Clustering, KNN and LSTM."
)