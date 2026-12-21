import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")
df = df.dropna()
print(df.head())
print(df.info())

sns.barplot(data=df, x="day", y="total_bill", hue="sex")
plt.title("Total Bill by Day per Gender")
plt.xlabel("Day")
plt.ylabel("Total Bill")
plt.show()

sns.countplot(data=df, x="day", hue="sex")
plt.title("Count of Tips by Day per Gender")
plt.xlabel("Day")
plt.ylabel("Count")
plt.show()

sns.boxplot(data=df, x="day", y="total_bill")
plt.title("Spread of Total Bill by Day per Gender")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()

sns.stripplot(data=df, x="day", y="total_bill", jitter=True)
plt.title("Every Bill Amount per Day")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()

sns.swarmplot(data=df, x="day", y="total_bill")
plt.title("Every Bill Amount per Day")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()

sns.jointplot(data=df, x="total_bill", y="tip")
plt.suptitle("Total Bill vs Tip Amount")
plt.show()
sns.jointplot(data=df, x="total_bill", y="tip", kind="kde")
plt.suptitle("Total Bill vs Tip Amount - (KDE jointplot)")
plt.show()

sns.jointplot(data=df, x="total_bill", y="tip")
plt.suptitle("Total Bill vs Tip Amount", y=1.02)
plt.show()
sns.jointplot(data=df, x="total_bill", y="tip", kind="kde")
plt.suptitle("Total Bill vs Tip Amount - (KDE jointplot)", y=1.02)
plt.show()

sns.pointplot(data=df, x="day", y="total_bill", hue="sex")
plt.title("Average Total Bill per Day per Gender")
plt.xlabel("Day")
plt.ylabel("Average Total Bill ($)")
plt.show()

sns.lmplot(data=df, x="total_bill", y="tip")
plt.title("Total Bill vs Tip Amount - Trend Line")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip Amount ($)")
plt.show()