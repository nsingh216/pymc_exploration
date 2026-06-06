
"""Interactive Plotly visualizations."""

from typing import Dict

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


class InteractivePlotBuilder:
    """Build interactive dashboard charts."""

    @staticmethod
    def ccf_plot(
        correlations: Dict[int, float],
        title: str,
    ):
        dataframe = pd.DataFrame({
            "lag": list(correlations.keys()),
            "correlation": list(correlations.values()),
        })

        return px.bar(
            dataframe,
            x="lag",
            y="correlation",
            title=title,
        )

    @staticmethod
    def time_series_plot(
        dataframe: pd.DataFrame,
        x_column: str,
        y_column: str,
        title: str,
    ):
        return px.line(
            dataframe,
            x=x_column,
            y=y_column,
            title=title,
        )

    @staticmethod
    def correlation_heatmap(
        dataframe: pd.DataFrame,
        title: str,
    ):
        correlation_matrix = dataframe.corr(numeric_only=True)

        return px.imshow(
            correlation_matrix,
            title=title,
            text_auto=True,
        )
