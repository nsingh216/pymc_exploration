
"""Core orchestration pipeline."""

from pathlib import Path

import pandas as pd

from src.adstock.geometric import GeometricAdstockTransformer
from src.decomposition.stl import STLDecomposer


class AnalysisPipeline:
    """Main orchestration pipeline."""

    def __init__(self, config: dict) -> None:
        self.config = config

    def load_data(self) -> pd.DataFrame:
        """Load dataset."""
        return pd.read_csv(
            self.config["data"]["input_path"]
        )

    def run(self) -> pd.DataFrame:
        """Execute pipeline."""
        dataframe = self.load_data()

        if self.config["decomposition"]["enabled"]:
            decomposer = STLDecomposer(
                seasonal_period=self.config["decomposition"]["seasonal_period"]
            )

            for outcome in self.config["outcomes"]:
                result = decomposer.decompose(
                    dataframe[outcome]
                )

                dataframe[f"{outcome}_residual"] = result.residual

        transformer = GeometricAdstockTransformer()

        dataframe = transformer.generate_variants(
            dataframe=dataframe,
            channels=self.config["channels"],
            half_lives=self.config["adstock"]["half_life_weeks"],
            max_lag=self.config["adstock"]["max_lag_weeks"],
        )

        return dataframe
