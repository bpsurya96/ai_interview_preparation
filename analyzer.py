import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Please set GEMINI_API_KEY in your .env file")

genai.configure(api_key=API_KEY)

# Choose a supported model name
MODEL_NAME = "gemini-2.5-flash"
model = genai.GenerativeModel(MODEL_NAME)

def _call_gemini(prompt, max_output_tokens=800):
    """
    Centralized call — returns string text response.
    """
    resp = model.generate_content(prompt)
    # .text worked in earlier examples; handle attribute access robustly
    if hasattr(resp, "text"):
        return resp.text
    if isinstance(resp, dict) and "candidates" in resp:
        return resp["candidates"][0]["content"][0]["text"]
    # fallback
    return str(resp)

def generate_interview_questions(resume_text, job_desc, num_technical=5, num_behavioral=5):
    prompt = f"""
You are an expert hiring manager and interviewer. Given the resume and the job description below, generate interview questions tailored to this candidate and role.

Resume:
{resume_text}

Job Description:
{job_desc}

Produce the following sections in markdown:

### Technical Questions (List with short tags for topic)
- Q1 (topic): question
- Q2 (topic): question
...

### Behavioral Questions
- Q1 (STAR focus): question
...

### Quick Notes for Interviewer
For each technical question include: expected difficulty (Easy/Medium/Hard) and what a strong answer should mention (2-4 bullet points).
"""
    return _call_gemini(prompt)

def generate_model_answers_for_questions(resume_text, job_desc, questions_text):
    prompt = f"""
You are an expert interviewer and career coach. For each question below, provide:

1) A concise model answer (2-6 sentences) tailored to the candidate (use resume + job description context).
2) Key points/keywords the candidate should include (bullet list).
3) For behavioral questions, provide a STAR-style answer with Situation, Task, Action, Result.

Resume:
{resume_text}

Job Description:
{job_desc}

Questions:
{questions_text}

Format your response in clear markdown with sections per question.
"""
    return _call_gemini(prompt, max_output_tokens=1200)

def generate_mcqs(resume_text, job_desc, count=10):
    prompt = f"""
You are an instructor creating multiple choice questions (MCQs) for interview practice for the role described below. Use the job description and resume to pick relevant topics. For each MCQ provide:

- Question
- 4 options labelled A, B, C, D
- The correct option letter
- A short explanation (1-2 sentences)

Job Description:
{job_desc}

Resume:
{resume_text}

Create {count} MCQs in numbered format.
"""
    return _call_gemini(prompt, max_output_tokens=1200)

def evaluate_candidate_answer(resume_text, job_desc, question, candidate_answer):
    """
    Ask Gemini to grade and provide feedback.
    Return: score (0-100), feedback, suggested improved answer.
    """
    prompt = f"""
You are a rigorous but fair interviewer / grader. Use the resume and job description to assess the candidate's answer.

Resume:
{resume_text}

Job Description:
{job_desc}

Question:
{question}

Candidate's Answer:
{candidate_answer}

Tasks:
1. Grade the answer on a scale 0-100 (0 = irrelevant/incorrect, 100 = complete, accurate, and excellent).
2. Provide short feedback (3-6 bullets) describing strengths and weaknesses.
3. Provide a concise improved answer (2-6 sentences) that the candidate could use instead.
4. If applicable, list 3 keywords or metrics the candidate should add to improve their score.

Respond in JSON-like markdown with fields: score, feedback, improved_answer, keywords.
"""
    return _call_gemini(prompt, max_output_tokens=800)
