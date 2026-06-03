import seabor as sns
import numpy as np
import matplotlib.pyplot as plt

x = np.array([1,2,4,5,7,10])
y = np.array([20,50,44,78,90,100])
sns.scatterplot(x=x,y=y)
sns.set_theme(style="darkgrid")
sns.color_palette()
plt.show()
