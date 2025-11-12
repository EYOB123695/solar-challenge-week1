import streamlit as st
import pandas as pd
import plotly.express as px
from app.utils import load_cleaned_country_data

st.set_page_config(page_title="Solar EDA Dashboard", layout="wide")
st.title("Solar EDA Dashboard")
st.caption("Load cleaned datasets from data/ and explore cross-country metrics.")

data_by_country = load_cleaned_country_data("data")
available_countries = list(data_by_country.keys())

with st.sidebar:
	st.header("Controls")
	selected_countries = st.multiselect(
		"Select countries",
		options=available_countries,
		default=available_countries,
	)
	target_metric = st.selectbox("Metric", ["GHI", "DNI", "DHI"])

if not available_countries:
	st.warning("No cleaned data found. Add cleaned CSVs to the data/ directory.")
	st.stop()

dfs = [data_by_country[c] for c in selected_countries if c in data_by_country]
if not dfs:
	st.info("Select at least one country with available data.")
	st.stop()

df_all = pd.concat(dfs, ignore_index=True)

st.subheader(f"Boxplot of {target_metric} by Country")
if target_metric not in df_all.columns:
	st.error(f"{target_metric} not in data.")
else:
	fig = px.box(df_all, x="Country", y=target_metric, points="outliers", color="Country")
	st.plotly_chart(fig, use_container_width=True)

st.subheader("Top Regions Table (Example)")
region_col = None
for candidate in ["Region", "Site", "Location"]:
	if candidate in df_all.columns:
		region_col = candidate
		break

if region_col:
	top = (
		df_all.groupby(["Country", region_col], as_index=False)[target_metric]
		.mean()
		.sort_values([ "Country", target_metric ], ascending=[ True, False ])
		.groupby("Country", as_index=False)
		.head(5)
	)
	st.dataframe(top)
else:
	st.info("No region/location column found. Add `Region` column to see top regions.")


