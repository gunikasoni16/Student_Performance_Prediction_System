https://studentperformancepredictionsystem-zqpmwcbrhreqgnp7jwivsq.streamlit.app/
🎓 Student Performance Prediction System

📌 Project Overview

The Student Performance Prediction System is a Machine Learning project that predicts whether a student is likely to Pass or Fail based on academic performance and study-related factors.

The system uses a Decision Tree Classifier to make predictions from student data.

A simple Streamlit web application is also developed so that users can enter student details and get a prediction easily.

🎯 Objective

The main objective of this project is to use Machine Learning to analyze student academic information and predict the student’s result.

The project considers:

* Study Hours
* Attendance
* Previous Marks
* Assignment Marks

🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Streamlit
* VS Code

🤖 Machine Learning Algorithm

Decision Tree Classifier

The model is trained using the student dataset and learns patterns between academic factors and the final result.

📊 Dataset

The dataset contains 20 student records with the following columns:

Feature	Description
Study_Hours	Number of hours studied
Attendance	Attendance percentage
Previous_Marks	Previous examination marks
Assignment_Marks	Assignment marks
Result	Pass or Fail

The dataset is a small educational sample dataset created for this project.

🔍 Exploratory Data Analysis

Exploratory Data Analysis was performed using Pandas, Matplotlib and Seaborn.

The analysis includes:

* Dataset information
* Missing value checking
* Statistical summary
* Pass/Fail distribution
* Study Hours vs Previous Marks
* Attendance by Result
* Correlation Heatmap

📈 Model Performance

The Decision Tree Classifier achieved:

Accuracy: 100% on the test set

The test set contained 4 records, and all 4 predictions were correct.

Because the dataset contains only 20 sample records, this accuracy represents performance on this particular dataset and should not be considered a guarantee of real-world accuracy.

🌐 Streamlit Application

The project includes a Streamlit web application where the user can enter:

* Study Hours
* Attendance
* Previous Marks
* Assignment Marks

The application then predicts whether the student is likely to Pass or Fail.

📁 Project Structure

Student_Performance_Project
│
├── app.py
├── eda.py
├── train_model.py
├── student_data.csv
├── student_model.pkl
├── requirements.txt
└── README.md

▶️ How to Run the Project

1. Install the required libraries

pip install -r requirements.txt

2. Train the Machine Learning model

python train_model.py

3. Run the Streamlit application

streamlit run app.py

The application will open in the browser.

🔮 Future Scope

The project can be improved by:

* Using a larger real-world student dataset
* Comparing multiple Machine Learning algorithms
* Adding more student-related features
* Improving prediction accuracy
* Adding student performance visualizations
* Deploying the application online

👩‍💻 Project Type

MCA AI & ML Academic Project

Built using Python and Machine Learning.
