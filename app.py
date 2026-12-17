import streamlit as st
from google import genai
from google.genai import types
from datetime import datetime

st.set_page_config(page_title="BZPHS KPD", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root { --navy:#10233f; --blue:#2357d8; --cyan:#38bdf8; --ink:#17243a; --muted:#64748b; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:linear-gradient(135deg,#f6f9ff 0%,#eef4ff 45%,#f8fbff 100%); color:var(--ink); }
.block-container { max-width:1280px; padding-top:2rem; padding-bottom:3rem; }
.hero { padding:2.1rem 2.3rem; border-radius:24px; color:white; background:linear-gradient(115deg,#10233f 0%,#1747a6 62%,#1677bd 100%); box-shadow:0 18px 50px #193c7722; position:relative; overflow:hidden; }
.hero:after { content:'✦'; position:absolute; right:5%; top:-35%; font-size:17rem; color:#ffffff0c; }
.hero-kicker { color:#a8d7ff; font-weight:800; letter-spacing:2px; text-transform:uppercase; font-size:.76rem; }
.hero h1 { font-family:Manrope,sans-serif; font-size:clamp(2.2rem,5vw,3.7rem); font-weight:800; margin:.5rem 0; color:white; }
.hero p { color:#dceaff; font-size:1.08rem; max-width:720px; margin:0; }
.metric { background:white; border:1px solid #e4ebf7; border-radius:18px; padding:1.1rem 1.2rem; box-shadow:0 8px 24px #193c770a; min-height:112px; }
.metric-label { color:#64748b; font-size:.82rem; font-weight:700; }
.metric-value { color:#10233f; font-size:1.45rem; font-weight:800; margin-top:.35rem; }
.panel { background:white; border:1px solid #e4ebf7; border-radius:20px; padding:1.25rem 1.4rem; box-shadow:0 8px 24px #193c7709; }
.small-muted { color:#64748b; font-size:.9rem; }
div[data-testid="stSidebar"] { background:#10233f; }
div[data-testid="stSidebar"] * { color:#edf5ff; }
.stButton>button { border-radius:12px; font-weight:700; border:0; }
.stTextArea textarea, .stTextInput input { border-radius:12px; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ---------- Gemini client ----------
def get_api_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", "") or st.secrets.get("GOOGLE_API_KEY", "")
    except Exception:
        return ""

def ask_gemini(prompt: str, system_instruction: str = "") -> str:
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("Gemini API key is missing. Add GEMINI_API_KEY in Streamlit → App settings → Secrets.")
    client = genai.Client(api_key=api_key)
    model = st.session_state.get("model", "gemini-2.5-flash")
    config = types.GenerateContentConfig(
        system_instruction=system_instruction or "You are a helpful assistant for BZPHS KPD. Be accurate, clear, and student-friendly.",
        temperature=0.5,
        max_output_tokens=4096,
    )
    response = client.models.generate_content(model=model, contents=prompt, config=config)
    answer = getattr(response, "text", None)
    if not answer:
        raise RuntimeError("Gemini returned an empty response. Please try again.")
    return answer

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🎓 BZPHS KPD")
    st.caption("School learning companion")
    page = st.radio("NAVIGATION", ["Home", "AI Assistant", "Study Helper", "About"], label_visibility="visible")
    st.divider()
    st.markdown("**AI SETTINGS**")
    st.selectbox("Gemini model", ["gemini-2.5-flash", "gemini-2.5-pro", "gemini-2.0-flash"], key="model")
    st.caption("API key is securely read from Streamlit Secrets.")
    st.divider()
    st.caption("Made for learning • Powered by Gemini")

# ---------- Header ----------
st.markdown("""
<section class="hero">
  <div class="hero-kicker">Learn • Explore • Grow</div>
  <h1>BZPHS KPD</h1>
  <p>Your school learning companion — ask questions, understand lessons, and prepare with confidence.</p>
</section>
""", unsafe_allow_html=True)
st.write("")

if page == "Home":
    c1,c2,c3 = st.columns(3)
    for col, label, value in [(c1,"LEARNING SUPPORT","AI-powered"),(c2,"AVAILABLE","Anytime"),(c3,"BUILT FOR","Students")]:
        with col:
            st.markdown(f'<div class="metric"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>', unsafe_allow_html=True)
    st.write("")
    left,right = st.columns([1.35,1])
    with left:
        st.markdown('<div class="panel"><h3>✨ Welcome to BZPHS KPD</h3><p class="small-muted">A simple space to get help with school topics, practice concepts, and make learning easier.</p></div>', unsafe_allow_html=True)
        st.write("")
        st.markdown("### What can you do here?")
        st.markdown("- **Ask the AI Assistant** — get explanations for your questions.\n- **Study Helper** — summarize a topic, create revision notes, or generate practice questions.\n- **Learn at your pace** — ask follow-up questions whenever you need.")
    with right:
        st.markdown('<div class="panel"><h3>🚀 Quick start</h3><p class="small-muted">Choose a learning activity to get started.</p></div>', unsafe_allow_html=True)
        if st.button("💬 Open AI Assistant", use_container_width=True):
            st.session_state["quick_page"] = "AI Assistant"
            st.rerun()
        if st.button("📚 Open Study Helper", use_container_width=True):
            st.session_state["quick_page"] = "Study Helper"
            st.rerun()
    st.info("For the best results, ask clear questions and mention your class or subject when relevant.")

elif page == "AI Assistant":
    st.markdown("### 💬 AI Assistant")
    st.caption("Ask questions about school subjects, concepts, homework, or general learning.")
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    for item in st.session_state.chat_history:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])
    prompt = st.chat_input("Ask BZPHS KPD anything...")
    if prompt:
        st.session_state.chat_history.append({"role":"user","content":prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    history = "\n".join([f'{m["role"]}: {m["content"]}' for m in st.session_state.chat_history[-10:]])
                    answer = ask_gemini(history, "You are BZPHS KPD's friendly school tutor. Explain in simple language, use examples, and guide students rather than just giving unexplained answers.")
                    st.markdown(answer)
                    st.session_state.chat_history.append({"role":"assistant","content":answer})
                except Exception as e:
                    st.error(str(e))
    if st.session_state.chat_history and st.button("Clear conversation"):
        st.session_state.chat_history = []
        st.rerun()

elif page == "Study Helper":
    st.markdown("### 📚 Study Helper")
    st.caption("Create notes, summaries, explanations, and practice questions with Gemini.")
    topic = st.text_input("Enter subject or topic", placeholder="e.g. Photosynthesis, Fractions, Indian Constitution")
    grade = st.text_input("Class / grade (optional)", placeholder="e.g. Class 8")
    task = st.selectbox("Choose what you need", ["Explain this topic simply", "Create short revision notes", "Generate 10 practice questions", "Create a quiz with answers", "Explain step by step"])
    extra = st.text_area("Additional instructions (optional)", placeholder="Mention language, difficulty, or a specific chapter...")
    if st.button("✨ Generate study material", type="primary", use_container_width=True):
        if not topic.strip():
            st.warning("Please enter a topic first.")
        else:
            prompt = f"Topic: {topic}\nClass/grade: {grade or 'Not specified'}\nTask: {task}\nAdditional instructions: {extra or 'None'}"
            with st.spinner("Preparing your study material..."):
                try:
                    result = ask_gemini(prompt, "You are an experienced, supportive school teacher for BZPHS KPD. Keep content age-appropriate, well-structured, factually careful, and easy to understand.")
                    st.markdown('<div class="panel">', unsafe_allow_html=True)
                    st.markdown(result)
                    st.markdown('</div>', unsafe_allow_html=True)
                    st.download_button("⬇️ Download study material", result, file_name="BZPHS_KPD_Study_Material.md", mime="text/markdown")
                except Exception as e:
                    st.error(str(e))

elif page == "About":
    st.markdown("### About BZPHS KPD")
    st.markdown('<div class="panel"><h3>🎓 Learning, made simpler.</h3><p class="small-muted">BZPHS KPD is a Gemini-powered educational web application built with Streamlit. It provides a conversational learning assistant and tools for revision and practice.</p></div>', unsafe_allow_html=True)
    st.markdown("**Technology**")
    st.write("Streamlit • Google Gemini API • Python")
    st.caption("AI-generated responses may occasionally be incorrect. Verify important academic information with textbooks and teachers.")

st.write("")
st.markdown('<p style="text-align:center;color:#8090a8;font-size:.82rem">© '+str(datetime.now().year)+' BZPHS KPD · Learning starts with curiosity.</p>', unsafe_allow_html=True)
