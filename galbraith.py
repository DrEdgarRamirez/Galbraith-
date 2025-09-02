import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Your study data: effect sizes and SEs
data = pd.DataFrame({
    'study': [
        'Jung 2014', 'Jung 2011', 'Jung 2017', 'Santas 2017', 'Valero-Pérez 2020'
    ],
    'effect_size': [-3.13, -2.0, -1.3, -0.08, -0.79],
    'standard_error': [0.31, 0.78, 0.66, 0.04, 0.4]
})

# Standardized effect (z) and precision
data['z'] = data['effect_size'] / data['standard_error']
data['precision'] = 1 / data['standard_error']

# Plot
plt.figure(figsize=(8, 6))
plt.axhline(0, color='gray', linestyle='--', linewidth=1)
plt.axhline(2, color='red', linestyle='--', linewidth=1)
plt.axhline(-2, color='red', linestyle='--', linewidth=1)

plt.scatter(data['precision'], data['z'], label='Studies')

for i in range(len(data)):
    plt.text(data['precision'][i], data['z'][i], data['study'][i], fontsize=9, ha='left')

# Regression line through origin
slope, _, _, _ = np.linalg.lstsq(
    data[['precision']], data['z'], rcond=None
)
x_vals = np.linspace(data['precision'].min(), data['precision'].max(), 100)
y_vals = slope * x_vals
plt.plot(x_vals, y_vals, color='blue', label='Summary effect')

plt.xlabel('Precision (1 / SE)')
plt.ylabel('Standardized Effect Size (z)')
plt.title('Fat Mass')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()