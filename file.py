import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Netflix User Behaviour Analytics",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Netflix User Behaviour Analytics Dashboard")

# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("netflix_user_behavior.csv")

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("Filters")

genre = st.sidebar.multiselect(
    "Genre",
    options=df["Genre"].unique(),
    default=df["Genre"].unique()
)

device = st.sidebar.multiselect(
    "Device",
    options=df["Device"].unique(),
    default=df["Device"].unique()
)

plan = st.sidebar.multiselect(
    "Subscription Plan",
    options=df["Subscription Plan"].unique(),
    default=df["Subscription Plan"].unique()
)

filtered_df = df[
    (df["Genre"].isin(genre)) &
    (df["Device"].isin(device)) &
    (df["Subscription Plan"].isin(plan))
]

# ----------------------------
# KPI Cards
# ----------------------------
total_users = filtered_df["User ID"].nunique()
total_watch = filtered_df["Watch Time (Hours)"].sum()
avg_watch = filtered_df["Watch Time (Hours)"].mean()
avg_rating = filtered_df["Rating"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Users", total_users)
col2.metric("Total Watch Hours", round(total_watch,2))
col3.metric("Average Watch Hours", round(avg_watch,2))
col4.metric("Average Rating", round(avg_rating,2))

st.markdown("---")

# ----------------------------
# Charts
# ----------------------------

col1, col2 = st.columns(2)

with col1:
    fig = px.histogram(
        filtered_df,
        x="Age",
        title="Age Distribution",
        color="Gender"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    genre_count = filtered_df["Genre"].value_counts().reset_index()
    genre_count.columns = ["Genre","Count"]

    fig = px.bar(
        genre_count,
        x="Genre",
        y="Count",
        color="Genre",
        title="Most Watched Genres"
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Watch Time by Device
# ----------------------------

col1, col2 = st.columns(2)

with col1:

    device_watch = filtered_df.groupby("Device")["Watch Time (Hours)"].sum().reset_index()

    fig = px.pie(
        device_watch,
        names="Device",
        values="Watch Time (Hours)",
        title="Watch Time by Device"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    plan_watch = filtered_df.groupby("Subscription Plan")["Watch Time (Hours)"].sum().reset_index()

    fig = px.bar(
        plan_watch,
        x="Subscription Plan",
        y="Watch Time (Hours)",
        color="Subscription Plan",
        title="Watch Time by Subscription"
    )

    st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Monthly Watch Trend
# ----------------------------

monthly = filtered_df.groupby("Month")["Watch Time (Hours)"].sum().reset_index()

fig = px.line(
    monthly,
    x="Month",
    y="Watch Time (Hours)",
    markers=True,
    title="Monthly Watch Trend"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Ratings Distribution
# ----------------------------

fig = px.box(
    filtered_df,
    x="Genre",
    y="Rating",
    color="Genre",
    title="Ratings by Genre"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Top Users
# ----------------------------

top_users = filtered_df.groupby("User ID")["Watch Time (Hours)"].sum().reset_index()

top_users = top_users.sort_values(
    by="Watch Time (Hours)",
    ascending=False
).head(10)

fig = px.bar(
    top_users,
    x="User ID",
    y="Watch Time (Hours)",
    color="Watch Time (Hours)",
    title="Top 10 Users by Watch Time"
)

st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# Raw Data
# ----------------------------

st.subheader("Dataset")

st.dataframe(filtered_df)