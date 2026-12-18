# StepWise AI

An offline-first Socratic study and exam prep tutor built for the **Kwara AI Summit 2.0 AI Hackathon**.

Instead of dumping final answers upfront, StepWise AI guides students step by step with progressive hints (Levels 1–3) and generates short practice drills—running 100% locally via **Ollama** (`qwen2.5:3b`) so it works even without internet.

## Features
- **Hint Tutor Mode:** Progressive Socratic hints (1 = gentle nudge, 2 = method clue, 3 = near-final check) that never spoil the final answer immediately.
- **Exam Drill Mode:** Generates 3 short practice questions from your uploaded PDF notes or a topic.
- **Offline PDF Reading:** Upload lecture notes or past questions (`pypdf`) to ground hints and drills locally.

## Tech Stack
- **Frontend:** Streamlit
- **Local LLM Engine:** Ollama (`qwen2.5:3b`)
- **PDF Extraction:** `pypdf`
- **Language:** Python 3.14

## How to Run Locally
1. Install and start [Ollama](https://ollama.com/), then pull the model:
   ```bash
   ollama pull qwen2.5:3b