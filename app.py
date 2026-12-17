import streamlit as st
from google import genai
from google.genai import types
from datetime import datetime

st.set_page_config(
    page_title="BZPHS KPD | Learning Studio",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Premium visual system ────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');
:root{
 --ink:#17213f;--muted:#69758f;--blue:#3659d9;--violet:#7864e8;
 --line:#e9e6f2;--paper:#fbfaff;--mint:#dff8ef;--sky:#e9efff;--sun:#fff2cc;--pink:#ffe8ef;
}
*{box-sizing:border-box}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:radial-gradient(circle at 8% 8%,#f0edff 0,transparent 24%),radial-gradient(circle at 95% 30%,#fff3e8 0,transparent 22%),var(--paper);color:var(--ink)}
[data-testid="stSidebar"],[data-testid="collapsedControl"]{display:none!important}
#MainMenu,footer,header[data-testid="stHeader"],[data-testid="stToolbar"],
[data-testid="stDecoration"],[data-testid="stStatusWidget"]{visibility:hidden!important;height:0!important}
[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:var(--paper)}
.block-container{max-width:1280px;padding:1.35rem 2.2rem 2.8rem}
[data-testid="stVerticalBlock"]{gap:1rem}
.top-brand{display:flex;align-items:center;gap:13px;margin:0 0 18px;padding:5px 2px}
.top-logo{width:48px;height:48px;display:grid;place-items:center;border-radius:16px;background:linear-gradient(140deg,#3558d7,#8c75ee);font-size:24px;box-shadow:0 10px 25px #5264c536;transition:.25s}
.top-logo:hover{transform:rotate(-7deg) scale(1.07)}
.top-name{font-family:'Plus Jakarta Sans';font-size:20px;line-height:1.05;font-weight:800;color:#17213f;letter-spacing:-.6px}
.top-name span{color:#6d5cdb}
.top-caption{font-size:9px;font-weight:800;letter-spacing:2.1px;color:#929bb0;margin-top:6px}
.top-spacer{flex:1}
.top-status{font-size:10px;letter-spacing:1px;font-weight:800;color:#71809b;background:#fff;border:1px solid var(--line);padding:10px 14px;border-radius:99px}
.status-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#37c99b;margin-right:8px;box-shadow:0 0 0 4px #37c99b20}
div[role="radiogroup"]{display:flex;gap:7px;background:#eceef6;padding:6px;border-radius:15px;width:max-content;max-width:100%;margin:0 0 22px}
div[role="radiogroup"] label{border-radius:10px!important;padding:9px 17px!important;border:1px solid transparent!important;transition:all .2s ease!important;font-weight:700!important;color:#65718d!important}
div[role="radiogroup"] label:hover{background:#fff!important;transform:translateY(-2px);box-shadow:0 5px 15px #202d6414}
div[role="radiogroup"] label[data-checked="true"]{background:linear-gradient(105deg,#3157d5,#7864e8)!important;color:white!important;box-shadow:0 7px 18px #5364c53d}
div[role="radiogroup"] label[data-checked="true"] *{color:white!important}
.stRadio>label{display:none!important}
.hero{position:relative;isolation:isolate;overflow:hidden;padding:46px 48px;border-radius:30px;background:linear-gradient(112deg,#24346f 0%,#4656b5 52%,#8870dc 100%);box-shadow:0 22px 60px #52449a20;color:#fff;animation:rise .65s ease both}
.hero:before{content:"";position:absolute;z-index:-1;width:430px;height:430px;right:4%;top:-285px;border:1px solid #ffffff27;border-radius:50%;box-shadow:0 0 0 42px #ffffff09,0 0 0 90px #ffffff06}
.hero:after{content:"✦";position:absolute;z-index:-1;right:10%;bottom:-105px;font-size:270px;color:#ffffff10}
.eyebrow{font-size:10px;font-weight:800;letter-spacing:2.6px;text-transform:uppercase;color:#bfccff}
.hero h1{font-family:'Plus Jakarta Sans';font-size:clamp(39px,5.1vw,64px);line-height:1.04;letter-spacing:-2.8px;color:#fff;margin:15px 0 15px;font-weight:800}
.hero p{max-width:650px;color:#e1e8ff;font-size:15px;line-height:1.8;margin:0}
.hero-pill{display:inline-flex;align-items:center;gap:8px;margin-top:25px;padding:9px 14px;border:1px solid #ffffff45;border-radius:99px;background:#ffffff17;color:#f3f5ff;font-size:11px;font-weight:700;letter-spacing:.3px}
.student-note{display:inline-flex;align-items:center;gap:7px;margin-top:12px;padding:7px 11px;border-radius:10px;background:#fff3ce;color:#72551a;font-size:10px;font-weight:800;letter-spacing:.7px;transform:rotate(-1deg)}
.doodle{display:inline-block;font-size:19px;margin-left:9px;transform:rotate(9deg)}
.page-hero{padding:27px 31px;border-radius:23px;background:linear-gradient(110deg,#182650,#354b91 65%,#6256bd);color:#fff;box-shadow:0 15px 38px #253a791c}
.page-hero .eyebrow{color:#c4d0ff}
.page-hero h1{font-family:'Plus Jakarta Sans';font-size:clamp(27px,3vw,38px);line-height:1.15;letter-spacing:-1.3px;margin:8px 0;color:#fff}
.page-hero p{color:#e0e7ff;margin:0;font-size:14px;line-height:1.65}
.section-kicker{font-size:10px;letter-spacing:2.1px;text-transform:uppercase;font-weight:800;color:#8791aa;margin:28px 0 9px}
.section-title{font-family:'Plus Jakarta Sans';font-size:26px;font-weight:800;letter-spacing:-.8px;color:#182344;margin:0 0 5px}
.section-sub{color:#7b869e;font-size:13px;margin:0 0 17px;line-height:1.6}
.stat{height:100%;background:#fff;border:1px solid var(--line);border-radius:19px;padding:18px 20px;box-shadow:0 7px 24px #26345d09;transition:.25s}
.stat:hover{transform:translateY(-7px) scale(1.025);box-shadow:0 18px 38px #6d5cbd25;border-color:#b9b0f1;background:linear-gradient(145deg,#fff,#faf8ff)}
.stat-label{font-size:10px;letter-spacing:1.4px;text-transform:uppercase;color:#8b95aa;font-weight:800}
.stat-value{font-family:'Plus Jakarta Sans';font-size:21px;font-weight:800;color:#26376c;margin-top:8px}
.feature{height:100%;min-height:205px;background:#fff;border:1px solid var(--line);border-radius:22px;padding:23px;box-shadow:0 8px 28px #202d640a;transition:transform .28s,box-shadow .28s,border-color .28s;position:relative;overflow:hidden}
.feature:after{content:"";position:absolute;width:130px;height:130px;right:-65px;bottom:-75px;border-radius:50%;background:#eef1ff;transition:transform .35s}
.feature:hover{transform:translateY(-9px) scale(1.012);box-shadow:0 22px 46px #6d5cbd29;border-color:#b9b0f1;background:linear-gradient(145deg,#fff,#fcfaff)}
.feature:hover:after{transform:scale(1.7)}
.feature-icon{width:50px;height:50px;border-radius:16px;display:grid;place-items:center;font-size:23px;margin-bottom:19px;transition:transform .3s}
.feature:hover .feature-icon{transform:rotate(-9deg) scale(1.16);box-shadow:0 8px 18px #7864e82a}
.feature:active{transform:translateY(-3px) scale(.99)}
.stat,.feature,.soft-panel,.page-hero,.hero,.stButton>button,.stDownloadButton button{ -webkit-tap-highlight-color:transparent}
@media(hover:hover) and (pointer:fine){
 .feature,.stat,.soft-panel,.page-hero,.hero{transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s ease,border-color .25s ease,background .25s ease}
 .feature:hover,.stat:hover,.soft-panel:hover{outline:2px solid #c9c0ff;outline-offset:2px}
 .feature:hover:before,.stat:hover:before,.soft-panel:hover:before{opacity:1}
 .feature:before,.stat:before,.soft-panel:before{content:"";position:absolute;inset:0;pointer-events:none;border-radius:inherit;opacity:0;transition:opacity .2s;background:radial-gradient(220px circle at 50% 50%,rgba(125,105,230,.13),transparent 75%)}
 .stButton>button:hover,.stDownloadButton button:hover{transform:translateY(-3px) scale(1.01);box-shadow:0 12px 25px #6655c53b;border-color:#b8aff0}
 div[role="radiogroup"] label:hover{transform:translateY(-3px) scale(1.025)!important;box-shadow:0 9px 20px #6554bf26!important}
 input:hover,textarea:hover{border-color:#a69be9!important}
}
.feature h3{font-family:'Plus Jakarta Sans';font-size:18px;color:#172554;margin:0 0 8px;font-weight:800}
.feature p{font-size:13px;color:#74809a;line-height:1.7;margin:0;max-width:360px}
.feature-tag{display:inline-block;margin-top:17px;color:#5e65c6;font-size:10px;font-weight:800;letter-spacing:1px;text-transform:uppercase}
.soft-panel{position:relative;overflow:hidden;background:#fff;border:1px solid var(--line);border-radius:22px;padding:23px;box-shadow:0 8px 28px #202d6409}
.stat{position:relative;overflow:hidden}
.tip{border-radius:16px;padding:15px 18px;background:#edf1ff;border:1px solid #dfe5ff;color:#3b4b89;font-size:13px;line-height:1.7}
.stButton>button,.stDownloadButton button{border-radius:12px;font-weight:700;min-height:44px;border:1px solid #dce2f2;transition:transform .2s,box-shadow .2s,filter .2s}
.stButton>button[kind="primary"]{background:linear-gradient(105deg,#3157d5,#7864e8);border:0;color:white;box-shadow:0 8px 20px #5264c52b}
.stButton>button:hover,.stDownloadButton button:hover{transform:translateY(-2px);box-shadow:0 10px 23px #465cc52b;filter:brightness(1.04)}
.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]{border-radius:12px!important}
.stTextInput input:focus,.stTextArea textarea:focus{border-color:#7b70e5!important;box-shadow:0 0 0 3px #7868e51c!important}
[data-testid="stChatMessage"]{border:1px solid #e9edf7;border-radius:18px;background:#fff;padding:14px 16px;box-shadow:0 5px 18px #202d6408}
[data-testid="stChatInput"]{border-radius:16px}
[data-testid="stChatInput"] textarea{font-family:'DM Sans',sans-serif}
[data-testid="stForm"]{background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px}
[data-testid="stExpander"]{background:#fff;border:1px solid var(--line);border-radius:14px}
hr{border-color:#e9edf6}
.footer{border-top:1px solid #e5e9f2;margin-top:45px;padding:20px 0 5px;text-align:center;color:#9aa3b6;font-size:11px;letter-spacing:.4px}
@keyframes rise{from{opacity:0;transform:translateY(13px)}to{opacity:1;transform:translateY(0)}}
@media(hover:hover) and (pointer:fine){
 .feature,.stat,.soft-panel{cursor:default}
 .hero:hover,.page-hero:hover{box-shadow:0 25px 65px #27387832}
}
@media(max-width:760px){
 .block-container{padding:.9rem .85rem 2rem}
 .top-brand{gap:9px}.top-logo{width:42px;height:42px}.top-name{font-size:17px}
 .top-status{font-size:8px;padding:8px 9px;letter-spacing:.5px}
 div[role="radiogroup"]{width:100%;gap:3px;justify-content:space-between;margin-bottom:15px}
 div[role="radiogroup"] label{padding:8px 8px!important;font-size:10px!important}
 .hero{padding:29px 23px;border-radius:23px}.hero h1{font-size:40px;letter-spacing:-1.8px}
 .hero:after{right:-20%;font-size:160px}
 .page-hero{padding:23px 20px}
 .section-title{font-size:23px}
 .feature{min-height:190px;padding:19px}
}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
""", unsafe_allow_html=True)

# ── Gemini connection ────────────────────────────────────────────────────────
def get_api_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", "") or st.secrets.get("GOOGLE_API_KEY", "")
    except Exception:
        return ""

def ask_gemini(prompt, instruction):
    key = get_api_key()
    if not key:
        raise RuntimeError("Gemini API key missing. Add GEMINI_API_KEY in Streamlit → Manage app → Settings → Secrets.")
    client = genai.Client(api_key=key)
    model = st.secrets.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    config = types.GenerateContentConfig(
        system_instruction=instruction,
        temperature=0.55,
        max_output_tokens=4096,
    )
    response = client.models.generate_content(model=model, contents=prompt, config=config)
    if not getattr(response, "text", None):
        raise RuntimeError("Gemini returned an empty response. Please try again.")
    return response.text

# ── Navigation ───────────────────────────────────────────────────────────────
def navigate_to(page_name):
    st.session_state.page_choice = page_name

st.markdown("""
<div class="top-brand">
 <div class="top-logo">🎓</div>
 <div><div class="top-name">BZPHS <span>KPD</span></div><div class="top-caption">LEARNING STUDIO · EST. FOR CURIOUS MINDS</div></div>
 <div class="top-spacer"></div>
 <div class="top-status"><span class="status-dot"></span> LEARNING SPACE</div>
</div>
""", unsafe_allow_html=True)

page = st.radio(
    "Navigation",
    ["Overview", "AI Tutor", "Study Studio", "About"],
    horizontal=True,
    label_visibility="collapsed",
    key="page_choice",
)

# ── Overview ─────────────────────────────────────────────────────────────────
if page == "Overview":
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">A LITTLE CURIOSITY GOES A LONG WAY</div>
      <h1>Big ideas start<br>with little questions.</h1>
      <p>Hey, learner! Explore cool ideas, make tricky lessons easier and learn at your own pace. This is your space to ask, try, make mistakes and grow.</p>
      <span class="hero-pill">✦ &nbsp; ASK · DISCOVER · PRACTISE · GROW</span><br><span class="student-note">✎ &nbsp; MADE BY STUDENTS, FOR STUDENTS</span><span class="doodle">✿</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-kicker">YOUR LEARNING SPACE</div><div class="section-title">Everything starts with curiosity.</div><div class="section-sub">A focused set of tools to help you learn at your own pace.</div>', unsafe_allow_html=True)

    metrics = st.columns(2, gap="large")
    for col, label, value in [
        (metrics[0], "YOUR STUDY BUDDY", "Always here to help"),
        (metrics[1], "YOUR STUDY TOOLKIT", "Notes · Quizzes · Practice"),
    ]:
        with col:
            st.markdown(f'<div class="stat"><div class="stat-label">{label}</div><div class="stat-value">{value}</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-kicker">CHOOSE YOUR PATH</div><div class="section-title">How would you like to learn today?</div><div class="section-sub">Start a conversation or create your own study material.</div>', unsafe_allow_html=True)
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown('<div class="feature"><div class="feature-icon" style="background:#edf0ff">💬</div><h3>AI Tutor</h3><p>Ask anything about your lessons. Get friendly explanations, examples and step-by-step help that makes complex ideas easier to understand.</p><span class="feature-tag">Ask · Understand · Explore</span></div>', unsafe_allow_html=True)
        st.write("")
        st.button("Start learning with AI Tutor  →", key="goto_tutor", use_container_width=True, on_click=navigate_to, args=("AI Tutor",))
    with right:
        st.markdown('<div class="feature"><div class="feature-icon" style="background:#e7f8f3">📚</div><h3>Study Studio</h3><p>Build revision notes, practice questions, multiple-choice quizzes and clear topic explanations in your preferred language.</p><span class="feature-tag">Create · Revise · Practise</span></div>', unsafe_allow_html=True)
        st.write("")
        st.button("Open your Study Studio  →", key="goto_study", use_container_width=True, on_click=navigate_to, args=("Study Studio",))

    st.markdown('<div class="tip">💡 <b>Study tip:</b> Try explaining a new concept in your own words. If you can teach it simply, you are well on your way to understanding it.</div>', unsafe_allow_html=True)

# ── AI Tutor ─────────────────────────────────────────────────────────────────
elif page == "AI Tutor":
    st.markdown("""
    <div class="page-hero">
      <div class="eyebrow">NO QUESTION IS TOO SMALL</div>
      <h1>Let's make it make sense.</h1>
      <p>Ask questions, explore ideas and work through difficult concepts one step at a time.</p>
    </div>
    """, unsafe_allow_html=True)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.markdown('<div class="section-kicker">CONVERSATION</div><div class="section-title">Your AI Tutor is listening.</div><div class="section-sub">Type a question below to begin. You can ask follow-up questions too.</div>', unsafe_allow_html=True)

    if not st.session_state.chat_history:
        st.markdown('<div class="soft-panel"><div style="font-size:27px;margin-bottom:8px">👋</div><h3 style="font-family:Plus Jakarta Sans;color:#202e62;margin:0 0 7px">Welcome! What are we learning today?</h3><p style="color:#77819b;margin:0;line-height:1.7">I can simplify lessons, explain difficult words, give examples and help you practise. There are no silly questions here.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-kicker">TRY ASKING</div>', unsafe_allow_html=True)
        prompts = st.columns(3)
        for index, (col, suggestion) in enumerate(zip(prompts, ["Explain photosynthesis simply", "What is a fraction?", "Help me understand gravity"])):
            with col:
                st.button(
                    suggestion,
                    key=f"suggest_{index}",
                    use_container_width=True,
                    on_click=lambda q=suggestion: st.session_state.update({"pending_prompt": q}),
                )

    for item in st.session_state.chat_history:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

    prompt = st.chat_input("Ask your tutor anything…")
    if not prompt and st.session_state.get("pending_prompt"):
        prompt = st.session_state.pop("pending_prompt")

    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Your tutor is thinking…"):
                try:
                    history = "\n".join(f'{m["role"]}: {m["content"]}' for m in st.session_state.chat_history[-12:])
                    answer = ask_gemini(
                        history,
                        "You are the friendly BZPHS KPD AI Tutor. Teach in simple, age-appropriate language. Use examples, clear steps and encouragement. Ask a clarifying question if needed. Do not invent facts.",
                    )
                    st.markdown(answer)
                    st.session_state.chat_history.append({"role": "assistant", "content": answer})
                except Exception as e:
                    st.error(str(e))

    if st.session_state.chat_history:
        c1, c2 = st.columns([1, 5])
        with c1:
            if st.button("↺ Clear conversation", use_container_width=True):
                st.session_state.chat_history = []
                st.rerun()
        with c2:
            st.caption("Your conversation is kept in this active app session and is not saved as a permanent student record.")

# ── Study Studio ─────────────────────────────────────────────────────────────
elif page == "Study Studio":
    st.markdown("""
    <div class="page-hero">
      <div class="eyebrow">YOUR NOTES, YOUR WAY, YOUR PACE</div>
      <h1>Make every study session count.</h1>
      <p>Choose a topic, set your learning preferences and create useful study resources in seconds.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-kicker">BUILD YOUR LEARNING MATERIAL</div><div class="section-title">What would you like to work on?</div><div class="section-sub">Add a topic and tailor the result to your class, language and learning goal.</div>', unsafe_allow_html=True)

    with st.form("study_studio_form"):
        topic = st.text_input("Topic or chapter", placeholder="e.g. Photosynthesis, Fractions, Indian Constitution")
        c1, c2 = st.columns(2)
        with c1:
            grade = st.text_input("Class / grade", placeholder="e.g. Class 8")
        with c2:
            language = st.selectbox("Preferred language", ["Simple English", "Telugu", "English + Telugu"])
        task = st.selectbox(
            "Choose a learning activity",
            [
                "Explain this topic simply",
                "Create concise revision notes",
                "Generate 10 practice questions with answers",
                "Create a multiple-choice quiz with answer key",
                "Teach me step by step",
            ],
        )
        extra = st.text_area("Additional instructions (optional)", placeholder="Mention a chapter, difficulty level or specific concept…", height=100)
        generate = st.form_submit_button("✨  Create my study material", type="primary", use_container_width=True)

    if generate:
        if not topic.strip():
            st.warning("Enter a topic to get started.")
        else:
            prompt = f"Topic: {topic}\nClass: {grade or 'Not specified'}\nActivity: {task}\nLanguage: {language}\nExtra instructions: {extra or 'None'}"
            with st.spinner("Your study material is being prepared…"):
                try:
                    result = ask_gemini(
                        prompt,
                        "You are an excellent, supportive school teacher for BZPHS KPD. Create accurate, age-appropriate, structured learning material. Follow the requested language. Use headings, examples and clear formatting.",
                    )
                    st.session_state.study_result = result
                    st.session_state.study_topic = topic
                except Exception as e:
                    st.error(str(e))

    if st.session_state.get("study_result"):
        st.markdown('<div class="section-kicker">YOUR GENERATED RESOURCE</div><div class="section-title">Ready for your next study session.</div><div class="section-sub">Review your material below or save a copy for revision.</div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown(st.session_state.study_result)
        st.download_button(
            "⬇ Download study material",
            st.session_state.study_result,
            file_name="BZPHS_KPD_Study_Material.md",
            mime="text/markdown",
            use_container_width=True,
        )

# ── About ────────────────────────────────────────────────────────────────────
elif page == "About":
    st.markdown("""
    <div class="page-hero">
      <div class="eyebrow">A STUDENT-FRIENDLY LEARNING CORNER</div>
      <h1>Built for curious minds.</h1>
      <p>A simple, supportive digital space that helps students ask better questions and grow their confidence.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-kicker">OUR PURPOSE</div><div class="section-title">Learning should feel approachable.</div><div class="section-sub">BZPHS KPD brings helpful AI learning tools together in one clean, student-friendly website.</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("### 🎓 BZPHS KPD")
        st.write("BZPHS KPD is a student-friendly learning website created to make studying feel simpler, more creative and more enjoyable through friendly explanations, revision notes and practice activities.")
        st.write("**Built with**")
        st.markdown("- Python and Streamlit for the interactive website\n- Google Gemini API for AI-powered learning support\n- Custom CSS for the visual design and responsive experience")
    st.markdown('<div class="tip">📘 AI-generated answers can occasionally be inaccurate. Use your textbooks and teachers to verify important academic information.</div>', unsafe_allow_html=True)

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown(
    f'<div class="footer">© {datetime.now().year} <b>BZPHS KPD</b> &nbsp;·&nbsp; LEARN WITH CURIOSITY &nbsp;·&nbsp; GROW WITH CONFIDENCE</div>',
    unsafe_allow_html=True,
)
