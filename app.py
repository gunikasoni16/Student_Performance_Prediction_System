import streamlit as st
import pickle

with open("student_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Student Performance Prediction System")
st.write("Enter student details to predict the result.")

study_hours = st.number_input("Study Hours", min_value=0.0, max_value=24.0, value=5.0)
attendance = st.number_input("Attendance (%)", min_value=0.0, max_value=100.0, value=75.0)
previous_marks = st.number_input("Previous Marks", min_value=0.0, max_value=100.0, value=60.0)
assignment_marks = st.number_input("Assignment Marks", min_value=0.0, max_value=100.0, value=65.0)

if st.button("Predict Result"):
    new_student = [[study_hours, attendance, previous_marks, assignment_marks]]
    prediction = model.predict(new_student)

    st.success("Predicted Result: " + prediction[0])