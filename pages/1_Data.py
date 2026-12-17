import streamlit as st
import altair as alt
from app_model.db import connect_db
from app_model.records import get_all_records

st.set_page_config(page_title="Data Dashboard", page_icon=":bar_chart:", layout="wide")

conn = connect_db()

st.title("Data Dashboard")

if not st.session_state.get("logged_in", False):
    st.warning("Please log in to see this page.")
    st.stop()

st.success("You are logged in!")

df = get_all_records(conn).dropna(subset=["continent"])

st.sidebar.header("Filter by Continent")

continents = df["continent"].unique()
selected_continent = st.sidebar.multiselect("Select Continent", options=continents, default=continents)

filtered_df = df[df["continent"].isin(selected_continent)]


c1,c2,c3 = st.columns(3)
c1.metric("Total Records", len(filtered_df))
c2.metric("Total Cases", int(filtered_df['cases'].sum()))
c3.metric("Total Deaths", int(filtered_df['deaths'].sum()))

left,right = st.columns(2)
with left:
    st.subheader("Cases by Continent")
    cases_by_continent = filtered_df.groupby("continent")["cases"].sum().sort_values(ascending=False)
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
    deaths_by_continent = filtered_df.groupby("continent")["deaths"].sum().sort_values(ascending=False)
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


with st.expander("View Data Table"):
    st.dataframe(filtered_df)