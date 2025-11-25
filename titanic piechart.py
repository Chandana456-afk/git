import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("titanic.csv") 
survival_count = df['Survived'].value_counts()
labels = ['Not Survived', 'Survived']
sizes = survival_count.values.tolist()

plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=['lightcoral', 'lightgreen'])
plt.title("Pie: Survival Distribution")
plt.axis('equal')
plt.show()
