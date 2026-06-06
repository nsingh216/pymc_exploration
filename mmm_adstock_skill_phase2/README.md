
# MMM Adstock Agent Skill — Phase 2

This project implements a production-oriented MMM adstock exploratory analysis framework.

## Phase 1 Status

Phase 1 is COMPLETE.

Implemented:
- Config-driven architecture
- Geometric adstock generation
- STL decomposition
- Cross-correlation analysis (CCF)
- VIF diagnostics
- Plot generation
- Modular Python package structure
- DRY utilities and reusable functions
- YAML-based configuration
- Reproducible pipeline
- Statistical preprocessing workflow
- Segment-aware analysis structure

No critical Phase 1 items are outstanding.

Recommended future enhancements:
- Weibull adstock
- PyMC prior generation
- Geo stability diagnostics
- Automated optimization sensitivity analysis

---

# Phase 2 Enhancements

Implemented:
- Streamlit dashboard
- Plotly interactive charts
- HTML report generation
- Interactive lag explorer
- Interactive correlation heatmaps
- Executive summary page
- Channel explorer page
- STL decomposition visualization
- Reusable artifact generation

---

# Setup Instructions

## 1. Install Python

Recommended:
- Python 3.11

## 2. Create Virtual Environment

Mac/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Configure Project

Update:

```bash
configs/config.yml
```

## 5. Run Analysis Pipeline

```bash
python run_analysis.py
```

## 6. Launch Interactive Dashboard

```bash
streamlit run dashboards/streamlit_app.py
```

---

# Recommended Workflow

1. Load data
2. Run STL decomposition
3. Generate adstock variants
4. Run CCF diagnostics
5. Review dashboard outputs
6. Compare half-life assumptions
7. Review optimization implications
8. Finalize Bayesian MMM priors
