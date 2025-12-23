import numpy as np

def pk_pd_model(y, t, params):
    """
    Two-compartment PK model coupled with an indirect response PD model (Inhibition).
    
    State variables y:
    y[0] = Ac: Amount of drug in central compartment (mg)
    y[1] = Ap: Amount of drug in peripheral compartment (mg)
    y[2] = R:  Response (biomarker level)
    
    Parameters params:
    CL:   Clearance (L/h)
    Vc:   Volume of central compartment (L)
    Q:    Inter-compartmental clearance (L/h)
    Vp:   Volume of peripheral compartment (L)
    Kin:  Production rate of response (units/h)
    Kout: Degradation rate of response (1/h)
    Imax: Maximum inhibition (fraction, 0-1)
    IC50: Concentration for 50% inhibition (mg/L)
    """
    Ac, Ap, R = y
    
    CL, Vc, Q, Vp, Kin, Kout, Imax, IC50 = params
    
    # Calculate concentration in central compartment
    Cc = Ac / Vc
    
    # PK Equations (Two-compartment)
    # dAc/dt = - (CL/Vc)*Ac - (Q/Vc)*Ac + (Q/Vp)*Ap
    dAc_dt = -(CL/Vc)*Ac - (Q/Vc)*Ac + (Q/Vp)*Ap
    
    # dAp/dt = (Q/Vc)*Ac - (Q/Vp)*Ap
    dAp_dt = (Q/Vc)*Ac - (Q/Vp)*Ap
    
    # PD Equation (Indirect Response Model, Inhibition of production)
    # Inhibition function I(C) = Imax * C / (IC50 + C)
    # dR/dt = Kin * (1 - I(C)) - Kout * R
    inhibition = Imax * Cc / (IC50 + Cc)
    dR_dt = Kin * (1 - inhibition) - Kout * R
    
    return [dAc_dt, dAp_dt, dR_dt]
