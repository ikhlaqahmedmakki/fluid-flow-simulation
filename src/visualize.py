import os
import shutil
import pandas as pd
import matplotlib.pyplot as plt

def generate_visualizations():
    processed_path = "data/processed/simulation_results.csv"
    if not os.path.exists(processed_path):
        raise FileNotFoundError(f"Processed data file not found at {processed_path}")
        
    df = pd.read_csv(processed_path)
    
    os.makedirs("reports/charts", exist_ok=True)
    os.makedirs("images", exist_ok=True)
    
    # 1. Pressure Drop vs. Flow Velocity (scatter)
    plt.figure(figsize=(8, 6))
    plt.scatter(df["flow_velocity_m_s"], df["pressure_drop_kpa"], alpha=0.7, color="tab:blue")
    plt.title("Pressure Drop vs. Flow Velocity")
    plt.xlabel("Flow Velocity (m/s)")
    plt.ylabel("Pressure Drop (kPa)")
    plt.grid(True, linestyle="--", alpha=0.5)
    chart1_path = "reports/charts/pressure_vs_velocity.png"
    plt.savefig(chart1_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    # 2. Reynolds Number vs. Pipe Diameter (scatter)
    plt.figure(figsize=(8, 6))
    plt.scatter(df["diameter_m"], df["reynolds_number"], alpha=0.7, color="tab:orange")
    plt.title("Reynolds Number vs. Pipe Diameter")
    plt.xlabel("Pipe Diameter (m)")
    plt.ylabel("Reynolds Number")
    plt.grid(True, linestyle="--", alpha=0.5)
    chart2_path = "reports/charts/reynolds_vs_diameter.png"
    plt.savefig(chart2_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    # 3. Pressure Drop vs. Pipe Length (scatter)
    plt.figure(figsize=(8, 6))
    plt.scatter(df["length_m"], df["pressure_drop_kpa"], alpha=0.7, color="tab:green")
    plt.title("Pressure Drop vs. Pipe Length")
    plt.xlabel("Pipe Length (m)")
    plt.ylabel("Pressure Drop (kPa)")
    plt.grid(True, linestyle="--", alpha=0.5)
    chart3_path = "reports/charts/pressure_vs_length.png"
    plt.savefig(chart3_path, dpi=300, bbox_inches="tight")
    plt.close()
    
    # Copy and rename charts to images/ folder
    shutil.copy("reports/charts/pressure_vs_velocity.png", "images/pressure_vs_velocity.png")
    shutil.copy("reports/charts/reynolds_vs_diameter.png", "images/reynolds_vs_diameter.png")
    shutil.copy("reports/charts/pressure_vs_length.png", "images/pressure_vs_length.png")
    
    print("Visualizations generated and copied to images/ successfully.")

if __name__ == "__main__":
    generate_visualizations()
