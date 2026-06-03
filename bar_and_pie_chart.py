import matplotlib.pyplot as plt
import numpy as np
fruits =["Banana","Apple","Guava","Passion","Mango","Avocado"]
values = np.array([2,4,5,7,9,16])
#plt.bar(fruits,values)
#plt.barh(fruits,values) # horizontal barchart
#plt.title("Food Consumption",fontsize='33',fontweight='bold')
#plt.xlabel("Food",fontsize='17',fontweight='bold')
#plt.ylabel("Quantity",fontsize='17',fontweight='bold')
#plt.show()

#Pie Chart
plt.pie(values,labels=fruits,autopct="%1.1f%%")
plt.show()
