
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Travel Itinerary Planner",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AI Travel Itinerary Planner")
st.write("Discover attractions and plan your trip.")

# Load dataset
df = pd.read_csv("data/attractions.csv")

# Select city
cities = sorted(df["city"].unique())

city = st.selectbox("Select your destination city", cities)

# Display attractions
st.subheader("Available Attractions")

city_data = df[df["city"] == city]

st.dataframe(city_data, use_container_width=True)

# Select budget
budget = st.number_input(
    "Enter your budget (₹)",
    min_value=0,
    value=1000
)

# Filter attractions
st.subheader("Attractions within your budget")

result = city_data[city_data["entry_fee"] <= budget]

st.dataframe(result, use_container_width=True)

st.success("Your travel attractions are ready!")
