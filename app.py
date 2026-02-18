import streamlit as st
from analyzer import extract_text_from_pdf, calculate_similarity

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type="pdf")

job_description = st.text_area("Paste Job Description Here")

if st.button("Analyze"):
    if uploaded_file and job_description:
        resume_text = extract_text_from_pdf(uploaded_file)
        score = calculate_similarity(resume_text, job_description)
        
        st.success(f"Match Score: {score}%")
    else:
        st.warning("Please upload resume and enter job description.")
