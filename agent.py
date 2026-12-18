import ollama
from prompts import QUIZ_SYSTEM_PROMPT, TUTOR_SYSTEM_PROMPT

MODEL_NAME = "qwen2.5:3b"


def ask_tutor(question, notes="", hint_level=1):
    """Sends a study question to the local model and asks for a step-by-step hint."""
    notes_section = f"\nStudy notes:\n{notes[:3000]}" if notes else ""
    user_prompt = (
        f"Hint level: {hint_level} (1 = gentle nudge, 2 = method clue, 3 = near-final check).\n"
        f"Student question: {question}{notes_section}"
    )

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": TUTOR_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )
    return response["message"]["content"]


def generate_quiz(notes="", topic=""):
    """Generates short practice questions from notes or a topic."""
    context = notes[:3000] if notes else topic
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": QUIZ_SYSTEM_PROMPT},
            {"role": "user", "content": f"Create a drill from:\n{context}"},
        ],
    )
    return response["message"]["content"]