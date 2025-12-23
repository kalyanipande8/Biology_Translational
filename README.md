# Systems-Based Biological Model for Translational Research

This project implements an ODE-based systems model of biological pathways for translational applications, specifically focusing on Pharmacokinetic/Pharmacodynamic (PK/PD) modeling.

## Project Overview

The program simulates and analyzes the effects of a drug on a biological system using a **Two-Compartment PK Model** coupled with an **Indirect Response PD Model**. It is designed to handle large datasets (simulated here as 3,500+ data points) and provide visualization for decision-making in drug discovery.

### Key Features
- **ODE Modeling**: Implements differential equations for drug distribution and biomarker response.
- **Data Simulation**: Generates synthetic clinical trial data for multiple dose cohorts.
- **Analysis**: Performs descriptive statistics and model validation.
- **Visualization**: Generates PK profiles, PD profiles, and Hysteresis loops.

## Structure

- `src/model.py`: Defines the ODE system.
- `src/simulation.py`: Handles the numerical integration of the ODEs.
- `src/data_generator.py`: Creates synthetic experimental data.
- `src/visualization.py`: Generates plots.
- `main.py`: Entry point for the analysis pipeline.
- `data/`: Contains the dataset (`experimental_data.csv`).
- `results/`: Contains generated plots.

## Setup and Usage

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Analysis**:
   ```bash
   python main.py
   ```
   This will:
   - Generate synthetic data (if not present).
   - Run the model simulation.
   - Compare model predictions with observed data.
   - Save plots to the `results/` directory.

## Model Details

**PK Model (Two-Compartment):**
- Central Compartment ($V_c$)
- Peripheral Compartment ($V_p$)
- Clearance ($CL$) and Inter-compartmental Clearance ($Q$)

**PD Model (Indirect Response):**
- Inhibition of production ($I_{max}$ model)
- $IC_{50}$: Potency
- $k_{in}$, $k_{out}$: System turnover

## Results

The program generates the following visualizations in the `results/` folder:
- `pk_profile.png`: Concentration vs Time.
- `pd_profile.png`: Biomarker Response vs Time.
- `hysteresis.png`: Concentration vs Response loop.
- `model_validation.png`: Overlay of model simulation on observed data.
