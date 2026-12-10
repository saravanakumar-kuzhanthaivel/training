
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Grade Manager",
    page_icon="🎓",
    layout="wide"
)

# Initialize session state
defaults = {
    "students": [],
    "form_error": "",
    "success_message": "",
    "student_name": "",
    "student_marks": 0.0
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "E"


def add_student():
    name = st.session_state.student_name.strip()
    marks = st.session_state.student_marks

    if not name:
        st.session_state.form_error = "Please enter a student name."
        st.session_state.success_message = ""
    elif marks < 0 or marks > 100:
        st.session_state.form_error = (
            "Invalid mark. Please enter a value between 0 and 100."
        )
        st.session_state.success_message = ""
    else:
        st.session_state.students.append({
            "name": name,
            "marks": marks,
            "grade": get_grade(marks)
        })
        st.session_state.form_error = ""
        st.session_state.success_message = f"{name} added successfully!"
        # Clear both input fields after a valid submission.
        st.session_state.student_name = ""
        st.session_state.student_marks = 0.0


# ---------------- UI STYLING ----------------

st.markdown("""
<style>
    .block-container {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    div[data-testid="stMetric"] {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 14px 16px;
    }
    div[data-testid="stForm"] {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 1.25rem 1.4rem;
    }
    div.stButton > button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 2.7rem;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- DASHBOARD ----------------

st.markdown(
    "<h1 style='text-align:center; color:#1E3A8A;'>🎓 Grade Manager</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center; color:#64748B;'>Student Performance Management System</p>",
    unsafe_allow_html=True
)

students = st.session_state.students

if students:
    marks_list = [student["marks"] for student in students]
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", len(students))
    col2.metric("Highest Mark", f"{max(marks_list):.2f}")
    col3.metric("Average Mark", f"{sum(marks_list) / len(marks_list):.2f}")
    col4.metric("Lowest Mark", f"{min(marks_list):.2f}")
else:
    st.info("No student records available. Add your first student below.")

st.divider()


# ---------------- ADD STUDENT ----------------

left, center, right = st.columns([1, 2, 1])

with center:
    st.subheader("Add New Student")

    with st.form("student_form"):
        st.text_input(
            "Student Name",
            placeholder="Enter student name",
            key="student_name"
        )

        st.number_input(
            "Student Mark",
            min_value=-1000000.0,
            max_value=1000000.0,
            step=0.5,
            key="student_marks"
        )

        # Show validation directly below the marks input.
        if st.session_state.form_error:
            st.error(st.session_state.form_error)

        st.form_submit_button(
            "➕ Add Student",
            use_container_width=True,
            type="primary",
            on_click=add_student
        )

    if st.session_state.success_message:
        st.success(st.session_state.success_message)

st.divider()


# ---------------- STUDENT RESULTS ----------------

st.subheader("Student Results")

students = st.session_state.students

if students:
    df = pd.DataFrame(students)
    df.index = range(1, len(df) + 1)
    df.index.name = "S.No"

    df = df.rename(columns={
        "name": "Student Name",
        "marks": "Mark",
        "grade": "Grade"
    })

    st.dataframe(df, use_container_width=True)

    marks_list = [student["marks"] for student in students]

    highest = max(marks_list)
    average = sum(marks_list) / len(marks_list)
    lowest = min(marks_list)

    col1, col2, col3 = st.columns(3)
    col1.metric("Highest Mark", f"{highest:.2f}")
    col2.metric("Average Mark", f"{average:.2f}")
    col3.metric("Lowest Mark", f"{lowest:.2f}")
else:
    st.info("Student data will appear here after adding students.")
