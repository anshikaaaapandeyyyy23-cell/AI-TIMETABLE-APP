import streamlit as st
import random
from fpdf import FPDF
from io import BytesIO

st.title("🧠 AI Weekly Time Table Generator")

# Initialize session state
if "timetable" not in st.session_state:
    st.session_state.timetable = None

# Inputs
subjects = st.text_input("Enter subjects (comma separated)")
hours = st.number_input("Hours per day", min_value=1, max_value=10)

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

# Generate timetable
if st.button("Generate Timetable"):
    if subjects.strip() == "":
        st.warning("Please enter subjects!")
    else:
        subject_list = [s.strip() for s in subjects.split(",") if s.strip() != ""]

        timetable = {}
        previous_subject = None

        for day in days:
            day_schedule = []
            for i in range(hours):
                choices = [s for s in subject_list if s != previous_subject]
                if not choices:
                    choices = subject_list

                subject = random.choice(choices)
                previous_subject = subject
                day_schedule.append(subject)

            timetable[day] = day_schedule

        st.session_state.timetable = timetable

# Show timetable
if st.session_state.timetable:
    st.subheader("📅 Weekly Time Table")

    for day, subjects in st.session_state.timetable.items():
        st.write(f"### {day}")
        for i, sub in enumerate(subjects):
            st.write(f"Hour {i+1}: {sub}")

    # Create PDF
    def create_pdf(timetable):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        pdf.cell(200, 10, txt="Weekly Time Table", ln=True)

        for day, subjects in timetable.items():
            pdf.cell(200, 10, txt=f"{day}:", ln=True)
            for i, sub in enumerate(subjects):
                pdf.cell(200, 10, txt=f"Hour {i+1}: {sub}", ln=True)

        pdf_output = pdf.output(dest='S').encode('latin-1')
        return pdf_output

    pdf_data = create_pdf(st.session_state.timetable)

    st.download_button(
        label="📄 Download PDF",
        data=pdf_data,
        file_name="timetable.pdf",
        mime="application/pdf"
    )