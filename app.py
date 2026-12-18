import tempfile
import streamlit as st
from agent import ask_tutor, generate_quiz
from pdf_loader import extract_text_from_pdf

st.set_page_config(page_title="StepWise AI", page_icon="📚", layout="centered")
st.title("StepWise AI")
st.caption("Offline Socratic Study & Exam Tutor • Powered by Ollama (`qwen2.5:3b`)")

if "notes" not in st.session_state:
    st.session_state.notes = ""

uploaded_pdf = st.file_uploader("Upload study notes (PDF, optional)", type=["pdf"])
if uploaded_pdf is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_pdf.read())
        tmp_path = tmp.name
    st.session_state.notes = extract_text_from_pdf(tmp_path)
    st.success(f"Loaded {len(st.session_state.notes)} characters from {uploaded_pdf.name}.")

mode = st.radio("Choose mode", ["Hint Tutor", "Exam Drill"], horizontal=True)

if mode == "Hint Tutor":
    question = st.text_area("Paste a question or concept you're stuck on")
    hint_level = st.slider("Hint level", min_value=1, max_value=3, value=1)

    if st.button("Get Step-by-Step Hint"):
        if not question.strip():
            st.warning("Type a question first.")
        else:
            with st.spinner("Thinking offline..."):
                reply = ask_tutor(question, notes=st.session_state.notes, hint_level=hint_level)
            st.markdown(reply)
else:
    topic = st.text_input("Topic (optional if PDF is uploaded)", placeholder="e.g., Limits and Continuity")
    if st.button("Generate 3 Practice Questions"):
        with st.spinner("Building your drill offline..."):
            quiz = generate_quiz(notes=st.session_state.notes, topic=topic)
        st.markdown(quiz)