import seaborn as sns 
import matplotlib.pyplot as plt
import pandas as pd
#print(sns.get_dataset_names())
penguin = sns.load_dataset('penguins')
#print(penguin.head())
#print(penguin["species"].value_counts())
sns.set_style("ticks")

print(sns.scatterplot(data=penguin,x="flipper_length_mm",y="body_mass_g",hue="island",palette="Dark2"))
sns.despine()
sns.set_context("talk")
plt.title("Distribution")
plt.show()