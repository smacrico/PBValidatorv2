from turtle import pd

import streamlit as st
import plotly.express as px

import pandas as pd

from modules.data.sqlite_loader import load_actions
from modules.kpi.kpi_calculator import calculate_kpis
from modules.kpi.drill_down import user_action_counts

st.title("Power BI Validation Framework")

df=load_actions("data/sample_actions.db")



st.sidebar.header("Filters")

start_date = st.sidebar.date_input("Start Date", df["DateSubmitted"].min())
end_date = st.sidebar.date_input("End Date", df["DateSubmitted"].max())
# Filter dataset
filtered = df[
    (df["DateSubmitted"] >= pd.to_datetime(start_date)) &
    (df["DateSubmitted"] <= pd.to_datetime(end_date))
]


kpis=calculate_kpis(df)

c1,c2,c3,c4=st.columns(4)

c1.metric("Total Actions",kpis["TotalActions"])
c2.metric("Total Users",kpis["TotalUsers"])
c3.metric("Unique Users",kpis["UniqueUsers"])
c4.metric("Actions per User",kpis["ActionsPerUser"])

st.subheader("User Drilldown")

users=user_action_counts(df)

fig=px.bar(users,x="UserUPN",y="Actions")

st.plotly_chart(fig)

st.subheader("Daily Active Users")

dau=df.groupby(df["DateSubmitted"].dt.date)["UserUPN"].nunique()

st.line_chart(dau)

st.subheader("Action Type Breakdown")

breakdown=df["ActionID"].value_counts()

st.bar_chart(breakdown)