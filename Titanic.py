import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
a = sns.load_dataset("titanic")
plt.figure(figsize=(10,5))
sns.scatterplot(data=a, x="fare", y="age", hue="pclass", size="fare", style="sex" , alpha=0.5)
plt.xlabel("Fare")
plt.ylabel("Age")
plt.title("Age & Fair Comparison Chart")
plt.show()
