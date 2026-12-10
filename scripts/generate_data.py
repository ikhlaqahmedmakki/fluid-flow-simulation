import os
import numpy as np
import pandas as pd

def generate_data():
    np.random.seed(42)
    n_rows = 100
    
    pipe_id = [f"PIPE_{i:03d}" for i in range(1, n_rows + 1)]
    diameter_m = np.random.uniform(0.05, 0.5, n_rows)
    length_m = np.random.uniform(10.0, 200.0, n_rows)
    fluid_density_kg_m3 = np.random.uniform(800.0, 1050.0, n_rows)
    fluid_viscosity_pa_s = np.random.uniform(0.0005, 0.002, n_rows)
    inlet_pressure_kpa = np.random.uniform(100.0, 500.0, n_rows)
    temperature_c = np.random.uniform(15.0, 80.0, n_rows)
    
    df = pd.DataFrame({
        "pipe_id": pipe_id,
        "diameter_m": diameter_m,
        "length_m": length_m,
        "fluid_density_kg_m3": fluid_density_kg_m3,
        "fluid_viscosity_pa_s": fluid_viscosity_pa_s,
        "inlet_pressure_kpa": inlet_pressure_kpa,
        "temperature_c": temperature_c
    })
    
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/pipe_conditions.csv", index=False)
    print("Dataset generated successfully at data/raw/pipe_conditions.csv")

if __name__ == "__main__":
    generate_data()
