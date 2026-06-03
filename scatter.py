import matplotlib.pyplot as plt
x1 = [0,1,2,3,4,5,6,7,8,9,10]
y1 = [55,60,65,70,75,80,85,90,100,105,110]
x2 = [2,1,4,5,6,7,10]
y2 = [55,85,90,100,105,110,130]
plt.xlabel("Hours studied")
plt.ylabel("Marks")
plt.title("Distribution",fontsize=30)
plt.scatter(x1,y1,label='Class A')
plt.scatter(x2,y2,label='Class B')
plt.legend()
plt.show()