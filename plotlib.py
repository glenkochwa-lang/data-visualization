import matplotlib.pyplot as plt
import numpy as np

x = np.array([0,1,2,3,4,5])
y = np.array([5,10,15,20,25,30])
plt.plot(x,y,marker='*',mfc='blue',color='black',linewidth=4)
plt.title("Average Distribution",fontsize=33)
plt.xlabel("Height",fontsize=15)
plt.ylabel("Weight",fontsize=15)
plt.grid()
plt.show()