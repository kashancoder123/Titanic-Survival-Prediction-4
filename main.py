import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Titanic dataset (available in seaborn by default)
titanic = sns.load_dataset('titanic')

# Group data: survival rate by age
survival_by_age = titanic.groupby('age')['survived'].mean().reset_index()

# Line plot using seaborn
plt.figure(figsize=(10, 6))
sns.lineplot(x="age", y="survived", data=survival_by_age, marker='o')

plt.title("Titanic Survival Rate by Age", fontsize=14)
plt.xlabel("Age")
plt.ylabel("Survival Rate")
plt.grid(True)
plt.show()