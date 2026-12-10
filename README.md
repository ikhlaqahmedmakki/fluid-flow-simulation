# Fluid Flow Simulation

This project simulates fluid flow and pressure drop in pipe systems.

## What It Does
It generates synthetic pipe conditions and fluid properties.
Then it computes Reynolds numbers, friction factors, and pressure drops.
Finally, it outputs processed data and charts.

## Numerical Model
- Reynolds Number: $Re = \frac{\rho \cdot v \cdot D}{\mu}$
- Laminar Friction Factor: $f = \frac{64}{Re}$
- Turbulent Friction Factor (Swamee-Jain): $f = \frac{0.25}{\left[\log_{10}\left(\frac{\epsilon}{3.7D} + \frac{5.74}{Re^{0.9}}\right)\right]^2}$
- Pressure Drop (Darcy-Weisbach): $\Delta P = f \cdot \frac{L}{D} \cdot \frac{\rho \cdot v^2}{2}$

## Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib

## How to Run It
1. Create a virtual environment and activate it.
2. Install the required packages using pip install -r requirements.txt.
3. Run python run_pipeline.py.

## Dataset Note
The dataset used in this project is synthetic and generated for demonstration purposes.

## Charts

![Pressure vs Velocity](images/pressure_vs_velocity.png)

![Reynolds vs Diameter](images/reynolds_vs_diameter.png)

![Pressure vs Length](images/pressure_vs_length.png)
