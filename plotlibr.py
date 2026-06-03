import numpy as np 
import matplotlib.pyplot as plt
ages = np.random.normal(20,1,30) 

plt.hist(ages,color='red')
plt.show()