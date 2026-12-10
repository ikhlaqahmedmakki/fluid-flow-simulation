import os
import numpy as np
import pandas as pd

def simulate_flow():
    raw_path = "data/raw/pipe_conditions.csv"
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Raw data file not found at {raw_path}")
        
    df = pd.read_csv(raw_path)
    
    # Estimate a synthetic volumetric flow rate or velocity based on inlet pressure and diameter
    # Flow Velocity (m/s) proportional to pressure drop potential and diameter
    velocity_m_s = np.sqrt(2.0 * df["inlet_pressure_kpa"] * 1000.0 / df["fluid_density_kg_m3"]) * np.random.uniform(0.1, 0.3, len(df))
    
    # Reynolds Number: Re = (density * velocity * diameter) / viscosity
    reynolds_number = (df["fluid_density_kg_m3"] * velocity_m_s * df["diameter_m"]) / df["fluid_viscosity_pa_s"]
    
    # Friction Factor using Swamee-Jain approximation for Darcy friction factor f
    # Assuming relative roughness epsilon / D = 0.0001
    epsilon_d = 0.0001
    friction_factor = np.zeros_like(reynolds_number)
    
    for i, re in enumerate(reynolds_number):
        if re < 2300:
            # Laminar flow friction factor: f = 64 / Re
            friction_factor[i] = 64.0 / max(re, 1.0)
        else:
            # Swamee-Jain equation for turbulent flow
            term = (epsilon_d / 3.7) + (5.74 / (re**0.9))
            friction_factor[i] = 0.25 / (np.log10(term)**2)
            
    # Pressure Drop using Darcy-Weisbach equation: delta_P = f * (L / D) * (density * v^2 / 2) (in Pascals)
    pressure_drop_pa = friction_factor * (df["length_m"] / df["diameter_m"]) * (df["fluid_density_kg_m3"] * (velocity_m_s**2) / 2.0)
    pressure_drop_kpa = pressure_drop_pa / 1000.0
    
    # Determine flow regime
    regime = []
    for re in reynolds_number:
        if re < 2300:
            regime.append("Laminar")
        elif re < 4000:
            regime.append("Transitional")
        else:
            regime.append("Turbulent")
            
    df["flow_velocity_m_s"] = velocity_m_s
    df["reynolds_number"] = reynolds_number
    df["friction_factor"] = friction_factor
    df["pressure_drop_kpa"] = pressure_drop_kpa
    df["flow_regime"] = regime
    
    os.makedirs("data/processed", exist_ok=True)
    processed_path = "data/processed/simulation_results.csv"
    df.to_csv(processed_path, index=False)
    print(f"Simulation results saved to {processed_path}")

if __name__ == "__main__":
    simulate_flow()
