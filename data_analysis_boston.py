import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Load dataset
red = pd.read_csv("C:/Users/Win10-20H1/Downloads/Boston (1).csv")

# Preview the first 10 rows
print(red.head(10))

# Summary statistics of 'age' column
print(red["age"].describe())

# Histogram of house prices (MEDV)
plt.figure(figsize=(8, 5))
sns.histplot(data=red, x="medv", kde=True, bins=30, color="green")
plt.title("Distribution of House Prices")
plt.xlabel("Price in $1000s")
plt.ylabel("Number of Houses")
plt.grid(True)
plt.show()

# Scatterplot: ZN vs MEDV
plt.figure(figsize=(7, 5))
sns.scatterplot(x="zn", y="medv", data=red, color="red", s=40)
plt.title("Relationship between ZN and House Price (MEDV)")
plt.xlabel("ZN (% of land over 25,000 sq.ft)")
plt.ylabel("House Price (MEDV)")
plt.grid(True)
plt.show()

# Histogram of industrial land percentage (INDUS)
plt.figure(figsize=(10, 5))
sns.histplot(red["indus"], bins=20, kde=True, color="orange")
plt.title("Distribution of INDUS (Industrial Land %)")
plt.xlabel("INDUS - Industrial Land %")
plt.ylabel("Frequency")
plt.show()

# Boxenplot of house prices by proximity to Charles River (CHAS)
plt.figure(figsize=(5, 6))
sns.boxenplot(x="chas", y="medv", data=red, palette="pastel")
plt.xticks([0, 1], ["Far from river", "By the river"])
plt.title("House Prices vs Proximity to Charles River (CHAS)")
plt.xlabel("Proximity to Charles River")
plt.ylabel("House Price (MEDV)")
plt.tight_layout()
plt.show()

# Scatterplot: NOX vs MEDV
sns.scatterplot(x="nox", y="medv", data=red, color="green")
plt.title("Relationship between NOX Concentration and House Prices")
plt.xlabel("NOX Concentration")
plt.ylabel("House Price (MEDV)")
plt.tight_layout()
plt.show()

# Histogram of number of rooms (RM)
plt.figure(figsize=(8, 5))
sns.histplot(x="rm", data=red, color="purple", bins=20, kde=True)
mean_rm = red["rm"].mean()
plt.axvline(mean_rm, color="red", linestyle='--', label=f'Mean: {mean_rm:.2f}')
plt.title("Distribution of Number of Rooms per House")
plt.xlabel("Average Number of Rooms (RM)")
plt.ylabel("Frequency")
plt.legend()
plt.show()

# Histogram of age (AGE)
plt.figure(figsize=(9, 6))
sns.histplot(data=red, x="age", color="red", bins=30, kde=True)
mean_age = red["age"].mean()
plt.axvline(mean_age, color="blue", linestyle='--', label=f"Mean: {mean_age:.2f}%")
plt.title("Distribution of Houses Built Before 1940")
plt.xlabel("Percentage of Houses Built Before 1940 (AGE)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.show()

# Calculate percentage of houses older than 50 years
old_houses = red[red["age"] > 50]
percentage_old = (len(old_houses) / len(red)) * 100
print(f"Percentage of houses older than 50 years: {percentage_old:.2f}%")
