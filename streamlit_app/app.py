import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="Food Wastage Management",
    layout="wide"
)

st.title("🍲 Local Food Wastage Management System")

# Load Data

providers = pd.read_csv("Data SETS/providers_data.csv")
receivers = pd.read_csv("Data SETS/receivers_data.csv")
food = pd.read_csv("Data SETS/food_listings_data.csv")
claims = pd.read_csv("Data SETS/claims_data.csv")

# KPI Cards

col1, col2, col3, col4 = st.columns(4)

col1.metric("Providers", len(providers))
col2.metric("Receivers", len(receivers))
col3.metric("Food Listings", len(food))
col4.metric("Claims", len(claims))
st.sidebar.header("Filters")
import graphviz

graph = graphviz.Digraph()

graph.node("P", "Providers.csv")
graph.node("R", "Receivers.csv")
graph.node("F", "Food_Listings.csv")
graph.node("C", "Claims.csv")

graph.node("D", "Pandas Data Processing")
graph.node("E", "EDA & Analytics")
graph.node("S", "Streamlit Dashboard")
graph.node("I", "Business Insights")

graph.edge("P", "D")
graph.edge("R", "D")
graph.edge("F", "D")
graph.edge("C", "D")

graph.edge("D", "E")
graph.edge("E", "S")
graph.edge("S", "I")

st.graphviz_chart(graph)
st.subheader("Food Type Distribution")

food_chart = food["Food_Type"].value_counts()
st.subheader("Meal Type Distribution")

meal_chart = food["Meal_Type"].value_counts()

st.bar_chart(meal_chart)

st.bar_chart(food_chart)

selected_food = st.sidebar.selectbox(
    "Food Type",
    ["All"] + list(food["Food_Type"].unique())
)

selected_meal = st.sidebar.selectbox(
    "Meal Type",
    ["All"] + list(food["Meal_Type"].unique())
)
filtered_food = food.copy()

if selected_food != "All":
    filtered_food = filtered_food[
        filtered_food["Food_Type"] == selected_food
    ]

if selected_meal != "All":
    filtered_food = filtered_food[
        filtered_food["Meal_Type"] == selected_meal
    ]
    st.subheader("Food Listings")

display_df = filtered_food.rename(columns={
    "Food_ID":"Food ID",
    "Food_Name":"Food Name",
    "Expiry_Date":"Expiry Date",
    "Provider_ID":"Provider ID",
    "Provider_Type":"Provider Type",
    "Food_Type":"Food Type",
    "Meal_Type":"Meal Type"
})

display_df = display_df[
    [
        "Food ID",
        "Food Name",
        "Quantity",
        "Expiry Date",
        "Provider ID",
        "Provider Type",
        "Location",
        "Food Type",
        "Meal Type"
    ]
]

st.dataframe(display_df)
st.subheader("EDA Charts")
st.image(
    "charts/provider_type_distribution.png",
    caption="Provider Type Distribution"
)
st.image(
    "charts/receiver_type_distribution.png",
    caption="Receiver Type Distribution"
)
st.image(
    "charts/food_type_distribution.png",
    caption="Food Type Distribution"
)
st.image(
    "charts/meal_type_distribution.png",
    caption="Meal Type Distribution"
)
selected_city = st.sidebar.selectbox(
    "City",
    ["All"] + sorted(list(food["Location"].unique()))
)
if selected_meal != "All":
    filtered_food = filtered_food[
        filtered_food["Meal_Type"] == selected_meal
    ]

if selected_city != "All":
    filtered_food = filtered_food[
        filtered_food["Location"] == selected_city
    ]
    

c1, c2, c3 = st.columns(3)

c1.metric(
    "Filtered Records",
    len(filtered_food)
)

c2.metric(
    "Total Quantity",
    int(filtered_food["Quantity"].sum())
)

c3.metric(
    "Average Quantity",
    round(filtered_food["Quantity"].mean(),2)
)
st.subheader("Top Providers")

provider_chart = (
    filtered_food.groupby("Provider_ID")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(provider_chart)
st.subheader("Top Receivers")

receiver_chart = (
    claims.groupby("Receiver_ID")
    .size()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(receiver_chart)
csv = filtered_food.to_csv(index=False)

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_food_data.csv",
    mime="text/csv"
)
st.subheader("Business Insights")

st.success(
    """
    • NGOs are the largest receiver category.

    • Vegetarian food listings are slightly higher than other food types.

    • Average quantity per listing is approximately 26 units.

    • Organized institutions receive most food donations.
    """
)

st.markdown("""
This dashboard analyzes food donation patterns,
provider participation, receiver engagement,
and food redistribution opportunities to reduce food wastage.
""")
st.subheader("🏙 Top 10 Cities by Food Listings")

city_chart = filtered_food["Location"].value_counts().head(10)

st.bar_chart(city_chart)
import plotly.express as px

food_chart = filtered_food["Food_Type"].value_counts()

fig = px.pie(
    values=food_chart.values,
    names=food_chart.index,
    title="Food Type Distribution"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
st.markdown(
    "Food Waste Management Analytics Dashboard | Developed by Karthikeya Bammidi"
)

    

