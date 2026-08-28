import streamlit as st
from analyzer import extract_resume_text, analyze_resume

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload your Resume",
    type=["pdf", "docx"]
)

job_description = st.text_area(
    "Paste the Job Description",
    height=250
)

if uploaded_file and job_description:
    if st.button("Analyze Resume 🚀"):
        with st.spinner("Analyzing your resume..."):
            resume_text = extract_resume_text(uploaded_file)
            result = analyze_resume(
                resume_text,
                job_description
            )

        st.success("Analysis Complete!")
        st.subheader("📊 Resume Analysis")
        st.write(result)