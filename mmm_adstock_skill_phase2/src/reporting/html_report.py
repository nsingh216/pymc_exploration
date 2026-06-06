
"""HTML reporting utilities."""

from pathlib import Path

from jinja2 import Template


class HTMLReportGenerator:
    """Generate self-contained HTML reports."""

    TEMPLATE = """
    <html>
    <head>
        <title>MMM Adstock Report</title>
    </head>
    <body>
        <h1>MMM Adstock Diagnostic Report</h1>

        <h2>Summary</h2>
        <p>{{ summary }}</p>

        <h2>Warnings</h2>
        <ul>
        {% for warning in warnings %}
            <li>{{ warning }}</li>
        {% endfor %}
        </ul>
    </body>
    </html>
    """

    def generate(
        self,
        summary: str,
        warnings: list,
        output_path: str,
    ) -> None:
        template = Template(self.TEMPLATE)

        rendered = template.render(
            summary=summary,
            warnings=warnings,
        )

        Path(output_path).write_text(rendered)
