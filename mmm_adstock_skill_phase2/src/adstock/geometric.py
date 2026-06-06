
"""Geometric adstock implementation."""

from typing import List

import numpy as np
import pandas as pd


class GeometricAdstockTransformer:
    """Generate geometric adstock variants."""

    @staticmethod
    def half_life_to_alpha(half_life: float) -> float:
        return 0.5 ** (1 / half_life)

    def transform(
        self,
        series: pd.Series,
        half_life: float,
        max_lag: int,
    ) -> pd.Series:
        alpha = self.half_life_to_alpha(half_life)

        output = np.zeros(len(series))

        for index in range(len(series)):
            value = 0.0

            for lag in range(max_lag + 1):
                if index - lag >= 0:
                    value += (
                        series.iloc[index - lag]
                        * alpha ** lag
                    )

            output[index] = value

        return pd.Series(output, index=series.index)

    def generate_variants(
        self,
        dataframe: pd.DataFrame,
        channels: List[str],
        half_lives: List[int],
        max_lag: int,
    ) -> pd.DataFrame:
        output = dataframe.copy()

        for channel in channels:
            for half_life in half_lives:
                output[
                    f"{channel}_hl_{half_life}"
                ] = self.transform(
                    dataframe[channel],
                    half_life,
                    max_lag,
                )

        return output
