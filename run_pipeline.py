import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from scripts.generate_data import generate_data
from src.simulate import simulate_flow
from src.visualize import generate_visualizations

def main():
    print("Starting Fluid Flow Simulation Pipeline...")
    
    print("\n[Step 1] Generating synthetic pipe conditions dataset...")
    generate_data()
    
    print("\n[Step 2] Running fluid mechanics simulation...")
    simulate_flow()
    
    print("\n[Step 3] Generating visualizations...")
    generate_visualizations()
    
    print("\nPipeline completed successfully!")

if __name__ == "__main__":
    main()
