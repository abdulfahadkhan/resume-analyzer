import os
import PyPDF2
from docx import Document
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def extract_resume_text(uploaded_file):
    text = ""

    if uploaded_file.name.endswith(".pdf"):
        pdf_reader = PyPDF2.PdfReader(uploaded_file)

        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    elif uploaded_file.name.endswith(".docx"):
        document = Document(uploaded_file)

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    return text


def analyze_resume(resume_text, job_description):

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze this resume against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Provide:

1. ATS SCORE (0-100)
2. MATCHING SKILLS
3. MISSING SKILLS
4. EXPERIENCE ANALYSIS
5. KEYWORD SUGGESTIONS
6. RESUME IMPROVEMENT SUGGESTIONS

Be specific and helpful.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content