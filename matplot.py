import matplotlib.pyplot as plt

# Sample data
ages = [18, 19, 20, 18, 21, 22, 19, 20, 21, 18,
        23, 22, 19, 20, 21, 18, 22, 23, 20, 19]

# Create histogram
plt.hist(ages, bins=6, color='skyblue', edgecolor='black')

# Add title and labels
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

# Display grid
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Display histogram
plt.show()
