import altair as alt
import streamlit as st

from app_model.db import connect_db
from app_model.records import get_all_records, initialize_records

conn = connect_db()
initialize_records(conn)

st.title("Data Dashboard")

if not st.session_state.get("logged_in", False):
    st.warning("Please log in to see this page.")
    st.stop()

st.success("You are logged in!")

df = get_all_records(conn).dropna(subset=["continent"])

st.sidebar.header("Filter by Continent")

continents = df["continent"].unique()
selected_continent = st.sidebar.multiselect(
    "Select Continent",
    options=continents,
    default=continents,
)

filtered_df = df[df["continent"].isin(selected_continent)]

column1, column2, column3 = st.columns(3)
column1.metric("Total Records", len(filtered_df))
column2.metric("Total Cases", int(filtered_df["cases"].sum()))
column3.metric("Total Deaths", int(filtered_df["deaths"].sum()))

st.subheader("View Data Table")
st.dataframe(filtered_df, width="stretch")

left, right = st.columns(2)
with left:
    st.subheader("Cases by Continent")
    cases_by_continent = (
        filtered_df.groupby("continent")["cases"].sum().sort_values(ascending=False)
    )
    cases_chart = (
        alt.Chart(cases_by_continent.rename_axis("continent").reset_index())
        .mark_bar(color="blue")
        .encode(
            x=alt.X("continent:N", sort="-y", title="Continent"),
            y=alt.Y("cases:Q", title="Cases"),
            tooltip=["continent:N", "cases:Q"],
        )
        .properties(height=320)
    )
    st.altair_chart(cases_chart, width="stretch", on_select="ignore")

with right:
    st.subheader("Deaths by Continent")
    deaths_by_continent = (
        filtered_df.groupby("continent")["deaths"].sum().sort_values(ascending=False)
    )
    deaths_chart = (
        alt.Chart(deaths_by_continent.rename_axis("continent").reset_index())
        .mark_bar(color="red")
        .encode(
            x=alt.X("continent:N", sort="-y", title="Continent"),
            y=alt.Y("deaths:Q", title="Deaths"),
            tooltip=["continent:N", "deaths:Q"],
        )
        .properties(height=320)
    )
    st.altair_chart(deaths_chart, width="stretch", on_select="ignore")
