import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("student_data.csv")

print("Dataset:")
print(data)

print("\nDataset Shape:")
print(data.shape)

print("\nDataset Information:")
print(data.info())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nStatistical Summary:")
print(data.describe())

print("\nResult Count:")
print(data["Result"].value_counts())

plt.figure(figsize=(6, 4))
sns.countplot(x="Result", data=data)
plt.title("Pass and Fail Students")
plt.xlabel("Result")
plt.ylabel("Number of Students")
plt.show()
plt.figure(figsize=(7, 5))
sns.scatterplot(
    x="Study_Hours",
    y="Previous_Marks",
    hue="Result",
    data=data
)
plt.title("Study Hours vs Previous Marks")
plt.xlabel("Study Hours")
plt.ylabel("Previous Marks")
plt.show()

plt.figure(figsize=(7, 5))
sns.boxplot(
    x="Result",
    y="Attendance",
    data=data
)
plt.title("Attendance by Result")
plt.xlabel("Result")
plt.ylabel("Attendance (%)")
plt.show()

plt.figure(figsize=(7, 5))
sns.heatmap(
    data[["Study_Hours", "Attendance", "Previous_Marks", "Assignment_Marks"]].corr(),
    annot=True
)
plt.title("Correlation Heatmap")
plt.show()