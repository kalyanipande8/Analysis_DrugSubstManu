import pandas as pd
import numpy as np
import os

def generate_data(n_batches=1200):
    np.random.seed(42)
    
    # Dates
    dates = pd.date_range(start='2023-01-01', periods=n_batches, freq='D')
    
    # Process Parameters (CPPs)
    # Target Temp: 60C. 
    reaction_temp = np.random.normal(loc=60, scale=2, size=n_batches)
    
    # Target Pressure: 1.5 bar
    reaction_pressure = np.random.normal(loc=1.5, scale=0.1, size=n_batches)
    
    # Target pH: 7.0
    ph = np.random.normal(loc=7.0, scale=0.2, size=n_batches)
    
    # Stirring Speed: 200 rpm
    stirring_speed = np.random.normal(loc=200, scale=10, size=n_batches)
    
    # Raw Material Attribute
    raw_material_purity = np.random.uniform(low=98.0, high=99.9, size=n_batches)
    
    # Critical Quality Attributes (CQAs) generation with relationships
    
    # Yield: Optimal at 60C. Drops off as we move away. 
    # Also positively correlated with Raw Material Purity.
    # Base yield 90%.
    yield_val = 90 - 0.5 * (reaction_temp - 60)**2 + 0.5 * (raw_material_purity - 98) + np.random.normal(0, 1, n_batches)
    yield_val = np.clip(yield_val, 0, 100)
    
    # Impurity Level: Increases with Temperature.
    # Base impurity 0.5%.
    impurity_level = 0.5 + 0.05 * (reaction_temp - 55) + np.random.normal(0, 0.05, n_batches)
    impurity_level = np.clip(impurity_level, 0, 100)
    
    # Final Purity
    final_purity = 100 - impurity_level
    
    df = pd.DataFrame({
        'Batch_ID': [f'BATCH_{i:04d}' for i in range(n_batches)],
        'Date': dates,
        'Reaction_Temperature': reaction_temp,
        'Reaction_Pressure': reaction_pressure,
        'pH': ph,
        'Stirring_Speed': stirring_speed,
        'Raw_Material_Purity': raw_material_purity,
        'Yield': yield_val,
        'Impurity_Level': impurity_level,
        'Final_Purity': final_purity
    })
    
    # Introduce a "process drift" over time in pH to simulate equipment wear or calibration drift
    # In the last 200 batches, pH starts drifting up
    df.loc[1000:, 'pH'] += np.linspace(0, 0.5, 200)
    
    # This drift might slightly affect yield in the later batches
    df.loc[1000:, 'Yield'] -= np.linspace(0, 2, 200)

    return df

if __name__ == "__main__":
    print("Generating synthetic manufacturing data...")
    df = generate_data()
    
    output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'manufacturing_data.csv')
    df.to_csv(output_path, index=False)
    print(f"Data saved to {output_path}")
