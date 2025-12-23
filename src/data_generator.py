import numpy as np
import pandas as pd
import os
from src.simulation import simulate_population

def generate_data():
    print("Generating synthetic clinical trial data...")
    
    # Define simulation parameters
    # [CL, Vc, Q, Vp, Kin, Kout, Imax, IC50]
    base_params = [0.5, 5.0, 0.2, 10.0, 10.0, 0.2, 0.8, 5.0]
    
    dose_levels = [10, 30, 100, 300]
    n_subjects_per_dose = 25
    time_points = np.concatenate([
        np.linspace(0, 2, 5),    # Frequent sampling early
        np.linspace(4, 12, 5),
        np.linspace(24, 72, 10)  # Sparse later
    ])
    time_points = np.unique(time_points) # Remove duplicates
    
    df = simulate_population(
        n_subjects=n_subjects_per_dose,
        dose_levels=dose_levels,
        time_points=time_points,
        base_params=base_params,
        variability=0.15
    )
    
    output_path = os.path.join('data', 'experimental_data.csv')
    df.to_csv(output_path, index=False)
    
    print(f"Data generated: {len(df)} observations across {len(df['SubjectID'].unique())} subjects.")
    print(f"Total data points (Conc + Resp): {len(df) * 2}")
    print(f"Saved to {output_path}")

if __name__ == "__main__":
    generate_data()
