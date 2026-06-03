import seabor as sns
import matplotlib.pyplot as plt

# Set the default aesthetic style for all plots
sns.set_theme()

# Load a built-in dataset
tips = sns.load_dataset("tips")
#print(tips.head())
#sns.scatterplot(data=tips, x="total_bill", y="tip",hue="smoker", style="time")
#plt.show()
sns.boxplot(data=tips, x="day", y="total_bill", palette="Set2")
plt.show()