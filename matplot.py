import matplotlib.pyplot as plt
import numpy as np
x = np.array([2020,2022,2024,2026,2028,2030])
y = np.array([1,2,3,4,5,6])
y2 = np.array([12,17,20,25,6,18])
line_style =dict(marker='*',markerfacecolor='cyan',mec='purple',linestyle='solid',linewidth=4)
plt.plot(x,y,color='yellow',**line_style)
plt.plot(x,y2,color='blue',**line_style)
plt.title("Class Size",fontsize=33,family="Agency fb",fontweight='bold',color='pink')
plt.xlabel("Distance",color='blue',fontsize=20,fontweight='bold')
plt.ylabel("Age",color='blue',fontsize=20,fontweight='bold')
plt.tick_params(axis='both',colors='purple')
plt.show()
