# BZPHS KPD — AI Learning Studio

BZPHS KPD is a school-focused learning website built with **Python, Streamlit, and the Google Gemini API**. It gives students a simple place to ask learning questions and generate study resources.

The app uses a custom premium education-tech interface with responsive layouts, a compact top navigation, refined typography, interactive cards, page-specific headers, and four main sections: Overview, AI Tutor, Study Studio, and About.

## 1. How the application works

1. A visitor opens the Streamlit website.
2. Streamlit runs `app.py` and displays the interface in the browser.
3. When a student asks a question or requests study material, the Python app reads the Gemini API key from Streamlit Secrets.
4. The app sends the student's prompt and an instruction for the relevant learning task to the Google Gemini API.
5. Gemini generates a response and sends it back to the app.
6. Streamlit displays the response. Study Studio results can also be downloaded as a Markdown file.

**Important:** The app currently generates answers using Gemini. It does not yet connect to a school textbook database, private school records, a custom-trained model, or a live web-search service. AI answers may occasionally be incorrect, so students should verify important information with their teachers and textbooks.

## 2. Website sections

### Overview
- Introduces the BZPHS KPD learning experience.
- Shows the main learning tools.
- Provides buttons to open AI Tutor or Study Studio.

### AI Tutor
- Students can ask questions in natural language.
- Gemini is instructed to explain concepts in simple, age-appropriate language.
- Follow-up questions can use the recent conversation history.
- The Clear Chat button removes the current chat history from the app session.

### Study Studio
Students enter a topic and can choose to:
- Explain the topic simply.
- Create concise revision notes.
- Generate 10 practice questions with answers.
- Create a multiple-choice quiz with an answer key.
- Learn a topic step by step.

Students can also provide their class/grade, preferred language (Simple English, Telugu, or English + Telugu), and extra instructions. Generated material can be downloaded as a Markdown file.

### About
Explains the purpose and technologies used by the website.

## 3. Technology and project structure

- **Python:** application logic.
- **Streamlit:** website interface, navigation, chat input, forms, and downloads.
- **Google GenAI SDK:** sends requests to Gemini and receives generated responses.
- **Google Gemini:** generates explanations, answers, notes, and quizzes.
- **CSS:** custom styling, responsive layout, hover effects, transitions, and visual design system.

Main files:

| File | Purpose |
|---|---|
| `app.py` | Main website and Gemini integration |
| `requirements.txt` | Python package dependencies |
| `.streamlit/config.toml` | Streamlit theme and app configuration |
| `.streamlit/secrets.toml.example` | Example format for local secrets |
| `.gitignore` | Prevents secrets and local environment files from being committed |

## 4. Gemini configuration

The app reads the API key from Streamlit Secrets. It accepts either `GEMINI_API_KEY` or `GOOGLE_API_KEY`.

In Streamlit Community Cloud, open **Manage app → Settings → Secrets** and add:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

The default Gemini model is `gemini-3.5-flash-lite`. To override it, optionally add:

```toml
GEMINI_MODEL = "YOUR_SUPPORTED_GEMINI_MODEL"
```

Use a model that is available to your Google AI Studio API key and account. Model availability can change.

**Never put a real API key in `app.py`, commit it to GitHub, or share it in screenshots.** If a key is exposed, revoke it and create a new one.

## 5. Run the project locally

Requirements: Python 3.10 or newer.

1. Clone the repository:
   ```bash
   git clone https://github.com/pallasivasai/BZP-KPD.git
   cd BZP-KPD
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create `.streamlit/secrets.toml` and add your Gemini key:
   ```toml
   GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
   ```
4. Start the website:
   ```bash
   streamlit run app.py
   ```
5. Open the local URL printed in the terminal (usually `http://localhost:8501`).

## 6. Deploy on Streamlit Community Cloud

1. Push the project to GitHub.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Create or open the app connected to this repository.
4. Set the branch to `main` and the main file path to `app.py`.
5. Add `GEMINI_API_KEY` under **Manage app → Settings → Secrets**.
6. Save the settings and deploy/restart the app.

When new commits are pushed to the connected branch, Streamlit Cloud normally detects the changes and redeploys the app.

## 7. Current limitations

- Responses depend on Gemini API availability, model access, quotas, and network connectivity.
- The app does not currently retrieve answers from a school-specific knowledge base or verify them against official textbooks.
- There is no student login, teacher dashboard, marks management, or student progress database yet.
- Chat history is held in the Streamlit session; it is not a permanent student record.
- Generated content should be reviewed before being used as official classroom material.

## 8. Future enhancements

Possible next steps include a verified school-content knowledge base, teacher/admin tools, student accounts, saved learning progress, subject-wise resources, and controlled web research.

---

**Project:** BZPHS KPD  
**Repository:** https://github.com/pallasivasai/BZP-KPD  
**Built with:** Streamlit + Python + Google Gemini
