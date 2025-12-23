import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def plot_results(df, output_dir='results'):
    """
    Generates and saves plots for the analysis.
    """
    import os
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    doses = df['Dose'].unique()
    
    # 1. Concentration vs Time (Mean +/- SD)
    plt.figure(figsize=(10, 6))
    for dose in doses:
        subset = df[df['Dose'] == dose]
        means = subset.groupby('Time')['Obs_Conc'].mean()
        stds = subset.groupby('Time')['Obs_Conc'].std()
        plt.errorbar(means.index, means, yerr=stds, label=f'{dose} mg', capsize=3, fmt='-o')
        
    plt.title('PK Profile: Concentration vs Time')
    plt.xlabel('Time (h)')
    plt.ylabel('Concentration (mg/L)')
    plt.legend(title='Dose')
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(output_dir, 'pk_profile.png'))
    plt.close()
    
    # 2. Response vs Time (Mean +/- SD)
    plt.figure(figsize=(10, 6))
    for dose in doses:
        subset = df[df['Dose'] == dose]
        means = subset.groupby('Time')['Obs_Response'].mean()
        stds = subset.groupby('Time')['Obs_Response'].std()
        plt.errorbar(means.index, means, yerr=stds, label=f'{dose} mg', capsize=3, fmt='-o')
        
    plt.title('PD Profile: Biomarker Response vs Time')
    plt.xlabel('Time (h)')
    plt.ylabel('Biomarker Response (units)')
    plt.legend(title='Dose')
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(output_dir, 'pd_profile.png'))
    plt.close()
    
    # 3. Hysteresis Loop (Mean Conc vs Mean Resp)
    plt.figure(figsize=(8, 8))
    for dose in doses:
        subset = df[df['Dose'] == dose]
        mean_conc = subset.groupby('Time')['Obs_Conc'].mean()
        mean_resp = subset.groupby('Time')['Obs_Response'].mean()
        plt.plot(mean_conc, mean_resp, '-o', label=f'{dose} mg')
        
    plt.title('PK/PD Hysteresis Loop')
    plt.xlabel('Concentration (mg/L)')
    plt.ylabel('Biomarker Response (units)')
    plt.legend(title='Dose')
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(output_dir, 'hysteresis.png'))
    plt.close()
    
    print(f"Plots saved to {output_dir}/")
