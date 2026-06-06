
"""Main analysis entrypoint."""

from src.core.pipeline import AnalysisPipeline
from src.reporting.html_report import HTMLReportGenerator
from src.utils.config_loader import load_config


def main() -> None:
    config = load_config(
        "configs/config.yml"
    )

    pipeline = AnalysisPipeline(config)

    dataframe = pipeline.run()

    report_generator = HTMLReportGenerator()

    report_generator.generate(
        summary="MMM adstock analysis completed successfully.",
        warnings=[
            "Review long half-life assumptions carefully.",
            "Check trend leakage risk for national media.",
        ],
        output_path="outputs/reports/mmm_report.html",
    )

    print("Analysis completed successfully.")


if __name__ == "__main__":
    main()
