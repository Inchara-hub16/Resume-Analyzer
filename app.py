import streamlit as st
from PyPDF2 import PdfReader

st.title("Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

role = st.selectbox(
    "Choose Role",
    [
        "python developer",
        "frontend developer",
        "data scientist"
    ]
)

if st.button("Analyze"):

    if uploaded_file is None:
        st.error("Please upload a PDF first")

    else:
        # Read PDF
        reader = PdfReader(uploaded_file)

        st.write("Pages:", len(reader.pages))

        # Extract text
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        # Show extracted text (optional)
        with st.expander("View Extracted Resume Text"):
            st.write(text)

        # Skills database
        skills = {
            "python developer": ["Python", "SQL", "Git"],
            "frontend developer": ["HTML", "CSS", "JavaScript", "React"],
            "data scientist": ["Python", "Pandas", "NumPy", "Machine Learning"]
        }

        selected_skills = skills[role]

        text = text.lower()

        found_count = 0
        missing_skills = []

        # Skill matching
        for skill in selected_skills:
            if skill.lower() in text:
                found_count += 1
            else:
                missing_skills.append(skill)

        total_skill = len(selected_skills)

        score = (found_count / total_skill) * 100

        # Results
        st.success(f"Resume Score: {round(score, 2)}%")

        st.progress(score / 100)

        st.write(f"Skills Found: {found_count}/{total_skill}")

        st.subheader("Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.write(f"❌ {skill}")
        else:
            st.success("No skills missing!")

        # Recommendations
        st.subheader("Recommendation")

        if score >= 80:
            st.success("Excellent match for this role.")
        elif score >= 50:
            st.warning("Good match, but improve the missing skills.")
        else:
            st.error("Needs improvement. Focus on learning the missing skills.")

           


