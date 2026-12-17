# BZPHS KPD

A Gemini-powered school learning companion built with Streamlit.

## Features
- AI chat assistant for school and general learning questions
- Study helper for explanations, revision notes, quizzes, and practice questions
- Downloadable study material
- Responsive Streamlit interface
- Gemini API key stored securely in Streamlit Secrets

## Run locally
1. Install Python 3.10 or newer.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create `.streamlit/secrets.toml`:
   ```toml
   GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud
1. Connect this GitHub repository to Streamlit Community Cloud.
2. Set the main file path to `app.py`.
3. In **App settings → Secrets**, add:
   ```toml
   GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
   ```
4. Deploy.

Never commit your real Gemini API key. The application reads it from Streamlit Secrets.

## Gemini models
The default model is `gemini-2.5-flash`. You can select another supported model in the sidebar. Model availability can change; check the Google AI documentation if a model returns a not-found error.
