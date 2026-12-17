# BZPHS KPD — Student Learning Studio

<p align="center">
  <strong>A friendly digital learning space made for students.</strong><br/>
  Ask questions · Understand lessons · Create notes · Practise with confidence
</p>

<p align="center">
  <a href="https://bzphs-kpd.streamlit.app/">Open the live website</a> ·
  <a href="https://github.com/pallasivasai/BZP-KPD">GitHub repository</a>
</p>

---

## 1. Project overview

**BZPHS KPD** is a student-focused educational web application built with Python, Streamlit and the Google Gemini API. Its purpose is to make everyday learning more approachable by giving students a place to ask questions, explore difficult topics and prepare their own study resources.

The experience is intentionally designed to feel like a learning space rather than a technical AI dashboard. The interface uses friendly student-oriented language, a responsive layout, colourful visual accents, interactive cards and simple navigation.

### What students can do

- Ask a learning question in their own words.
- Read simple, age-appropriate explanations.
- Ask follow-up questions in the same tutor conversation.
- Generate topic explanations and revision notes.
- Create practice questions and multiple-choice quizzes.
- Request content in Simple English, Telugu, or English + Telugu.
- Download generated study material for later revision.

### What this project is not yet

The current version is an AI-assisted learning companion. It is **not** a complete school management system, an official textbook answer engine, or a student information system. It does not currently include student accounts, teacher accounts, marks, attendance, school records, a permanent student database, or a verified school textbook repository.

---

## 2. How the complete application works

The project has a simple request-and-response architecture:

```text
Student opens the website
        |
        v
Streamlit renders the BZPHS KPD interface
        |
        v
Student chooses AI Tutor or Study Studio
        |
        v
Python prepares the prompt and learning instructions
        |
        v
API key is read securely from Streamlit Secrets
        |
        v
Request is sent to the configured Google Gemini model
        |
        v
Gemini generates the response
        |
        v
Streamlit displays the answer to the student
        |
        +---- AI Tutor: continue the conversation
        |
        +---- Study Studio: review or download the material
```



### 2.1 System architecture diagram

This diagram shows the main components in the current implementation and how a student's request travels through them.

```mermaid
flowchart TB
    S["Student in web browser"] --> UI["Streamlit website"]
    UI --> NAV{"Selected learning tool"}
    NAV -->|Ask a question| T["AI Tutor"]
    NAV -->|Create study content| W["Study Studio"]
    T --> P["Python application logic"]
    W --> P
    P --> SEC["Streamlit Secrets"]
    SEC --> KEY["Gemini API credential"]
    P --> SDK["Google GenAI SDK"]
    KEY --> SDK
    SDK --> API["Google Gemini API"]
    API --> OUT["Generated text response"]
    OUT --> CHECK["Response validation"]
    CHECK --> UI
    UI -->|Tutor answer| CHAT["Current chat session"]
    UI -->|Study resource| FILE["Markdown download"]
```

**How to read it:** Both learning tools use the same Python-to-Gemini integration. The API credential is read from Streamlit Secrets; it is not displayed to the student. The application returns generated text to the page that requested it. No school database or permanent storage layer is part of this current architecture.

### 2.2 AI Tutor conversation flow

```mermaid
flowchart TD
    A([Student opens AI Tutor]) --> B{Is chat history empty?}
    B -->|Yes| C["Show welcome message and suggested questions"]
    B -->|No| D["Show recent conversation"]
    C --> E["Student types or selects a question"]
    D --> E
    E --> F["Add user message to session history"]
    F --> G["Prepare recent chat context (up to 12 messages)"]
    G --> H["Add tutor teaching instructions"]
    H --> I["Read API key and call Gemini"]
    I --> J{Text response received?}
    J -->|Yes| K["Display tutor answer"]
    K --> L["Save answer in session history"]
    L --> M{Ask another question?}
    M -->|Yes| E
    M -->|No| N([Conversation remains in current session])
    J -->|No / API error| O["Show error message"]
    O --> M
```

The chat history is maintained in Streamlit session state. It is not written to a permanent database.

### 2.3 Study Studio content-generation flow

```mermaid
flowchart TD
    A([Student opens Study Studio]) --> B["Enter topic or chapter"]
    B --> C["Select class or grade"]
    C --> D["Choose preferred language"]
    D --> E["Choose learning activity"]
    E --> F["Add optional instructions"]
    F --> G["Submit the form"]
    G --> H{Topic entered?}
    H -->|No| I["Show validation warning"]
    I --> B
    H -->|Yes| J["Build structured prompt in Python"]
    J --> K["Add teacher-style generation instructions"]
    K --> L["Send request through Google GenAI SDK"]
    L --> M["Gemini generates study material"]
    M --> N{Response contains text?}
    N -->|Yes| O["Save latest result in session state"]
    O --> P["Display generated material"]
    P --> Q["Student downloads Markdown file"]
    N -->|No / API error| R["Display error message"]
```

### 2.4 Deployment and update flow

```mermaid
flowchart LR
    DEV["Developer updates code"] --> GH["GitHub repository · main branch"]
    GH --> SC["Streamlit Community Cloud"]
    SECRET["Streamlit app Secrets"] --> SC
    SC --> RUN["Run app.py"]
    RUN --> WEB["Published BZPHS KPD website"]
    WEB --> STUDENT["Student uses the website"]
    STUDENT --> GEM["Gemini API request when AI is used"]
    GEM --> WEB
```

The GitHub repository stores application source code. Streamlit Secrets supplies the private API credential at runtime. The real Gemini key must never be committed to GitHub.

### Step-by-step request lifecycle

1. **Page loading:** Streamlit Cloud starts the Python application by executing `app.py`. Streamlit sends the interface to the student's browser.
2. **Student interaction:** The student selects a page, enters a question, or submits a Study Studio form.
3. **Input preparation:** Python combines the student's input with task-specific instructions. For example, AI Tutor receives instructions to teach in simple, age-appropriate language.
4. **Credential lookup:** The application reads the Gemini API key from Streamlit Secrets. The key is not written into the public Python source code.
5. **Gemini request:** The Google GenAI SDK sends the prompt and generation configuration to the selected Gemini model.
6. **Response handling:** The application checks that Gemini returned text. If the request fails, Streamlit displays an error instead of silently pretending that the answer was generated.
7. **Presentation:** The response is rendered in the relevant section. Study Studio also stores the latest result in the current Streamlit session and provides a Markdown download.

**Important:** Gemini generates the content. Streamlit handles the website, user inputs, session state and presentation. The application does not train its own AI model.

---

## 3. Website pages and features

### 3.1 Overview — the student home page

The Overview page is the starting point for students.

It contains:
- BZPHS KPD branding and a student-friendly welcome section.
- A short introduction to the learning experience.
- A summary of the available learning tools.
- A dedicated AI Tutor card.
- A dedicated Study Studio card.
- Navigation buttons that open the selected learning tool.
- A small learning tip to encourage good study habits.

The Overview page is a navigation and introduction screen. It does not make a Gemini API request.

### 3.2 AI Tutor — ask, understand and explore

AI Tutor provides a conversational interface for learning questions.

**How it works:**

1. A student opens AI Tutor.
2. The application displays a welcome message and example questions when the conversation is empty.
3. The student types a question into the chat input, or selects one of the suggested prompts.
4. The question is added to the current session's chat history.
5. The recent conversation is combined into a prompt so the tutor can understand the context of follow-up questions.
6. The prompt is sent to Gemini with instructions to explain ideas simply, use examples and avoid inventing facts.
7. The answer is displayed as an assistant message and added to the conversation history.
8. The student can continue asking follow-up questions or clear the conversation.

**Conversation context:** The application sends up to the latest 12 chat messages to Gemini for context. This helps the tutor respond to follow-up questions without sending the entire conversation every time.

**Suggested questions:** When a new conversation is empty, the page offers example prompts such as:
- Explain photosynthesis simply.
- What is a fraction?
- Help me understand gravity.

**Clear conversation:** The clear button empties the current chat history in Streamlit session state. It does not delete a permanent database record because the current project does not store chat messages in a database.

### 3.3 Study Studio — create your own study resources

Study Studio turns a topic and a few learning preferences into structured study material.

**Student inputs:**

| Input | What it is used for |
|---|---|
| Topic or chapter | The subject the student wants to learn |
| Class / grade | Helps guide the level of explanation |
| Preferred language | Simple English, Telugu, or English + Telugu |
| Learning activity | Selects the type of content to generate |
| Additional instructions | Adds chapter details, difficulty or other guidance |

**Available learning activities:**

1. **Explain this topic simply** — a clear introduction to the selected topic.
2. **Create concise revision notes** — organised points for revision.
3. **Generate 10 practice questions with answers** — practice material with answers.
4. **Create a multiple-choice quiz with answer key** — MCQ-style revision with an answer key.
5. **Teach me step by step** — a guided explanation in a logical sequence.

**Generation workflow:**

1. The student fills in the form and submits it.
2. The application checks that a topic has been entered.
3. Python combines the topic, class, activity, language and additional instructions.
4. The prompt is sent to Gemini with instructions to behave like a supportive school teacher.
5. The generated response is stored as the latest Study Studio result in the current Streamlit session.
6. The result is displayed on the page.
7. The student can download it as `BZPHS_KPD_Study_Material.md`.

The download is a Markdown text file. Students can open it in a Markdown editor or another application that supports Markdown.

### 3.4 About — project information

The About page explains the goal of BZPHS KPD and the main technologies used to build it. It also reminds students that AI-generated answers should be checked against textbooks and teacher guidance.

---

## 4. Technical architecture

### Application layers

| Layer | Technology | Responsibility |
|---|---|---|
| User interface | Streamlit | Displays pages, navigation, forms, chat and downloads |
| Application logic | Python | Handles input, prompts, session state and response flow |
| AI integration | Google GenAI SDK | Connects the Python app to the Gemini API |
| Language model | Google Gemini | Generates explanations and study content |
| Styling | Custom CSS | Controls typography, colours, layout, responsiveness and hover effects |
| Hosting | Streamlit Community Cloud | Runs the app and serves it on the web |
| Source control | GitHub | Stores the project code and version history |

### Main request function: `ask_gemini()`

The `ask_gemini(prompt, instruction)` function is the shared AI integration point used by AI Tutor and Study Studio.

Its responsibilities are:

1. Call `get_api_key()` to read the configured API credential.
2. Stop with a helpful error if no key is configured.
3. Create a Google GenAI client using the key.
4. Read the model name from the optional `GEMINI_MODEL` secret, or use the application's default model.
5. Build a generation configuration with a system instruction, temperature and output-token limit.
6. Call Gemini's `generate_content` method.
7. Check that a text response exists.
8. Return the generated text to the page that requested it.

The model name currently defaults to `gemini-3.5-flash-lite`. Model availability can change and may depend on the API key, account and region. If Google reports that the model is unavailable, configure another model that is currently supported by the account.

### Session state

Streamlit reruns the Python script when a user interacts with a widget. Session state is used to preserve selected information across those reruns.

| Session-state key | Purpose | Current persistence |
|---|---|---|
| `page_choice` | Remembers the selected navigation page | Current Streamlit session |
| `chat_history` | Holds AI Tutor user and assistant messages | Current Streamlit session |
| `pending_prompt` | Holds a selected suggested question until it is processed | Current Streamlit session |
| `study_result` | Holds the latest generated Study Studio content | Current Streamlit session |
| `study_topic` | Holds the topic associated with the latest study result | Current Streamlit session |

Session state is not a permanent database. It should not be treated as a student record or long-term storage.

---

## 5. Repository structure

```text
BZP-KPD/
│
├── app.py
│   └── Main Streamlit application:
│       page navigation, interface, session state,
│       Gemini integration, AI Tutor and Study Studio
│
├── requirements.txt
│   └── Python dependencies required to run the app
│
├── README.md
│   └── Project documentation and setup guide
│
├── .gitignore
│   └── Excludes local secrets and other files
│       that should not be committed
│
└── .streamlit/
    ├── config.toml
    │   └── Streamlit theme and server configuration
    │
    └── secrets.toml.example
        └── Safe example showing the expected secret format
```

### Dependency overview

The current `requirements.txt` contains:

| Package | Why it is required |
|---|---|
| `streamlit` | Builds and runs the interactive website |
| `google-genai` | Provides the Google Gemini API client |

The Python standard library module `datetime` is used for the footer year and does not need a separate installation.

---

## 6. Gemini API and secret configuration

The application supports these secret names:

- `GEMINI_API_KEY` — preferred key name.
- `GOOGLE_API_KEY` — fallback key name if `GEMINI_API_KEY` is not set.
- `GEMINI_MODEL` — optional model override.

### Configure on Streamlit Community Cloud

1. Open the app in Streamlit Community Cloud.
2. Select **Manage app**.
3. Open **Settings → Secrets**.
4. Add the following TOML configuration:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

5. Save the settings and allow the app to restart.

Optional model override:

```toml
GEMINI_MODEL = "YOUR_SUPPORTED_GEMINI_MODEL"
```

Only use a model name that is currently available to your Google AI Studio API key.

### Configure locally

Create a file named `.streamlit/secrets.toml` in the project directory:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

The repository includes `.streamlit/secrets.toml.example` to show the expected format. Copy the example to `secrets.toml` and replace the placeholder with your own key.

**Security rules:**
- Never paste a real API key into `app.py` or another tracked source file.
- Never commit `.streamlit/secrets.toml` to GitHub.
- Keep the real key private and do not include it in screenshots or public issue reports.
- If a key is accidentally exposed, revoke it in Google AI Studio and create a replacement.
- The example secrets file must contain only placeholder text.

---

## 7. Run the project on your computer

### Prerequisites

- Python 3.10 or newer.
- Git.
- A Google AI Studio API key with access to a supported Gemini model.

### Installation

**Step 1 — Clone the repository**

```bash
git clone https://github.com/pallasivasai/BZP-KPD.git
cd BZP-KPD
```

**Step 2 — Create a virtual environment (recommended)**

Windows:

```powershell
py -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Step 3 — Install dependencies**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Step 4 — Configure the Gemini key**

Create `.streamlit/secrets.toml` and add:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

**Step 5 — Start the application**

```bash
streamlit run app.py
```

**Step 6 — Open the local website**

Streamlit prints a local address in the terminal, usually:

```text
http://localhost:8501
```

Open that address in your browser.

---

## 8. Deploy on Streamlit Community Cloud

1. Push the latest project files to the GitHub `main` branch.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Create a new app or open the existing BZPHS KPD app.
4. Select repository `pallasivasai/BZP-KPD`.
5. Select branch `main`.
6. Set the main file path to `app.py`.
7. Open the app's **Settings → Secrets** and add `GEMINI_API_KEY`.
8. Save and deploy the application.

When new commits are pushed to the connected branch, Streamlit Cloud normally detects the changes and redeploys the app. If the app does not update, open **Manage app** and restart it.

Live application: https://bzphs-kpd.streamlit.app/

---

## 9. Troubleshooting

| Symptom | Possible cause | What to check |
|---|---|---|
| Gemini API key missing | Secret is absent or named incorrectly | Check `GEMINI_API_KEY` in Streamlit Secrets |
| Model not found / 404 | The configured model is unavailable to the API account | Set `GEMINI_MODEL` to a currently supported model |
| Quota or rate-limit error | API usage limit has been reached | Check Google AI Studio usage and quota |
| App fails during startup | Dependency or Python error | Review Streamlit Cloud logs and `requirements.txt` |
| Latest GitHub changes are not visible | Deployment has not refreshed yet | Check the deployed commit and restart the app |
| Study Studio produces no material | Request failed or response was empty | Read the displayed error and check API availability |
| Chat history disappears | Session ended or was restarted | Current chat is session-based and is not permanently stored |

For debugging, inspect the application logs in Streamlit Community Cloud using **Manage app**. Do not post API keys or other secrets when sharing logs.

---

## 10. Privacy, safety and content quality

- The current application does not have student accounts or a permanent student profile database.
- AI Tutor conversation history and the latest Study Studio result are held in Streamlit session state.
- The Gemini API receives the prompts and relevant recent chat context required to generate answers.
- Do not enter passwords, personal contact details, confidential school records or other sensitive information into prompts.
- AI-generated material can contain mistakes, incomplete explanations or unsuitable answers.
- Students should verify important academic content with teachers and prescribed textbooks.
- A teacher or responsible school representative should review AI-generated material before it is used as official classroom content.

---

## 11. Current scope and future roadmap

The following are potential future improvements. They are **not included in the current implementation**.

| Area | Possible enhancement |
|---|---|
| School content | Add a verified textbook and syllabus knowledge base |
| Student experience | Add student accounts and personal learning profiles |
| Teacher tools | Add teacher dashboard and reviewed learning resources |
| Progress | Save completed quizzes and learning progress |
| Assessments | Add scoring, explanations and topic-wise performance |
| Content library | Organise resources by class, subject, chapter and language |
| Administration | Add role-based access and school-level controls |
| AI quality | Add source-grounded answers and teacher review workflows |

A sensible development order would be: first create and verify the school content library, then add authentication and roles, then introduce persistent progress and teacher tools. These additions would require a database, access controls, privacy planning and additional testing.

---

## 12. Project summary

**BZPHS KPD** is a student-friendly AI learning companion built around two core learning tools:

- **AI Tutor:** conversational explanations and follow-up learning questions.
- **Study Studio:** topic-based explanations, revision notes, practice questions and quizzes.

The application uses Streamlit for the web experience, Python for application logic, and the Google GenAI SDK to connect to Gemini. It is hosted on Streamlit Community Cloud and uses Streamlit Secrets to protect API credentials.

**Repository:** https://github.com/pallasivasai/BZP-KPD  
**Live website:** https://bzphs-kpd.streamlit.app/  
**Main application file:** `app.py`

---

<p align="center">
  <strong>BZPHS KPD</strong><br/>
  Made for students, built for curiosity.
</p>
