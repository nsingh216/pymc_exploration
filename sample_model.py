import pymc as pm
import numpy as np
import pandas as pd
import arviz as az
import pytensor

# Set pytensor configuration
pytensor.config.cxx = "/usr/bin/clang++"


def load_data() -> pd.DataFrame:
    """
    Loads and prepares the data.

    This is a placeholder function. Replace it with actual data loading code.
    For now, it generates a synthetic dataset with 'log_income', 'log_education',
    'year_of_experience', 'worker_quality', and 'state'.

    Returns:
        pd.DataFrame: The synthetic dataset with the specified columns.
    """
    my_data = pd.DataFrame({
        'log_income': np.random.normal(10, 1, 100),
        'log_education': np.random.normal(5, 0.5, 100),
        'year_of_experience': np.random.normal(10, 2, 100),
        'worker_quality': np.random.uniform(0, 5, 100),
        'state': np.random.choice(['ALABAMA', 'CALIFORNIA', 'TEXAS'], 100)
    })
    return my_data


def define_model(my_data: pd.DataFrame) -> pm.Model:
    """
    Defines the PyMC model for hierarchical regression.

    This function sets up a linear regression model with random intercepts for
    each state and fixed effects for education, experience, and worker quality.

    Args:
        my_data (pd.DataFrame): The input data containing the variables for the model.

    Returns:
        pm.Model: A PyMC model object.
    """
    with pm.Model() as model:
        # Priors for the global intercept and slopes
        alpha = pm.Normal('alpha', mu=0, sigma=10)  # Global intercept (mean)
        beta_education = pm.Normal('beta_education', mu=0, sigma=10)  # Slope for log(Education)
        beta_experience = pm.Normal('beta_experience', mu=0, sigma=10)  # Slope for year_of_experience
        beta_quality = pm.Normal('beta_quality', mu=0, sigma=10)  # Slope for worker_quality

        # Random intercept for each state (group-level variation)
        state_intercepts = pm.Normal('state_intercepts', mu=0, sigma=10, shape=len(my_data['state'].unique()))

        # Mapping the states to indices for indexing the random intercepts
        state_idx = pd.Categorical(my_data['state']).codes  # Convert state names to integer codes

        # Model equation:
        # log(Income) = alpha + beta_education * log(Education) + beta_experience * year_of_experience
        # + beta_quality * worker_quality + state_intercepts[state]
        mu = (alpha +
              beta_education * my_data['log_education'].values +
              beta_experience * my_data['year_of_experience'].values +
              beta_quality * my_data['worker_quality'].values +
              state_intercepts[state_idx])

        # Likelihood (the observed data)
        sigma = pm.HalfNormal('sigma', sigma=10)  # Standard deviation of the residuals
        likelihood = pm.Normal('y', mu=mu, sigma=sigma, observed=my_data['log_income'])

    return model


def sample_from_posterior(model: pm.Model) -> az.InferenceData:
    """
    Samples from the posterior distribution using MCMC.

    Args:
        model (pm.Model): The PyMC model to sample from.

    Returns:
        az.InferenceData: The posterior samples.
    """
    with model:
        trace = pm.sample(2000, return_inferencedata=True)
    return trace


def summarize_trace(trace: az.InferenceData) -> pd.DataFrame:
    """
    Summarizes the trace and plots the trace for parameters.

    Args:
        trace (az.InferenceData): The posterior samples from PyMC.

    Returns:
        pd.DataFrame: A summary of the trace.
    """
    # Summary of the trace
    summary = az.summary(trace)
    print(summary)

    # Plot the trace for parameters
    az.plot_trace(trace)

    # Return the trace summary for further inspection
    return summary


def extract_random_intercepts(trace: az.InferenceData, my_data: pd.DataFrame) -> None:
    """
    Extracts and prints the random intercepts (state-level effects).

    Args:
        trace (az.InferenceData): The posterior samples from PyMC.
        my_data (pd.DataFrame): The input data containing state information.

    Returns:
        None
    """
    print(trace)
    print(trace.keys())
    state_intercepts_samples = trace.posterior['state_intercepts'].values

    # Get the mean and 95% credible intervals for each state's random intercept
    state_intercepts_mean = state_intercepts_samples.mean(axis=0)
    state_intercepts_ci = np.percentile(state_intercepts_samples, [2.5, 97.5], axis=0)

    # Print the random intercepts for each state
    for state, intercept_mean, ci_lower, ci_upper in zip(my_data['state'].unique(), state_intercepts_mean,
                                                         state_intercepts_ci[0], state_intercepts_ci[1]):
        print(f"State: {state}, Intercept: {intercept_mean}, 95% CI: [{ci_lower}, {ci_upper}]")


def extract_fixed_effects(trace: az.InferenceData) -> None:
    """
    Extracts and prints the fixed effects (slopes for the predictors).

    Args:
        trace (az.InferenceData): The posterior samples from PyMC.

    Returns:
        None
    """
    # Fixed effects (slopes for Education, Experience, and Quality)
    beta_education_samples = trace.posterior['beta_education']
    beta_education_mean = beta_education_samples.mean()
    beta_education_ci = np.percentile(beta_education_samples, [2.5, 97.5])

    beta_experience_samples = trace.posterior['beta_experience']
    beta_experience_mean = beta_experience_samples.mean()
    beta_experience_ci = np.percentile(beta_experience_samples, [2.5, 97.5])

    beta_quality_samples = trace.posterior['beta_quality']
    beta_quality_mean = beta_quality_samples.mean()
    beta_quality_ci = np.percentile(beta_quality_samples, [2.5, 97.5])

    print(f"Fixed slope for log(Education): {beta_education_mean:.2f}, 95% CI: [{beta_education_ci[0]:.2f}, {beta_education_ci[1]:.2f}]")
    print(f"Fixed slope for Year of Experience: {beta_experience_mean:.2f}, 95% CI: [{beta_experience_ci[0]:.2f}, {beta_experience_ci[1]:.2f}]")
    print(f"Fixed slope for Worker Quality: {beta_quality_mean:.2f}, 95% CI: [{beta_quality_ci[0]:.2f}, {beta_quality_ci[1]:.2f}]")


def main() -> None:
    """
    The main function to load data, define the model, sample from the posterior,
    and summarize and extract the results.

    Returns:
        None
    """
    # Step 1: Load data
    my_data = load_data()

    # Step 2: Define the model
    model = define_model(my_data)

    # Step 3: Sample from the posterior
    trace = sample_from_posterior(model)

    # Step 4: Summarize the results
    summarize_trace(trace)

    # Step 5: Extract and display random intercepts
    extract_random_intercepts(trace, my_data)

    # Step 6: Extract and display the fixed effects for Education, Experience, and Worker Quality
    extract_fixed_effects(trace)


if __name__ == '__main__':
    main()
