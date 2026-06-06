
"""STL decomposition utilities."""

from dataclasses import dataclass

import pandas as pd
from statsmodels.tsa.seasonal import STL


@dataclass
class STLResult:
    trend: pd.Series
    seasonal: pd.Series
    residual: pd.Series


class STLDecomposer:
    """Wrapper for STL decomposition."""

    def __init__(self, seasonal_period: int):
        self.seasonal_period = seasonal_period

    def decompose(self, series: pd.Series) -> STLResult:
        model = STL(
            series,
            period=self.seasonal_period,
        )

        result = model.fit()

        return STLResult(
            trend=result.trend,
            seasonal=result.seasonal,
            residual=result.resid,
        )
