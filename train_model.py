import pandas as pd

data = pd.read_csv("student_data.csv")

print("First 5 students:")
print(data.head())

print("\nDataset information:")
print(data.info())

print("\nMissing values:")
print(data.isnull().sum())

X = data[["Study_Hours", "Attendance", "Previous_Marks", "Assignment_Marks"]]
y = data["Result"]

print("\nInput data:")
print(X)

print("\nTarget:")
print(y)
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)
new_student = [[7, 85, 70, 75]]

prediction = model.predict(new_student)

print("\nNew Student Prediction:", prediction[0])
import pickle 
with open ("student_model.pkl","wb") as file:
    pickle.dump(model,file)
print("\nModel saved successfully!")
from sklearn.metrics import confusion_matrix, classification_report

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))