import seaborn as sns 
import matplotlib.pyplot as plt
import pandas as pd
penguin = sns.load_dataset("penguins")
#print(penguin.isna().sum())
#sns.scatterplot(data= penguin,x="species",y="body_mass_g",hue="island",style="sex",alpha=0.3)
#plt.show()
## strip plot ##
#sns.stripplot(data= penguin,x="species",y="body_mass_g",hue="island",dodge= True)
#plt.show()

## swarmplot ##
#sns.swarmplot(data= penguin,x="species",y="body_mass_g",hue="island",dodge= True)
#plt.show()

# Histogram#
#sns.set_context("talk")
#sns.histplot(data=penguin,x="body_mass_g",hue="sex",multiple="stack")

#plt.show()

#regression plot##
sns.regplot(data= penguin,x="body_mass_g",y="flipper_length_mm")
plt.show()