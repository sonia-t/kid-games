
# %% [markdown]
# # Random Points Scatter Plot
# 
# Generate 10 random x,y pairs and plot them on a scatter plot.

# %%
# Import required libraries
import numpy as np
import matplotlib.pyplot as plt

# %%
# Generate 10 random x,y pairs
np.random.seed(42)  # For reproducible results
x_coords = np.random.rand(10) * 10  # Random x values between 0 and 10
y_coords = np.random.rand(10) * 10  # Random y values between 0 and 10

# %%
# Print the coordinates
print("Generated points:")
for i, (x, y) in enumerate(zip(x_coords, y_coords)):
    print(f"Point {i+1}: ({x:.2f}, {y:.2f})")

# %%
# Create the scatter plot
plt.figure(figsize=(8, 6))
plt.scatter(x_coords, y_coords, color='blue', s=100, alpha=0.7, edgecolors='black')

# Add labels and title
plt.xlabel('X Coordinate')
plt.ylabel('Y Coordinate')
plt.title('Scatter Plot of 10 Random Points')
plt.grid(True, alpha=0.3)

# Add point labels
for i, (x, y) in enumerate(zip(x_coords, y_coords)):
    plt.annotate(f'P{i+1}', (x, y), xytext=(5, 5), textcoords='offset points')

# %%
# Display the plot
plt.tight_layout()
plt.show()

# %%
# Print summary statistics
print(f"\nSummary:")
print(f"X range: {x_coords.min():.2f} to {x_coords.max():.2f}")
print(f"Y range: {y_coords.min():.2f} to {y_coords.max():.2f}")
print(f"Mean X: {x_coords.mean():.2f}")
print(f"Mean Y: {y_coords.mean():.2f}")
