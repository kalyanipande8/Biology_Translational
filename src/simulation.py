import numpy as np
from scipy.integrate import odeint
from src.model import pk_pd_model

def run_simulation(params, t_eval, initial_conditions):
    """
    Runs the PK/PD simulation.
    
    Args:
        params (list/array): [CL, Vc, Q, Vp, Kin, Kout, Imax, IC50]
        t_eval (array): Time points to evaluate
        initial_conditions (list/array): [Ac0, Ap0, R0]
        
    Returns:
        dict: Dictionary containing time, Ac, Ap, Cc, and R
    """
    
    solution = odeint(pk_pd_model, initial_conditions, t_eval, args=(params,))
    
    Ac = solution[:, 0]
    Ap = solution[:, 1]
    R = solution[:, 2]
    
    # Calculate concentration
    Vc = params[1]
    Cc = Ac / Vc
    
    return {
        'time': t_eval,
        'Ac': Ac,
        'Ap': Ap,
        'Cc': Cc,
        'R': R
    }

def simulate_population(n_subjects, dose_levels, time_points, base_params, variability=0.2):
    """
    Simulates a population of subjects with random variability in parameters.
    
    Args:
        n_subjects (int): Number of subjects per dose level
        dose_levels (list): List of doses (mg)
        time_points (array): Time points for observation
        base_params (list): Mean parameter values
        variability (float): CV for log-normal parameter distribution
        
    Returns:
        pandas.DataFrame: Simulated dataset
    """
    import pandas as pd
    
    results = []
    
    # Unpack base parameters
    CL, Vc, Q, Vp, Kin, Kout, Imax, IC50 = base_params
    
    subject_id = 1
    
    for dose in dose_levels:
        for _ in range(n_subjects):
            # Generate individual parameters (Log-normal distribution)
            # We apply variability to PK parameters, maybe less to PD
            p_ind = np.array(base_params) * np.exp(np.random.normal(0, variability, len(base_params)))
            
            # Ensure Imax is between 0 and 1
            p_ind[6] = min(max(p_ind[6], 0), 1) 
            
            # Initial conditions
            # Assume steady state for Response: dR/dt = 0 => Kin * (1-0) - Kout * R = 0 => R0 = Kin/Kout
            # IV Bolus: Ac0 = Dose
            R0 = p_ind[4] / p_ind[5]
            y0 = [dose, 0, R0]
            
            sim_res = run_simulation(p_ind, time_points, y0)
            
            # Add noise to measurements
            conc_noise = np.random.normal(0, 0.1 * np.max(sim_res['Cc']), len(time_points)) # Additive noise
            resp_noise = np.random.normal(0, 0.05 * np.max(sim_res['R']), len(time_points))
            
            obs_conc = np.maximum(sim_res['Cc'] + conc_noise, 0)
            obs_resp = np.maximum(sim_res['R'] + resp_noise, 0)
            
            for t, c, r in zip(time_points, obs_conc, obs_resp):
                results.append({
                    'SubjectID': subject_id,
                    'Dose': dose,
                    'Time': t,
                    'Obs_Conc': c,
                    'Obs_Response': r,
                    'True_Conc': sim_res['Cc'][list(time_points).index(t)], # Simplified lookup
                    'True_Response': sim_res['R'][list(time_points).index(t)]
                })
            
            subject_id += 1
            
    return pd.DataFrame(results)
