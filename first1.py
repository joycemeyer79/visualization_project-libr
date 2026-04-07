import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data={
    "name":["Thota lokesh","Joyce Meyer","priyanka","mayuri","harsha"],
    "math":[85,90,60,70,88],
    "science":[80,90,95,60,75],
    "english":[78,88,55,90,72]
}
df=pd.DataFrame(data)
df['average']=df[['math','science','english']].mean(axis=1)
topper=df.loc[df['average'].idxmax()]
subject_avd=df[['math','science','english',]].mean()
weak_subject=subject_avd.idxmin()
print("student data:\n",df)
print("\ntopper:\n",topper)
print("\n weak subject:",weak_subject)
plt.figure()
sns.barplot(x='name',y='average',data=df)
plt.title("student average marks")
plt.show()
df.set_axis("name")[['math','science','english']].plot(kind='bar')
plt.title("subject-wise marks")
plt.ylabel("marks")
plt.figure()
sns.heatmap(df.set_index("name"),annot=True)
plt.title("marks heatmap")
plt.show()
plt.figure()
sns.histplot(df['average'])
plt.title("average marks distribution")
plt.show()