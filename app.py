import streamlit as st
from google import genai
from google.genai import types
from datetime import datetime

st.set_page_config(page_title="BZPHS KPD | Learning Studio", page_icon="🎓", layout="wide", initial_sidebar_state="collapsed")

# ── Visual identity ──────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');
:root{--ink:#172554;--muted:#64748b;--blue:#3157d5;--violet:#7158dc;--line:#e7eaf4}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:#f7f8fc;color:var(--ink)}
.block-container{max-width:1320px;padding:2rem 2.4rem 3rem}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#111c42 0%,#202e62 100%);border-right:1px solid #ffffff14}
[data-testid="stSidebar"] *{color:#edf1ff}
[data-testid="stSidebar"] [data-testid="stRadio"] label{padding:9px 12px;border-radius:12px}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover{background:#ffffff12}
.brandmark{display:flex;align-items:center;gap:12px;padding:8px 2px 22px}
.brandicon{width:46px;height:46px;border-radius:15px;background:linear-gradient(135deg,#8b9bff,#5bd3e8);display:grid;place-items:center;font-size:24px;box-shadow:0 8px 25px #101a483d}
.brandname{font-family:'Plus Jakarta Sans';font-size:19px;font-weight:800;line-height:1.15;color:#fff}
.brandtag{font-size:10px;letter-spacing:2px;color:#aab8ee;text-transform:uppercase;margin-top:4px}
.hero{position:relative;overflow:hidden;padding:38px 42px;border-radius:28px;background:linear-gradient(115deg,#111d48 0%,#293c88 53%,#6355c9 100%);box-shadow:0 20px 55px #27387824;color:white}
.hero:before{content:"";position:absolute;width:340px;height:340px;border:1px solid #ffffff20;border-radius:50%;right:8%;top:-210px;box-shadow:0 0 0 35px #ffffff08,0 0 0 75px #ffffff06}
.hero:after{content:"✦";position:absolute;right:11%;bottom:-68px;font-size:210px;color:#ffffff12}
.eyebrow{font-size:11px;font-weight:800;letter-spacing:2.5px;text-transform:uppercase;color:#b8c9ff}
.hero h1{font-family:'Plus Jakarta Sans';font-size:clamp(36px,5vw,58px);line-height:1.08;letter-spacing:-2px;color:#fff;margin:13px 0 12px;font-weight:800}
.hero p{max-width:650px;color:#e0e7ff;font-size:16px;line-height:1.7;margin:0}
.hero-pill{display:inline-block;margin-top:22px;padding:8px 13px;border:1px solid #ffffff38;border-radius:99px;background:#ffffff12;color:#f2f4ff;font-size:12px;font-weight:700}
.section-kicker{font-size:11px;letter-spacing:2px;text-transform:uppercase;font-weight:800;color:#7c83a3;margin:26px 0 10px}
.section-title{font-family:'Plus Jakarta Sans';font-size:25px;font-weight:800;letter-spacing:-.7px;color:#172554;margin:0 0 5px}
.section-sub{color:#77819b;font-size:14px;margin:0 0 18px}
.feature{height:100%;min-height:185px;background:white;border:1px solid var(--line);border-radius:22px;padding:22px;box-shadow:0 8px 28px #202d6410;transition:all .2s}
.feature-icon{width:48px;height:48px;border-radius:15px;display:grid;place-items:center;font-size:23px;margin-bottom:17px}
.feature h3{font-family:'Plus Jakarta Sans';font-size:17px;color:#172554;margin:0 0 7px;font-weight:800}
.feature p{font-size:13px;color:#74809a;line-height:1.6;margin:0}
.stat{background:white;border:1px solid var(--line);border-radius:18px;padding:17px 19px}
.stat-label{font-size:11px;letter-spacing:1.3px;text-transform:uppercase;color:#8a91a9;font-weight:800}
.stat-value{font-family:'Plus Jakarta Sans';font-size:21px;font-weight:800;color:#202e62;margin-top:6px}
.soft-panel{background:white;border:1px solid var(--line);border-radius:22px;padding:24px;box-shadow:0 8px 28px #202d640b}
.tip{border-radius:16px;padding:15px 17px;background:#eef2ff;border:1px solid #dfe5ff;color:#3b4b89;font-size:13px;line-height:1.6}
.stButton>button{border-radius:12px;font-weight:700;min-height:43px;border:1px solid #dce2f2}
.stButton>button[kind="primary"]{background:linear-gradient(100deg,#3157d5,#7158dc);border:0;color:white}
.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]{border-radius:12px}
[data-testid="stChatMessage"]{border:1px solid #e9edf7;border-radius:18px;background:white;padding:14px}
.stDownloadButton button{border-radius:12px}
hr{border-color:#e9edf6}
footer{visibility:hidden}
@media(max-width:700px){.block-container{padding:1rem}.hero{padding:27px 23px;border-radius:22px}.hero h1{font-size:39px}.hero:after{right:-20%;font-size:150px}}

/* True pointer-aware interaction: hover, focus and active pointer feedback */
:root{--pointer-glow:rgba(111,101,231,.16)}
@media (hover:hover) and (pointer:fine){
  .feature,.stat,.soft-panel,.tip,.hero,.top-logo,
  div[data-testid="stChatMessage"],[data-testid="stVerticalBlockBorderWrapper"]{
    position:relative;isolation:isolate;overflow:hidden;
  }
  .feature:before,.stat:before,.soft-panel:before,.tip:before,
  div[data-testid="stChatMessage"]:before,
  [data-testid="stVerticalBlockBorderWrapper"]:before{
    content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;
    opacity:0;transition:opacity .25s ease;
    background:radial-gradient(260px circle at var(--mx,50%) var(--my,50%),rgba(111,101,231,.13),transparent 72%);
  }
  .feature:hover:before,.stat:hover:before,.soft-panel:hover:before,.tip:hover:before,
  div[data-testid="stChatMessage"]:hover:before,
  [data-testid="stVerticalBlockBorderWrapper"]:hover:before{opacity:1}
  .feature:hover,.stat:hover,.soft-panel:hover{transform:translateY(-7px) scale(1.012);box-shadow:0 20px 42px #3446a326;border-color:#bfcaff}
  .feature:active,.stat:active{transform:translateY(-2px) scale(.995)}
  .top-logo:hover{transform:rotate(-8deg) scale(1.09);box-shadow:0 12px 28px #5966cf55}
  .hero:hover{box-shadow:0 24px 65px #27387838}
  .stButton>button:hover,.stDownloadButton button:hover{transform:translateY(-3px);box-shadow:0 12px 26px #465cc53b}
  input:hover,textarea:hover{border-color:#9a91ef!important}
  a,button,[role="button"],label{cursor:pointer}
}
@media (hover:none),(pointer:coarse){
  .feature:active,.stat:active,.soft-panel:active{transform:scale(.985);box-shadow:0 10px 24px #3446a322}
}
\n/* Hide Streamlit chrome and make the app feel like a standalone website */
[data-testid="stSidebar"],[data-testid="collapsedControl"]{display:none!important}
#MainMenu,footer,header[data-testid="stHeader"],[data-testid="stToolbar"],
[data-testid="stDecoration"],[data-testid="stStatusWidget"]{visibility:hidden!important;height:0!important}
[data-testid="stAppViewContainer"]{background:#f7f8fc}
[data-testid="stMain"]{background:transparent}
.block-container{max-width:1240px;padding-top:1.4rem}
[data-testid="stVerticalBlock"]{gap:1rem}
.stRadio>label{display:none!important}
header[data-testid="stHeader"]{background:transparent}
.top-brand{display:flex;align-items:center;gap:13px;margin:0 0 20px;padding:4px 2px}
.top-logo{width:48px;height:48px;display:grid;place-items:center;border-radius:16px;background:linear-gradient(135deg,#344fca,#8873ed);font-size:24px;box-shadow:0 9px 24px #5264c52c}
.top-name{font-family:'Plus Jakarta Sans';font-size:20px;line-height:1.1;font-weight:800;color:#172554;letter-spacing:-.5px}
.top-name span{color:#6959d7}
.top-caption{font-size:9px;font-weight:800;letter-spacing:2px;color:#8b93ad;margin-top:5px}
.top-spacer{flex:1}
.top-status{font-size:10px;letter-spacing:1.2px;font-weight:800;color:#7c86a3;background:white;border:1px solid #e8eaf3;padding:10px 14px;border-radius:99px}
.status-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#39c99b;margin-right:7px;box-shadow:0 0 0 4px #39c99b20}
div[role="radiogroup"]{display:flex;gap:9px;background:#eef0f8;padding:7px;border-radius:16px;width:max-content;max-width:100%;margin:0 0 22px}
div[role="radiogroup"] label{border-radius:11px!important;padding:9px 17px!important;border:1px solid transparent!important;transition:all .22s ease!important;font-weight:700!important;color:#66708e!important}
div[role="radiogroup"] label:hover{background:#fff!important;transform:translateY(-2px);box-shadow:0 5px 15px #202d6414}
div[role="radiogroup"] label[data-checked="true"]{background:linear-gradient(100deg,#3157d5,#7158dc)!important;color:white!important;box-shadow:0 7px 18px #5364c53d}
div[role="radiogroup"] label[data-checked="true"] *{color:white!important}
.hero{animation:heroIn .7s cubic-bezier(.2,.8,.2,1) both}
@keyframes heroIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}
.feature,.stat,.soft-panel{transition:transform .28s ease,box-shadow .28s ease,border-color .28s ease}
.feature:hover,.stat:hover,.soft-panel:hover{transform:translateY(-6px);box-shadow:0 18px 38px #2738781b;border-color:#cbd4fa}
.feature-icon{transition:transform .3s ease,filter .3s ease}
.feature:hover .feature-icon{transform:rotate(-7deg) scale(1.09);filter:saturate(1.2)}
.stButton>button{transition:transform .2s ease,box-shadow .2s ease,filter .2s ease}
.stButton>button:hover,.stDownloadButton button:hover{transform:translateY(-2px);box-shadow:0 9px 20px #465cc52b;filter:brightness(1.04)}
.stTextInput input:focus,.stTextArea textarea:focus{border-color:#7b70e5!important;box-shadow:0 0 0 3px #7868e51c!important}
@media(max-width:700px){
 .block-container{padding:.9rem}
 .top-brand{gap:9px}.top-logo{width:42px;height:42px}
 .top-name{font-size:17px}.top-status{font-size:8px;padding:8px}
 div[role="radiogroup"]{width:100%;gap:3px;justify-content:space-between}
 div[role="radiogroup"] label{padding:8px 9px!important;font-size:11px!important}
}
</style>
""", unsafe_allow_html=True)

# ── Gemini ───────────────────────────────────────────────────────────────────
def get_api_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", "") or st.secrets.get("GOOGLE_API_KEY", "")
    except Exception:
        return ""

def ask_gemini(prompt, instruction):
    key = get_api_key()
    if not key:
        raise RuntimeError("Gemini API key missing. Add GEMINI_API_KEY in Streamlit → App settings → Secrets.")
    client = genai.Client(api_key=key)
    model = st.secrets.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    config = types.GenerateContentConfig(system_instruction=instruction, temperature=0.55, max_output_tokens=4096)
    response = client.models.generate_content(model=model, contents=prompt, config=config)
    if not getattr(response, "text", None):
        raise RuntimeError("Gemini returned an empty response. Please try again.")
    return response.text

# ── Clean top navigation (no sidebar) ──────────────────────────────────────
# Change the navigation key only from callbacks, before the radio widget is
# instantiated on the next rerun. This avoids StreamlitWidgetAlreadyInstantiatedError.
def navigate_to(page_name):
    st.session_state.page_choice = page_name

st.markdown("""
<div class="top-brand">
  <div class="top-logo">🎓</div>
  <div><div class="top-name">BZPHS <span>KPD</span></div><div class="top-caption">LEARNING STUDIO</div></div>
  <div class="top-spacer"></div>
  <div class="top-status"><span class="status-dot"></span> YOUR LEARNING SPACE</div>
</div>
""", unsafe_allow_html=True)
page = st.radio("Navigation", ["Overview", "AI Tutor", "Study Studio", "About"],
                horizontal=True, label_visibility="collapsed", key="page_choice")

# ── Shared page masthead ─────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero">
 <div class="eyebrow">WELCOME TO YOUR LEARNING SPACE</div>
 <h1>Learn beyond<br>the classroom.</h1>
 <p>Curiosity is the beginning of every great idea. Explore subjects, ask questions and build confidence with your personal AI learning companion.</p>
 <span class="hero-pill">✦ &nbsp; BZPHS KPD · LEARN &nbsp; • &nbsp; GROW &nbsp; • &nbsp; ACHIEVE</span>
</div>
""", unsafe_allow_html=True)

if page == "Overview":
    st.markdown('<div class="section-kicker">YOUR LEARNING DASHBOARD</div><div class="section-title">A little help goes a long way.</div><div class="section-sub">Everything you need to make your next learning session count.</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for col, label, value in [(cols[0],"YOUR AI COMPANION","Always ready"),(cols[1],"LEARNING TOOLS","Notes · Quizzes"),(cols[2],"POWERED BY","Gemini AI")]:
        with col:
            st.markdown(f'<div class="stat"><div class="stat-label">{label}</div><div class="stat-value">{value}</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">EXPLORE</div><div class="section-title">Choose your learning path</div><div class="section-sub">Pick a tool and get started at your own pace.</div>', unsafe_allow_html=True)
    a,b = st.columns(2)
    with a:
        st.markdown('<div class="feature"><div class="feature-icon" style="background:#edf0ff">💬</div><h3>AI Tutor</h3><p>Ask questions, understand difficult concepts and get clear, friendly explanations whenever you need help.</p></div>', unsafe_allow_html=True)
        st.write("")
        st.button("Open AI Tutor  →", key="goto_tutor", use_container_width=True,
                  on_click=navigate_to, args=("AI Tutor",))
    with b:
        st.markdown('<div class="feature"><div class="feature-icon" style="background:#e8f8f6">📚</div><h3>Study Studio</h3><p>Turn any topic into revision notes, step-by-step explanations, practice questions and quick quizzes.</p></div>', unsafe_allow_html=True)
        st.write("")
        st.button("Open Study Studio  →", key="goto_study", use_container_width=True,
                  on_click=navigate_to, args=("Study Studio",))
    st.markdown('<div class="tip">💡 <b>Learning tip:</b> Ask “explain it like I am new to this topic” whenever a concept feels difficult. Understanding comes before memorising.</div>', unsafe_allow_html=True)

elif page == "AI Tutor":
    st.markdown('<div class="section-kicker">YOUR PERSONAL LEARNING COMPANION</div><div class="section-title">Talk it through with your AI Tutor.</div><div class="section-sub">No question is too small. Ask, explore, and follow up.</div>', unsafe_allow_html=True)
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if not st.session_state.chat_history:
        st.markdown('<div class="soft-panel"><h3 style="margin:0;color:#202e62">👋 Hello, learner!</h3><p style="color:#77819b;margin:7px 0 0">I can help explain lessons, simplify tough topics, practise questions and explore new ideas. What would you like to learn today?</p></div>', unsafe_allow_html=True)
    for item in st.session_state.chat_history:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])
    prompt = st.chat_input("Type your question here…")
    if prompt:
        st.session_state.chat_history.append({"role":"user","content":prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Your tutor is thinking…"):
                try:
                    history = "\n".join(f'{m["role"]}: {m["content"]}' for m in st.session_state.chat_history[-12:])
                    answer = ask_gemini(history, "You are the friendly BZPHS KPD AI Tutor. Teach in simple, age-appropriate language. Use examples, clear steps and encouragement. Ask a clarifying question if needed. Do not invent facts.")
                    st.markdown(answer)
                    st.session_state.chat_history.append({"role":"assistant","content":answer})
                except Exception as e:
                    st.error(str(e))
    if st.session_state.chat_history and st.button("↺ Clear chat"):
        st.session_state.chat_history = []
        st.rerun()

elif page == "Study Studio":
    st.markdown('<div class="section-kicker">MAKE EVERY STUDY SESSION COUNT</div><div class="section-title">Your Study Studio.</div><div class="section-sub">Create learning material that matches your topic, class and pace.</div>', unsafe_allow_html=True)
    with st.container(border=True):
        topic = st.text_input("What topic are you studying?", placeholder="e.g. Photosynthesis, Fractions, Indian Constitution")
        c1,c2 = st.columns(2)
        with c1:
            grade = st.text_input("Class / grade", placeholder="e.g. Class 8")
        with c2:
            language = st.selectbox("Preferred language", ["Simple English", "Telugu", "English + Telugu"])
        task = st.selectbox("Choose a learning activity", ["Explain this topic simply", "Create concise revision notes", "Generate 10 practice questions with answers", "Create a multiple-choice quiz with answer key", "Teach me step by step"])
        extra = st.text_area("Anything else? (optional)", placeholder="Mention a chapter, difficulty level or specific concept…", height=90)
        generate = st.button("✨  Create my study material", type="primary", use_container_width=True)
    if generate:
        if not topic.strip():
            st.warning("Enter a topic to get started.")
        else:
            prompt = f"Topic: {topic}\nClass: {grade or 'Not specified'}\nActivity: {task}\nLanguage: {language}\nExtra instructions: {extra or 'None'}"
            with st.spinner("Building your study material…"):
                try:
                    result = ask_gemini(prompt, "You are an excellent, supportive school teacher for BZPHS KPD. Create accurate, age-appropriate, structured learning material. Follow the requested language. Use headings, examples and clear formatting.")
                    st.markdown('<div class="section-kicker">YOUR GENERATED MATERIAL</div><div class="section-title">Ready when you are.</div>', unsafe_allow_html=True)
                    with st.container(border=True):
                        st.markdown(result)
                    st.download_button("⬇ Download study material", result, file_name="BZPHS_KPD_Study_Material.md", mime="text/markdown")
                except Exception as e:
                    st.error(str(e))

elif page == "About":
    st.markdown('<div class="section-kicker">OUR PURPOSE</div><div class="section-title">A learning space built around curiosity.</div><div class="section-sub">Simple tools. Clear explanations. More confidence in every lesson.</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("### 🎓 BZPHS KPD")
        st.write("BZPHS KPD is a Gemini-powered educational web application designed to support learning through conversation, explanations, revision notes and practice activities.")
        st.write("**Built with**")
        st.markdown("- Streamlit for the interactive website\n- Google Gemini API for AI-powered learning\n- Python for application logic")
    st.markdown('<div class="tip">📘 AI-generated answers can occasionally be inaccurate. Use your textbooks and teachers to verify important academic information.</div>', unsafe_allow_html=True)

st.markdown("<br><hr><div style='text-align:center;color:#929ab0;font-size:12px;letter-spacing:.4px'>© "+str(datetime.now().year)+" BZPHS KPD &nbsp; · &nbsp; MADE FOR CURIOUS MINDS</div>", unsafe_allow_html=True)
