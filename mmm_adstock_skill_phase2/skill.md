
# MMM Adstock EDA Skill

## Purpose
This skill performs exploratory adstock analysis for Bayesian marketing mix models.

## Inputs
- Weekly marketing activity
- Weekly outcomes
- Segment metadata
- Configurable half-life assumptions

## Outputs
- Interactive dashboards
- HTML reports
- CCF diagnostics
- VIF diagnostics
- STL decomposition
- Lag response analysis

## Warnings
- Long half-lives may indicate trend leakage
- High VIF may indicate multicollinearity
- National-only data may inflate persistence

## Recommended Interpretation
- Compare residualized vs raw CCF
- Validate carryover against experiments
- Review optimizer sensitivity to half-life assumptions
