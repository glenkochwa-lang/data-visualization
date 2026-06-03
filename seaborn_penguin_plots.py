import seaborn as sns 
import matplotlib.pyplot as plt 
#print(sns.get_dataset_names())
penguin = sns.load_dataset("penguins")
#print(penguin)
#sns.scatterplot(data=penguin,x="flipper_length_mm",y="body_mass_g",hue="island")
#sns.stripplot(data=penguin,x="species",y="body_mass_g",hue="island",jitter=True,dodge=True)
## Joint plot ##
#sns.jointplot(data=penguin,x="body_mass_g",y="flipper_length_mm",kind="kde")
## Bar plot ##
sns.barplot(data=penguin,y="body_mass_g",x="species",hue="sex",palette=["blue",'green'])
plt.show()
