import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from src.simulation import run_simulation
from src.visualization import plot_results

def main():
    print("Starting Systems-Based Biological Model Analysis...")
    
    # 1. Load Data
    data_path = os.path.join('data', 'experimental_data.csv')
    if not os.path.exists(data_path):
        print("Data not found. Generating data...")
        from src.data_generator import generate_data
        generate_data()
        
    df = pd.read_csv(data_path)
    print(f"Loaded {len(df)} data points.")
    
    # 2. Analyze Data (Descriptive Stats)
    print("\n--- Data Summary ---")
    summary = df.groupby('Dose')[['Obs_Conc', 'Obs_Response']].agg(['mean', 'std'])
    print(summary)
    
    # 3. Model Validation (Overlay Simulation on Data)
    print("\nRunning model validation...")
    # Known parameters (in a real scenario, these would be fitted)
    # [CL, Vc, Q, Vp, Kin, Kout, Imax, IC50]
    params = [0.5, 5.0, 0.2, 10.0, 10.0, 0.2, 0.8, 5.0]
    
    t_eval = np.linspace(0, 72, 100)
    doses = df['Dose'].unique()
    
    # Create validation plots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    colors = plt.cm.viridis(np.linspace(0, 1, len(doses)))
    
    for i, dose in enumerate(doses):
        # Simulation
        R0 = params[4] / params[5]
        y0 = [dose, 0, R0]
        sim = run_simulation(params, t_eval, y0)
        
        # Data (Mean +/- SEM)
        subset = df[df['Dose'] == dose]
        means_c = subset.groupby('Time')['Obs_Conc'].mean()
        sems_c = subset.groupby('Time')['Obs_Conc'].sem()
        means_r = subset.groupby('Time')['Obs_Response'].mean()
        sems_r = subset.groupby('Time')['Obs_Response'].sem()
        
        # Plot PK
        ax1.plot(t_eval, sim['Cc'], '-', color=colors[i], label=f'Model {dose}mg')
        ax1.errorbar(means_c.index, means_c, yerr=sems_c, fmt='o', color=colors[i], alpha=0.5)
        
        # Plot PD
        ax2.plot(t_eval, sim['R'], '-', color=colors[i], label=f'Model {dose}mg')
        ax2.errorbar(means_r.index, means_r, yerr=sems_r, fmt='o', color=colors[i], alpha=0.5)
        
    ax1.set_title('PK Model Validation')
    ax1.set_xlabel('Time (h)')
    ax1.set_ylabel('Concentration (mg/L)')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    ax2.set_title('PD Model Validation')
    ax2.set_xlabel('Time (h)')
    ax2.set_ylabel('Response')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/model_validation.png')
    print("Model validation plot saved to results/model_validation.png")
    
    # 4. Generate Standard Plots
    plot_results(df)
    
    print("\nAnalysis Complete.")

if __name__ == "__main__":
    main()
