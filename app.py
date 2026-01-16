import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="DC Bike Rentals Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/train.csv")
    df["datetime"] = pd.to_datetime(df["datetime"])
    df["year"] = df["datetime"].dt.year
    df["month"] = df["datetime"].dt.month
    df["hour"] = df["datetime"].dt.hour
    df["dayofweek"] = df["datetime"].dt.day_name()
    return df

df = load_data()

st.title("Washington D.C. Bike Rental Dashboard")
st.write("Interactive dashboard summarizing bike rental patterns in Washington D.C.")
st.sidebar.header("Filters")

year_option = st.sidebar.selectbox(
    "Select Year",
    options=["All", 2011, 2012]
)

season_option = st.sidebar.multiselect(
    "Select Season",
    options=sorted(df["season"].unique()),
    default=sorted(df["season"].unique())
)

working_only = st.sidebar.checkbox("Working days only")
filtered_df = df.copy()

if year_option != "All":
    filtered_df = filtered_df[filtered_df["year"] == year_option]

filtered_df = filtered_df[filtered_df["season"].isin(season_option)]

if working_only:
    filtered_df = filtered_df[filtered_df["workingday"] == 1]


st.divider()

st.subheader("Mean Bike Rentals by Hour of Day")

hourly_mean = filtered_df.groupby("hour")["count"].mean()

fig, ax = plt.subplots()
ax.plot(hourly_mean.index, hourly_mean.values)
ax.set_xlabel("Hour of Day")
ax.set_ylabel("Mean Rentals")

st.divider()

st.subheader("Mean Bike Rentals by Day of Week")

dow_mean = filtered_df.groupby("dayofweek")["count"].mean()

fig, ax = plt.subplots()
dow_mean.plot(kind="bar", ax=ax)
ax.set_xlabel("Day of Week")
ax.set_ylabel("Mean Rentals")

st.pyplot(fig)

st.divider()

st.subheader("Mean Bike Rentals by Season")

season_mean = filtered_df.groupby("season")["count"].mean()

fig, ax = plt.subplots()
season_mean.plot(kind="bar", ax=ax)
ax.set_xlabel("Season")
ax.set_ylabel("Mean Rentals")

st.pyplot(fig)

st.divider()

st.subheader("Mean Bike Rentals by Weather")

weather_mean = filtered_df.groupby("weather")["count"].mean()

fig, ax = plt.subplots()
weather_mean.plot(kind="bar", ax=ax)
ax.set_xlabel("Weather Category")
ax.set_ylabel("Mean Rentals")

st.pyplot(fig)

st.divider()

st.subheader("Mean Bike Rentals: Working vs Non-Working Days")

work_mean = (
    filtered_df
    .groupby("workingday")["count"]
    .mean()
    .reset_index()
)

work_mean["workingday"] = work_mean["workingday"].map(
    {0: "Non-Working Day", 1: "Working Day"}
)

fig, ax = plt.subplots()
ax.bar(work_mean["workingday"], work_mean["count"])
ax.set_ylabel("Mean Rentals")

st.pyplot(fig)

filtered_df = df.copy()

if year_option != "All":
    filtered_df = filtered_df[filtered_df["year"] == year_option]

filtered_df = filtered_df[filtered_df["season"].isin(season_option)]

if working_only:
    filtered_df = filtered_df[filtered_df["workingday"] == 1]

# 🔴 ADD THIS
if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()
df["season"] = df["season"].map({
    1: "Spring",
    2: "Summer",
    3: "Fall",
    4: "Winter"
})
