
"""Streamlit dashboard."""

import streamlit as st
import pandas as pd

from src.plotting.plotly_plots import InteractivePlotBuilder

st.set_page_config(
    page_title="MMM Adstock Dashboard",
    layout="wide",
)

st.title("MMM Adstock EDA Dashboard")

uploaded_file = st.file_uploader(
    "Upload MMM CSV",
    type=["csv"],
)

if uploaded_file:
    dataframe = pd.read_csv(uploaded_file)

    st.sidebar.header("Controls")

    numeric_columns = dataframe.select_dtypes(
        include="number"
    ).columns.tolist()

    selected_column = st.sidebar.selectbox(
        "Select Metric",
        numeric_columns,
    )

    plot_builder = InteractivePlotBuilder()

    st.subheader("Time Series")

    figure = plot_builder.time_series_plot(
        dataframe=dataframe,
        x_column=dataframe.columns[0],
        y_column=selected_column,
        title=f"{selected_column} Trend",
    )

    st.plotly_chart(
        figure,
        use_container_width=True,
    )

    st.subheader("Correlation Heatmap")

    heatmap = plot_builder.correlation_heatmap(
        dataframe[numeric_columns],
        title="Correlation Matrix",
    )

    st.plotly_chart(
        heatmap,
        use_container_width=True,
    )

    st.subheader("Data Preview")

    st.dataframe(dataframe)
