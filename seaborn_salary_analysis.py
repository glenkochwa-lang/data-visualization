import pandas as pd
import seaborn as sns 
import matplotlib.pyplot as plt
data = {
    "age": [20,22,25,27,29,31,33,35,37,40],
    "salary": [20000,25000,27000,30000,32000,35000,37000,40000,42000,45000],
    "experience": [1,2,2,3,4,5,6,7,8,9],
    "hours_study": [2,3,4,4,5,6,6,7,8,9],
    "projects": [1,1,2,2,3,3,4,4,5,5],
    "passed": [0,0,0,1,1,1,1,1,1,1]
}

df = pd.DataFrame(data)
#print(df)
sns.set_style("whitegrid")
#sns.histplot(data=data,x="salary",bins=5)
sns.boxplot(x=df["salary"])
sns.scatterplot()
plt.show()
