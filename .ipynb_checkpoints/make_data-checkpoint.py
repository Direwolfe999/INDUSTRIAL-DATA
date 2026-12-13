import pandas as pd
import numpy as np

# Create 100 fake rows of production data
np.random.seed(42) # This just makes sure you get the same random numbers every time
data = {
    'Machine_ID': np.random.choice(['M-01', 'M-02', 'M-03'], 100),
    'Shift': np.random.choice(['Day', 'Night'], 100),
    'Units_Produced': np.random.randint(50, 150, 100),
    'Defects': np.random.randint(0, 10, 100),
    'Temperature_C': np.random.uniform(60.0, 95.0, 100).round(1)
}

df = pd.DataFrame(data)
df.to_csv('factory_data.csv', index=False)
print("Data generated successfully! File saved as factory_data.csv")
