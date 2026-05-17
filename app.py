import streamlit as st
import pdfplumber
st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.set_page_config(page_title="AI Resume Analyzer")

st.title("AI Resume Analyzer")
st.write("Upload your resume for analysis")

uploaded_file = st.file_uploader(
    "Choose a Resume PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted

    st.subheader("Extracted Resume Text")
    st.write(text[:5000])

    skills = [
        "python",
        "sql",
        "machine learning",
        
        "data analysis",
        "tensorflow",
        "excel",
        "power bi",
        "java",
        "c++",
        "communication"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    st.subheader("Detected Skills")

    if found_skills:
        st.success(", ".join(found_skills))
    else:
        st.warning("No matching skills found")
        score = len(found_skills) * 10

if score > 100:
    score = 100

st.subheader("ATS Score")
st.progress(score / 100)
st.write(f"ATS Score: {score}/100")
score = len(found_skills) * 10

career = "Unknown"

if "python" in found_skills and "sql" in found_skills:
    career = "Data Analyst"

elif "machine learning" in found_skills:
    career = "Machine Learning Engineer"

elif "excel" in found_skills:
    career = "Business Analyst"

st.subheader("Recommended Career")
st.success(career)
recommended_skills = [
    "python",
    "sql",
    "machine learning",
    "git",
    "communication"
]

missing = []

for skill in recommended_skills:
    if skill not in found_skills:
        missing.append(skill)

st.subheader("Missing Skills")

if missing:
    st.warning(", ".join(missing))