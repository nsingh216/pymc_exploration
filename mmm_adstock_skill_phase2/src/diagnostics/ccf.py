
"""Cross-correlation diagnostics."""

from typing import Dict

import pandas as pd


class CCFAnalyzer:
    """Generate CCF statistics."""

    def compute(
        self,
        x: pd.Series,
        y: pd.Series,
        max_lag: int,
    ) -> Dict[int, float]:
        results = {}

        for lag in range(max_lag + 1):
            shifted = x.shift(lag)

            results[lag] = shifted.corr(y)

        return results
