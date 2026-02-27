import streamlit as st
import database as db

# Create table when app starts
db.create_table()

st.title("🎓 Student Management System")

menu = ["Add Student", "View Students", "Delete Student"]
choice = st.sidebar.selectbox("Select Option", menu)

# ADD STUDENT
if choice == "Add Student":
    st.subheader("Add New Student")

    name = st.text_input("Enter Student Name")
    age = st.number_input("Enter Age", min_value=1, max_value=100)
    course = st.text_input("Enter Course")

    if st.button("Add Student"):
        if name and course:
            db.add_student(name, age, course)
            st.success("Student added successfully!")
        else:
            st.error("Please fill all fields")

# VIEW STUDENTS
elif choice == "View Students":
    st.subheader("Student Records")

    students = db.get_students()
    st.table(students)

# DELETE STUDENT
elif choice == "Delete Student":
    st.subheader("Delete Student Record")

    students = db.get_students()
    student_ids = [student[0] for student in students]

    if student_ids:
        selected_id = st.selectbox("Select Student ID", student_ids)

        if st.button("Delete Student"):
            db.delete_student(selected_id)
            st.success("Student deleted successfully!")
    else:
        st.info("No student records found")