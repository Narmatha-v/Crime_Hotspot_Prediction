# Crime Hotspot Prediction Using Machine Learning

## Project Overview

This project analyzes Chicago crime data and identifies high-risk crime hotspots using Machine Learning techniques.

The project uses **K-Means Clustering** to identify crime hotspot regions, compares multiple Machine Learning algorithms, and combines **KNN for spatial hotspot classification** with **LSTM for monthly crime prediction**.

A **Streamlit dashboard** is also developed to display crime information, high-risk areas, police monitoring alerts, and an interactive hotspot map.

---

## Dataset

Dataset: Chicago Crime Dataset

- Original Dataset: 50,000 records
- Processed Dataset: 49,994 records
- Time Period: 2020–2025

The original dataset is not included in the repository because of its large file size.

---

## Data Preprocessing

The following preprocessing steps were performed:

- Selected important crime-related features
- Converted Date into datetime format
- Extracted Month, Day and Hour
- Handled missing values
- Removed duplicate records
- Applied Label Encoding
- Saved the processed dataset

Final processed dataset:

- 49,994 records
- 15 columns
- No missing values
- No duplicate records

---

## Exploratory Data Analysis

EDA was performed to analyze crime patterns using:

- Crime type distribution
- District-wise crime distribution
- Year-wise and month-wise crime trends
- Day-wise and hour-wise crime patterns
- Arrest and domestic crime distribution
- Correlation heatmap
- Crime location analysis

---

## K-Means Clustering

K-Means Clustering was used to identify geographical crime hotspot regions.

Features used:

- Latitude
- Longitude

The features were standardized using `StandardScaler`.

The **Elbow Method** was used to select **5 clusters**.

The cluster with the highest number of crime records was considered the high-risk cluster for hotspot analysis.

---

## Machine Learning Algorithm Comparison

The following algorithms were compared:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)

Evaluation metrics:

- Accuracy
- Precision
- Recall
- F1 Score

### Model Results

| Model | Accuracy |
|-------|---------:|
| Logistic Regression | 99.12% |
| Decision Tree | 99.65% |
| Random Forest | 99.63% |
| KNN | 99.66% |

**KNN achieved the highest accuracy in the final experiment.**

> Note: The high accuracy is influenced by the way the K-Means cluster labels are generated and then used as the classification target. Therefore, these results represent cluster classification performance and should not be interpreted as direct real-world future crime prediction accuracy.

---

## KNN + LSTM Prediction

### KNN – Spatial Hotspot Classification

KNN classifies crime records into the learned hotspot clusters using location-related features.

Features:

- Latitude
- Longitude
- Beat
- District
- Ward
- Community Area

**Final KNN Accuracy: 99.66%**

### LSTM – Monthly Crime Prediction

LSTM was used to analyze monthly crime-count time series and predict the next month's crime count.

Configuration:

- 72 monthly records
- 12-month sequence
- 80% training data
- 20% testing data

Results:

- MAE: 48.45
- Next Month Prediction: 709 crimes

---

## Police Alert System

The high-risk cluster is used to generate police monitoring alerts.

Each alert contains:

- Alert ID
- Latitude
- Longitude
- Cluster
- Risk Level
- Alert Message

Alert message: 

> High crime risk detected. Police monitoring recommended.

---

## Hotspot Map

An interactive crime hotspot map was developed using **Folium**.

The map displays:

- Crime locations
- Crime clusters
- Crime type
- Year
- High-risk locations

---

## Streamlit Dashboard

The Streamlit application provides:

- Dataset information
- Crime cluster distribution
- High-risk cluster analysis
- Police monitoring alerts
- Interactive hotspot map
- Police alert CSV download

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- TensorFlow / Keras
- Joblib
- Folium
- Streamlit
- Streamlit-Folium
- Jupyter Notebook
- Git & GitHub

---

## Project Structure

```text
Crime_Hotspot_Prediction/
│
├── app/
│   └── app.py
│
├── dataset/
│   ├── processed_crime_dataset.csv
│   ├── crime_clustered_dataset.csv
│   └── police_alert_data.csv
│
├── graphs/
│   ├── EDA graphs
│   ├── monthly_crime_trend.png
│   ├── lstm_actual_vs_predicted.png
│   ├── model_accuracy_comparison.png
│   ├── model_f1_comparison.png
│   ├── crime_hotspot_map.html
│   └── kmeans/
│       ├── elbow_method.png
│       ├── crime_hotspots.png
│       └── cluster_distribution.png
│
├── models/
│   ├── crime_knn_model.pkl
│   ├── knn_scaler.pkl
│   ├── crime_lstm_model.keras
│   └── lstm_scaler.pkl
│
├── notebooks/
│   ├── 01_data_preprocessing.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_kmeans_clustering.ipynb
│   ├── 04_algorithm_comparison.ipynb
│   ├── 05_knn_lstm_prediction.ipynb
│   ├── 06_hotspot_map.ipynb
│   └── 07_police_alert_system.ipynb
│
├── .gitignore
├── README.md
└── requirements.txt

## Author

Narmatha V

B.Sc Computer Science (Artificial Intelligence & Data Science)

Interested in

- Artificial Intelligence
- Machine Learning
- Data Science
- Python Development