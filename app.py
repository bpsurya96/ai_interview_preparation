import streamlit as st
from utils import extract_text_from_pdf
from analyzer import (
    generate_interview_questions,
    generate_model_answers_for_questions,
    generate_mcqs,
    evaluate_candidate_answer,
)

st.set_page_config(page_title="AI Interview Prep", layout="wide")
st.title("🎯 AI Interview Preparation App (Gemini-powered)")

# Sidebar settings
with st.sidebar:
    st.header("Settings")
    num_tech = st.number_input("Number of technical questions", min_value=1, max_value=15, value=5)
    num_beh = st.number_input("Number of behavioral questions", min_value=1, max_value=10, value=5)
    num_mcq = st.number_input("Number of MCQs", min_value=0, max_value=30, value=10)
    st.markdown("---")
    st.markdown("**Workflow:** Upload resume (PDF) → Paste JD → Generate → Practice")

# Main inputs
col1, col2 = st.columns([1, 2])
with col1:
    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    role_level = st.selectbox("Role level", ["Entry", "Mid", "Senior", "Lead"], index=1)
with col2:
    job_desc = st.text_area("Paste Job Description", height=250)

generate_btn = st.button("Generate Interview Content")

# state containers
if "questions_md" not in st.session_state:
    st.session_state.questions_md = None
if "model_answers_md" not in st.session_state:
    st.session_state.model_answers_md = None
if "mcqs_md" not in st.session_state:
    st.session_state.mcqs_md = None
if "qa_list" not in st.session_state:
    st.session_state.qa_list = []  # list of dicts: {"q":..., "model_answer":..., "type": "tech"|"beh"}

if generate_btn:
    if not resume_file:
        st.error("Please upload your resume PDF.")
    elif not job_desc or len(job_desc.strip()) < 20:
        st.warning("Paste a job description (longer than 20 chars) for best, tailored results.")
    else:
        with st.spinner("Extracting resume text..."):
            resume_text = extract_text_from_pdf(resume_file)
        with st.spinner("Generating tailored interview questions..."):
            questions_md = generate_interview_questions(resume_text, job_desc, num_tech, num_beh)
            st.session_state.questions_md = questions_md

        with st.spinner("Generating model answers & STAR responses..."):
            model_answers_md = generate_model_answers_for_questions(resume_text, job_desc, questions_md)
            st.session_state.model_answers_md = model_answers_md

        if num_mcq > 0:
            with st.spinner("Generating MCQs..."):
                mcqs_md = generate_mcqs(resume_text, job_desc, num_mcq)
                st.session_state.mcqs_md = mcqs_md
        else:
            st.session_state.mcqs_md = "No MCQs requested."

        # Build a lightweight list of questions for mock interview
        # Simple split: look for numbered lists or headings in questions_md
        q_lines = [ln.strip() for ln in questions_md.splitlines() if ln.strip()]
        qa_list = []
        for ln in q_lines:
            # capture lines that start with -, number, or "Q"
            if ln.startswith("-") or ln[0].isdigit() or ln.lower().startswith("q"):
                # extract text after first colon or after the dash/number
                cleaned = ln.lstrip("- ").split(":", 1)[-1].strip()
                if len(cleaned) > 10:
                    qa_list.append({"q": cleaned, "type": "technical"})
        # If too few, fallback to parsing by lines starting with non-empty
        if len(qa_list) < (num_tech + num_beh):
            # naive fallback: split into sentences and pick some
            sentences = [s.strip() for s in questions_md.split("\n") if len(s.strip()) > 10]
            for s in sentences[: num_tech + num_beh]:
                qa_list.append({"q": s, "type": "mixed"})
        st.session_state.qa_list = qa_list

        st.success("Generation done — scroll below to view results.")

# Display outputs
if st.session_state.questions_md:
    st.header("📝 Generated Questions")
    st.markdown(st.session_state.questions_md)

if st.session_state.model_answers_md:
    st.header("💡 Model Answers & STAR Responses")
    st.markdown(st.session_state.model_answers_md)

if st.session_state.mcqs_md:
    st.header("🧠 MCQs for Practice")
    st.markdown(st.session_state.mcqs_md)

# Mock interview UI
st.header("🎤 Mock Interview (Interactive)")
if st.session_state.qa_list:
    idx = st.session_state.get("mock_idx", 0)
    total = len(st.session_state.qa_list)
    st.write(f"Question {idx+1} of {total}")
    current_q = st.session_state.qa_list[idx]["q"]
    st.subheader(current_q)

    user_answer = st.text_area("Type your answer here (or paste a recorded transcript):", height=180, key=f"answer_{idx}")

    cola, colb, colc = st.columns(3)
    if cola.button("Submit Answer & Get Feedback", key=f"submit_{idx}"):
        # Evaluate with Gemini
        with st.spinner("Grading your answer..."):
            resume_text = extract_text_from_pdf(resume_file)
            eval_md = evaluate_candidate_answer(resume_text, job_desc, current_q, user_answer)
            st.markdown("**AI Feedback & Improved Answer**")
            st.markdown(eval_md)

    if colb.button("Show Model Answer", key=f"show_{idx}"):
        # find model answer within model_answers_md — do a simple search for the question text
        if st.session_state.model_answers_md:
            block = st.session_state.model_answers_md
            # naive search
            if current_q in block:
                start = block.find(current_q)
                snippet = block[start: start + 800]
                st.markdown("**Model answer (excerpt)**")
                st.markdown(snippet)
            else:
                st.info("Model answer excerpt not found. Scroll up to view full model answers.")
        else:
            st.info("No model answers generated yet.")

    if colc.button("Next Question", key=f"next_{idx}"):
        st.session_state.mock_idx = (idx + 1) % total
        st.experimental_rerun()

    # navigation: previous
    if st.button("Previous Question", key=f"prev_{idx}"):
        st.session_state.mock_idx = (idx - 1) % total
        st.experimental_rerun()

else:
    st.info("Generate questions first (Upload resume + paste JD → click Generate).")

# Footer / tips
st.markdown("---")
st.markdown(
    """
**Tips**
- Use the Mock Interview to practice aloud; paste transcripts for faster feedback.
- For behavioral questions, answer using STAR (Situation, Task, Action, Result).
- Use the "Show Model Answer" button to compare and iterate.
"""
)
