import pandas as pd
import matplotlib.pyplot as plt
# Load the IRIS dataset
df = pd.read_csv("IRIS.csv")
# ----------------------------
# 1. Bar Chart: Count of each species
# ----------------------------
species_count = df['species'].value_counts()
langs = species_count.index.tolist()
students = species_count.values.tolist()

plt.figure(figsize=(6, 4))
plt.bar(langs, students, color='green')
plt.title("Bar: Count of Each Iris Species")
plt.xlabel("Species")
plt.ylabel("Count")
plt.show()

