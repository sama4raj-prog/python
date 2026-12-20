import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("penguins")
df = df.dropna()

print("First five rows of the dataset:")
print(df.head())
print()
print(df.info())
print()
print(df.describe())
print()
print("Unique species in the dataset:")
print(df['species'].unique())
print("Unique islands in the dataset:")
print(df['island'].unique())

sns.histplot(data=df, x="body_mass_g", bins=20, color="blue")
plt.title("Distribution of Penguin Body Mass")
plt.xlabel("Body Mass (g)")
plt.ylabel("Count")
plt.show()

sns.kdeplot(data=df, x="body_mass_g", hue="species", fill=True)
plt.title("Kernel Density Estimate of Penguin Body Mass by Species")
plt.xlabel("Body Mass (g)")
plt.show()

sns.scatterplot(data=df, x="bill_length_mm", y="bill_depth_mm", hue="species")
plt.title("Bill Length vs Bill Depth by Species")
plt.xlabel("Bill Length (mm)")
plt.ylabel("Bill Depth (mm)")
plt.show()

corr = df.corr(numeric_only=True)
print("Correlation matrix:")
print(corr)
print()

sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()