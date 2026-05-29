import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("titan.csv")

# Style
sns.set_style("whitegrid")

# Age Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['Age'].dropna(), bins=30)

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")

plt.savefig("age_distribution.png")
plt.show()

# Passenger Class Count
plt.figure(figsize=(6,4))
sns.countplot(x='Pclass', data=df)

plt.title("Passenger Class Count")
plt.xlabel("Class")
plt.ylabel("Passengers")

plt.savefig("passenger_class.png")
plt.show()

# Fare Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['Fare'], bins=30)

plt.title("Fare Distribution")
plt.xlabel("Fare")
plt.ylabel("Count")

plt.savefig("fare_distribution.png")
plt.show()