

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("systolic_bp_by_age.csv")

plt.figure(figsize=(10, 6))
sns.boxplot(data=df, y="age_group", x="systolic_bp", hue="age_group", palette="pastel")

plt.title("Distribution of Systolic Blood Pressure by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Systolic Blood Pressure (mmHg)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()
