"""
╔══════════════════════════════════════════════════════════════╗
║          🎓 DoubtSolve AI — Mega Edition                    ║
║   Gemini 1.5 Flash + PIL + gTTS + Plotly + Full Features    ║
╚══════════════════════════════════════════════════════════════╝

RUN:  streamlit run doubtsolve_app.py
"""

import streamlit as st
import google.generativeai as genai
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from gtts import gTTS
import plotly.graph_objects as go
import plotly.express as px
import io
import base64
import datetime
import textwrap
import random
import os
import json
import re

# ══════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="DoubtSolve AI 🎓",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════
#  FULL CUSTOM CSS
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Baloo+2:wght@700;800&display=swap');

html, body, [class*="css"] { font-family: 'Nunito', sans-serif; }

/* ── Background ── */
.stApp {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    min-height: 100vh;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: rgba(10, 8, 30, 0.97) !important;
    border-right: 1px solid #2a2a5a;
}
section[data-testid="stSidebar"] * { color: #ddd !important; }

/* ── Header ── */
.app-header {
    background: linear-gradient(90deg, rgba(240,147,251,0.15), rgba(245,87,108,0.15));
    border: 1px solid rgba(240,147,251,0.3);
    border-radius: 20px;
    padding: 1.5rem 2rem;
    text-align: center;
    margin-bottom: 1.5rem;
}
.app-title {
    font-family: 'Baloo 2', cursive;
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, #f093fb, #f5576c, #fda085, #43e97b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    line-height: 1.1;
}
.app-subtitle { color: #aaa; font-size: 1rem; margin-top: 0.3rem; }
.live-badge {
    display: inline-block;
    background: #f5576c;
    color: white;
    font-size: 0.7rem;
    font-weight: 800;
    padding: 2px 10px;
    border-radius: 20px;
    animation: blink 1.5s infinite;
    margin-left: 8px;
    vertical-align: middle;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.4} }

/* ── Mode Cards ── */
.mode-row { display: flex; gap: 14px; margin: 1rem 0; }
.mode-card {
    flex: 1;
    background: rgba(255,255,255,0.05);
    border: 2px solid #333;
    border-radius: 18px;
    padding: 1.2rem 0.8rem;
    text-align: center;
    cursor: pointer;
    transition: all 0.25s;
}
.mode-card:hover { transform: translateY(-5px); border-color: #f093fb; }
.mode-selected { border-color: #f5576c !important; background: rgba(245,87,108,0.12) !important; }
.mode-emoji { font-size: 2.8rem; }
.mode-label { font-weight: 800; font-size: 0.9rem; color: #fff; margin-top: 6px; }
.mode-desc { font-size: 0.72rem; color: #999; margin-top: 3px; }

/* ── Answer Card ── */
.answer-card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 20px;
    padding: 1.8rem;
    position: relative;
    margin-top: 1rem;
}
.answer-header {
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
    opacity: 0.7;
}
.answer-body {
    font-size: 1.05rem;
    line-height: 1.8;
    color: #f0f0f0;
    white-space: pre-wrap;
}
.subject-chip {
    display: inline-block;
    padding: 4px 16px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 700;
    margin-bottom: 0.8rem;
}

/* ── Points Badge ── */
.points-flash {
    background: linear-gradient(90deg, #f7971e, #ffd200);
    color: #000;
    font-weight: 900;
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 0.82rem;
    display: inline-block;
}

/* ── Chat bubble ── */
.chat-user {
    background: rgba(240,147,251,0.2);
    border: 1px solid rgba(240,147,251,0.4);
    border-radius: 16px 16px 4px 16px;
    padding: 10px 16px;
    margin: 6px 0 6px 30%;
    color: #fff;
    font-size: 0.9rem;
}
.chat-ai {
    background: rgba(67,233,123,0.12);
    border: 1px solid rgba(67,233,123,0.3);
    border-radius: 16px 16px 16px 4px;
    padding: 10px 16px;
    margin: 6px 30% 6px 0;
    color: #fff;
    font-size: 0.9rem;
}

/* ── Buttons ── */
.stButton > button {
    border-radius: 14px !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    border: none !important;
    transition: all 0.2s !important;
    padding: 0.55rem 1.2rem !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(245,87,108,0.45) !important;
}

/* ── History items ── */
.hist-card {
    background: rgba(255,255,255,0.05);
    border-left: 3px solid #f093fb;
    border-radius: 10px;
    padding: 10px 12px;
    margin-bottom: 8px;
}
.hist-meta { font-size: 0.7rem; color: #888; margin-bottom: 2px; }
.hist-q { font-size: 0.82rem; color: #ccc; }

/* ── Leaderboard ── */
.lb-row {
    display: flex;
    align-items: center;
    background: rgba(255,255,255,0.05);
    border-radius: 12px;
    padding: 8px 14px;
    margin-bottom: 6px;
    gap: 12px;
}
.lb-rank { font-size: 1.2rem; font-weight: 900; width: 28px; }
.lb-name { flex: 1; font-size: 0.88rem; color: #ddd; font-weight: 600; }
.lb-pts { font-size: 0.82rem; color: #ffd200; font-weight: 700; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab"] {
    font-weight: 700 !important;
    font-size: 0.88rem !important;
}

/* ── Upload zone ── */
.stFileUploader {
    background: rgba(255,255,255,0.03) !important;
    border: 2px dashed #444 !important;
    border-radius: 16px !important;
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  SESSION STATE INITIALISATION
# ══════════════════════════════════════════════════════════════
def init_state():
    defaults = {
        "history": [],               # list of doubt records
        "mode": "Bollywood Style",   # selected personality
        "language": "Hinglish",      # output language
        "brain_points": 0,           # gamification points
        "doubts_today": 0,           # daily counter
        "chat_history": [],          # follow-up chat
        "last_answer": "",
        "last_subject": "",
        "last_image_bytes": None,
        "gemini_key": "",
        "leaderboard": [             # mock community leaderboard
            {"name": "Rahul G.", "pts": 420, "badge": "🏆"},
            {"name": "Priya S.", "pts": 380, "badge": "🥈"},
            {"name": "Arjun K.", "pts": 310, "badge": "🥉"},
            {"name": "Meena R.", "pts": 260, "badge": "⭐"},
            {"name": "You",      "pts": 0,   "badge": "🎓"},
        ],
        "subject_counts": {},        # analytics
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# Sync user's points into leaderboard
st.session_state.leaderboard[-1]["pts"] = st.session_state.brain_points

# ══════════════════════════════════════════════════════════════
#  CONSTANTS
# ══════════════════════════════════════════════════════════════
MODES = {
    "Bollywood Style": {
        "icon": "🎬",
        "desc": "Filmy dramatic andaaz!",
        "color": "#f5576c",
        "glow": "rgba(245,87,108,0.4)",
        "prompt": (
            "Answer like a legendary Bollywood hero giving iconic movie dialogue. "
            "Use dramatic Hinglish expressions, reference famous film lines naturally, "
            "add emotional flair. The science/math must be 100% correct. "
            "Wrap key formula/facts in ✨ stars ✨. End with a filmy punchline."
        ),
        "badge_name": "Box Office Scholar 🎬",
        "voice_lang": "hi",
        "sound_emoji": "🎵",
    },
    "Meme Teacher": {
        "icon": "😂",
        "desc": "LOL wala padhai!",
        "color": "#fda085",
        "glow": "rgba(253,160,133,0.4)",
        "prompt": (
            "Answer like a hilarious internet meme teacher. Use Gen-Z Indian slang, "
            "reference popular memes (Thug Life, Distracted Boyfriend, etc.), "
            "include relatable student pain points. Facts must be correct. "
            "Use lots of emojis. Add a meme caption at the end in ALL CAPS."
        ),
        "badge_name": "Meme Lord PhD 😂",
        "voice_lang": "en",
        "sound_emoji": "🔥",
    },
    "Little Kid": {
        "icon": "🍭",
        "desc": "Super simple bhasha!",
        "color": "#43e97b",
        "glow": "rgba(67,233,123,0.4)",
        "prompt": (
            "Explain to a curious 5-year-old child. Use candy, toys, cartoons, "
            "and playground examples. Very short sentences. Super encouraging. "
            "Lots of cute emojis 🌈🦄🍬. End with 'You are SO smart! ⭐'."
        ),
        "badge_name": "Chhota Einstein 🍭",
        "voice_lang": "hi",
        "sound_emoji": "🌈",
    },
}

LANGUAGES = {
    "Hinglish":   "Reply in a natural mix of Hindi and English (Hinglish). Use Devanagari script for Hindi words.",
    "Pure Hindi":  "Reply completely in Hindi using Devanagari script.",
    "English":    "Reply in clear, fluent English.",
}

SUBJECT_COLORS = {
    "Mathematics": "#4ECDC4",
    "Physics":     "#f5576c",
    "Chemistry":   "#fda085",
    "Biology":     "#43e97b",
    "History":     "#FFD93D",
    "Geography":   "#4D96FF",
    "English":     "#C77DFF",
    "Computer Science": "#FF6B9D",
    "Other":       "#888",
}

SUBJECT_BADGES = {
    "Mathematics":     "Aryabhatta's Cool Cousin 🧮",
    "Physics":         "The Newton of Memes ⚡",
    "Chemistry":       "Breaking Bad Scholar ⚗️",
    "Biology":         "Darwin Approved 🧬",
    "History":         "Time Traveller 🕰️",
    "Geography":       "Marco Polo Jr. 🗺️",
    "English":         "Shakespeare Reloaded 📜",
    "Computer Science":"Bug Slayer 💻",
    "Other":           "Universal Genius 🌟",
}

# ══════════════════════════════════════════════════════════════
#  GEMINI HELPER
# ══════════════════════════════════════════════════════════════
def get_gemini_model():
    key = st.session_state.gemini_key.strip()
    if not key:
        return None
    genai.configure(api_key=key)
    return genai.GenerativeModel("gemini-1.5-flash")

def build_prompt(mode_name: str, language: str, extra_q: str, night_mode: bool) -> str:
    mode   = MODES[mode_name]
    lang   = LANGUAGES[language]
    night  = (
        "\n\nNOTE: It is past 11 PM. Add a sleepy/strict note at the end: "
        "'Itni raat ko kya padh rahe ho? 😴 Kal subah fresh mind se padho!'"
        if night_mode else ""
    )
    extra  = f"\n\nStudent's specific question: {extra_q}" if extra_q.strip() else ""
    handwriting = (
        "\n\nIMPORTANT: If the image contains handwritten text, carefully read it "
        "and clarify any ambiguous words before answering."
    )
    return f"""
You are an AI doubt-solving tutor. Analyze the uploaded image carefully.

PERSONALITY MODE: {mode['prompt']}

LANGUAGE RULE: {lang}

TASK:
1. First, identify the SUBJECT (one of: Mathematics, Physics, Chemistry, Biology, 
   History, Geography, English, Computer Science, Other).
2. Briefly identify what the question/problem is (1 sentence).
3. Give the COMPLETE CORRECT ANSWER in the personality style described above.
4. At the very end, on a NEW LINE write exactly:
   SUBJECT: <subject name>

{handwriting}{extra}{night}
"""

def analyze_image(img_bytes: bytes, mode_name: str, language: str,
                  extra_q: str, night_mode: bool) -> tuple[str, str]:
    """Returns (answer_text, subject_name)."""
    model = get_gemini_model()
    if model is None:
        return "⚠️ API key set nahi hui hai. Sidebar mein enter karo.", "Other"

    img  = Image.open(io.BytesIO(img_bytes))
    prompt = build_prompt(mode_name, language, extra_q, night_mode)

    response = model.generate_content([prompt, img])
    text = response.text.strip()

    # Extract subject
    subject = "Other"
    lines = text.splitlines()
    for line in reversed(lines):
        if line.strip().upper().startswith("SUBJECT:"):
            subject = line.split(":", 1)[1].strip().title()
            text = "\n".join(
                l for l in lines if not l.strip().upper().startswith("SUBJECT:")
            ).strip()
            break

    # Normalise subject
    matched = next((s for s in SUBJECT_COLORS if s.lower() in subject.lower()), "Other")
    return text, matched

def followup_chat(question: str, context_answer: str, mode_name: str, language: str) -> str:
    model = get_gemini_model()
    if model is None:
        return "⚠️ API key required."
    mode  = MODES[mode_name]
    lang  = LANGUAGES[language]
    prompt = (
        f"Previous answer context:\n{context_answer}\n\n"
        f"Student asks a follow-up: {question}\n\n"
        f"Reply in the same personality: {mode['prompt']}\n"
        f"Language: {lang}\nKeep it concise (under 120 words)."
    )
    resp = get_gemini_model().generate_content(prompt)
    return resp.text.strip()

# ══════════════════════════════════════════════════════════════
#  IMAGE CARD GENERATOR  (PIL)
# ══════════════════════════════════════════════════════════════
def make_share_card(answer: str, subject: str, mode_name: str,
                    orig_img_bytes: bytes) -> bytes:
    """Creates a 1080×1350 Instagram-ready share card."""
    W, H = 1080, 1350
    mode  = MODES[mode_name]
    color = mode["color"]

    # ── Canvas ──
    card = Image.new("RGB", (W, H), "#0f0c29")
    draw = ImageDraw.Draw(card)

    # ── Gradient overlay ──
    for y in range(H):
        r = int(15  + (30  - 15)  * y / H)
        g = int(12  + (43  - 12)  * y / H)
        b = int(41  + (62  - 41)  * y / H)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    # ── Decorative circles ──
    for cx, cy, cr, alpha in [(900, 150, 280, 40), (100, 1200, 200, 30), (540, 675, 600, 15)]:
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(overlay)
        hex_c = color.lstrip("#")
        r2, g2, b2 = tuple(int(hex_c[i:i+2], 16) for i in (0, 2, 4))
        d2.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(r2, g2, b2, alpha))
        card = Image.alpha_composite(card.convert("RGBA"), overlay).convert("RGB")
        draw = ImageDraw.Draw(card)

    # ── Thumbnail of original image ──
    try:
        thumb = Image.open(io.BytesIO(orig_img_bytes)).convert("RGB")
        thumb.thumbnail((300, 220))
        tw, th = thumb.size
        tx, ty = (W - tw) // 2, 90
        # rounded mask
        mask = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, tw, th], radius=20, fill=255)
        card.paste(thumb, (tx, ty), mask)
        draw = ImageDraw.Draw(card)
        draw.rounded_rectangle([tx - 3, ty - 3, tx + tw + 3, ty + th + 3],
                                radius=22, outline=color, width=3)
    except Exception:
        pass

    # ── Load fonts (fallback to default) ──
    def font(size):
        try:
            return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
        except Exception:
            return ImageFont.load_default()

    # ── Logo / App name ──
    draw.text((W // 2, 50), "🎓 DoubtSolve AI",
              fill=color, font=font(38), anchor="mm")

    # ── Mode badge ──
    badge_text = f"  {mode['icon']}  {mode_name}  "
    bw = 280
    draw.rounded_rectangle([(W - bw) // 2, 340, (W + bw) // 2, 385],
                            radius=22, fill=color)
    draw.text((W // 2, 362), badge_text, fill="white", font=font(22), anchor="mm")

    # ── Subject tag ──
    s_color = SUBJECT_COLORS.get(subject, "#888")
    draw.text((W // 2, 415), f"📚 {subject}",
              fill=s_color, font=font(24), anchor="mm")

    # ── Answer text (wrapped) ──
    clean_answer = re.sub(r'[^\x00-\x7F]+', lambda m: m.group(0), answer)
    lines = []
    for para in clean_answer.split("\n"):
        lines.extend(textwrap.wrap(para, width=45) or [""])

    y_text = 460
    for line in lines[:18]:  # max 18 lines
        draw.text((W // 2, y_text), line,
                  fill="#f0f0f0", font=font(26), anchor="mm")
        y_text += 38
        if y_text > 1210:
            draw.text((W // 2, y_text), "... (see full answer in app)",
                      fill="#888", font=font(20), anchor="mm")
            break

    # ── Footer ──
    draw.line([(60, 1270), (W - 60, 1270)], fill="#333", width=1)
    draw.text((W // 2, 1300),
              "Made with DoubtSolve AI 🎓  |  #DoubtSolveAI",
              fill="#666", font=font(20), anchor="mm")

    buf = io.BytesIO()
    card.save(buf, format="PNG", quality=95)
    return buf.getvalue()

# ══════════════════════════════════════════════════════════════
#  TTS  (gTTS)
# ══════════════════════════════════════════════════════════════
def text_to_audio(text: str, lang: str) -> bytes | None:
    try:
        clean = re.sub(r'[*_~`#]', '', text)[:2000]
        tts = gTTS(text=clean, lang=lang, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        return buf.getvalue()
    except Exception:
        return None

# ══════════════════════════════════════════════════════════════
#  ANALYTICS CHART
# ══════════════════════════════════════════════════════════════
def subject_pie_chart():
    counts = st.session_state.subject_counts
    if not counts:
        return None
    labels = list(counts.keys())
    values = [counts[k] for k in labels]
    colors = [SUBJECT_COLORS.get(l, "#888") for l in labels]
    fig = go.Figure(go.Pie(
        labels=labels, values=values,
        marker=dict(colors=colors),
        hole=0.45,
        textinfo="label+percent",
        textfont_size=13,
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white", family="Nunito"),
        margin=dict(t=10, b=10, l=10, r=10),
        showlegend=False,
        height=300,
    )
    return fig

# ══════════════════════════════════════════════════════════════
#  NIGHT OWL MODE CHECK
# ══════════════════════════════════════════════════════════════
def is_night_owl() -> bool:
    hour = datetime.datetime.now().hour
    return hour >= 23 or hour < 4

# ══════════════════════════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    # API Key
    st.markdown("### 🔑 Gemini API Key")
    key_val = st.text_input(
        "key", type="password",
        value=st.session_state.gemini_key,
        placeholder="AIza...",
        label_visibility="collapsed",
    )
    if key_val:
        st.session_state.gemini_key = key_val
    st.markdown("[🆓 Free key yahan se lo →](https://aistudio.google.com/app/apikey)")
    st.markdown("---")

    # Gamification
    st.markdown("### 🧠 Brain Points")
    bp = st.session_state.brain_points
    st.markdown(f"""
    <div style="text-align:center;padding:12px;background:rgba(255,210,0,0.1);
    border:1px solid #ffd200;border-radius:14px;margin-bottom:8px;">
        <div style="font-size:2rem;font-weight:900;color:#ffd200;">{bp} ⭐</div>
        <div style="font-size:0.78rem;color:#aaa;">Har doubt = +10 points!</div>
    </div>
    """, unsafe_allow_html=True)

    # Leaderboard
    st.markdown("#### 🏆 Leaderboard")
    sorted_lb = sorted(st.session_state.leaderboard, key=lambda x: x["pts"], reverse=True)
    for i, entry in enumerate(sorted_lb[:5], 1):
        medal = ["🥇","🥈","🥉","4️⃣","5️⃣"][i-1]
        is_you = entry["name"] == "You"
        bg = "rgba(255,210,0,0.15)" if is_you else "rgba(255,255,255,0.04)"
        st.markdown(f"""
        <div style="display:flex;align-items:center;gap:10px;background:{bg};
        border-radius:10px;padding:7px 10px;margin-bottom:5px;">
            <span style="font-size:1.1rem;">{medal}</span>
            <span style="flex:1;font-size:0.85rem;color:{'#ffd200' if is_you else '#ddd'};
            font-weight:{'900' if is_you else '600'};">{entry['name']}</span>
            <span style="font-size:0.82rem;color:#ffd200;font-weight:700;">{entry['pts']} ⭐</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Subject Analytics
    st.markdown("#### 📊 Subject Analytics")
    chart = subject_pie_chart()
    if chart:
        st.plotly_chart(chart, use_container_width=True, config={"displayModeBar": False})
    else:
        st.markdown("<p style='color:#666;font-size:0.82rem;'>Solve karoge toh chart aayega! 📈</p>",
                    unsafe_allow_html=True)

    st.markdown("---")

    # History
    st.markdown("#### 📚 Doubt History")
    if not st.session_state.history:
        st.markdown("<p style='color:#666;font-size:0.82rem;'>Abhi tak koi doubt nahi solve hua.</p>",
                    unsafe_allow_html=True)
    else:
        for item in reversed(st.session_state.history[-12:]):
            mode_icon = MODES[item["mode"]]["icon"]
            subj_col  = SUBJECT_COLORS.get(item["subject"], "#888")
            st.markdown(f"""
            <div class="hist-card">
                <div class="hist-meta">{item['time']} &nbsp;|&nbsp;
                    <span style="color:{subj_col};font-weight:700;">{item['subject']}</span>
                    &nbsp;|&nbsp; {mode_icon} {item['mode']}
                </div>
                <div class="hist-q">{item['answer'][:90]}...</div>
            </div>
            """, unsafe_allow_html=True)
        if st.button("🗑️ History Clear", use_container_width=True):
            st.session_state.history = []
            st.rerun()

# ══════════════════════════════════════════════════════════════
#  MAIN CONTENT
# ══════════════════════════════════════════════════════════════

# ── Night Owl Banner ──
if is_night_owl():
    st.markdown("""
    <div style="background:rgba(245,87,108,0.15);border:1px solid #f5576c;border-radius:14px;
    padding:10px 18px;text-align:center;margin-bottom:1rem;">
        🌙 <b style="color:#f5576c;">Night Owl Mode Active!</b>
        Itni raat ko padh rahe ho? Wah, dedication toh dekho! 😴
    </div>
    """, unsafe_allow_html=True)

# ── Header ──
today_count = st.session_state.doubts_today
st.markdown(f"""
<div class="app-header">
    <div class="app-title">🎓 DoubtSolve AI <span class="live-badge">LIVE</span></div>
    <div class="app-subtitle">
        Photo upload karo — AI solve karega apne style mein! &nbsp;|&nbsp;
        <b style="color:#ffd200;">Today: {today_count} doubts solved 🔥</b>
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
#  TABS
# ══════════════════════════════════════════════════════════════
tab1, tab2, tab3 = st.tabs(["🔍 Solve Doubt", "💬 Follow-up Chat", "🎴 Share Card"])

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 1: SOLVE DOUBT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab1:

    # ── Mode Selection ──
    st.markdown("### 🎭 Teacher Style Chuno")
    col1, col2, col3 = st.columns(3)
    mode_cols = [col1, col2, col3]
    mode_names = list(MODES.keys())

    for i, (mname, mdata) in enumerate(MODES.items()):
        with mode_cols[i]:
            selected = st.session_state.mode == mname
            btn_label = f"{mdata['icon']}\n\n**{mname}**\n\n*{mdata['desc']}*"
            if st.button(btn_label, key=f"mode_{i}",
                          use_container_width=True,
                          type="primary" if selected else "secondary"):
                st.session_state.mode = mname
                st.session_state.chat_history = []
                st.rerun()

    current_mode = MODES[st.session_state.mode]
    st.markdown(
        f"<div style='text-align:center;margin:0.5rem 0;'>"
        f"<span style='background:{current_mode['color']}33;color:{current_mode['color']};"
        f"border:1px solid {current_mode['color']};border-radius:20px;padding:4px 18px;"
        f"font-weight:700;font-size:0.82rem;'>"
        f"{current_mode['icon']} {st.session_state.mode} selected ✓</span></div>",
        unsafe_allow_html=True,
    )

    st.markdown("---")

    # ── Options row ──
    opt1, opt2 = st.columns([2, 1])
    with opt1:
        language = st.selectbox(
            "🌐 Bhasha / Language",
            options=list(LANGUAGES.keys()),
            index=list(LANGUAGES.keys()).index(st.session_state.language),
            key="lang_select",
        )
        st.session_state.language = language
    with opt2:
        voice_on = st.toggle("🔊 Voice Answer", value=True)

    extra_q = st.text_input(
        "📝 Specific sawaal? (optional)",
        placeholder="e.g. 'Step-by-step solve karo' ya 'Q3 explain karo'",
    )

    # ── Upload ──
    st.markdown("### 📸 Photo Upload Karo")
    uploaded = st.file_uploader(
        "Textbook, worksheet, ya question ki photo",
        type=["jpg", "jpeg", "png", "webp", "heic"],
        label_visibility="collapsed",
    )

    if uploaded:
        img_bytes = uploaded.read()
        st.session_state.last_image_bytes = img_bytes

        # Side by side preview
        prev_col, ans_col = st.columns([1, 1])
        with prev_col:
            st.markdown("**📷 Your Photo**")
            st.image(img_bytes, use_container_width=True)

        with ans_col:
            st.markdown("**🤖 AI Answer**")
            if st.button("🚀 Solve Karo!", use_container_width=True, type="primary"):
                with st.spinner(f"{current_mode['icon']} Gemini padh raha hai..."):
                    try:
                        answer, subject = analyze_image(
                            img_bytes,
                            st.session_state.mode,
                            st.session_state.language,
                            extra_q,
                            is_night_owl(),
                        )
                        st.session_state.last_answer  = answer
                        st.session_state.last_subject = subject

                        # Update stats
                        st.session_state.brain_points += 10
                        st.session_state.doubts_today += 1
                        st.session_state.subject_counts[subject] = (
                            st.session_state.subject_counts.get(subject, 0) + 1
                        )

                        # Save history
                        st.session_state.history.append({
                            "time":    datetime.datetime.now().strftime("%d %b %H:%M"),
                            "mode":    st.session_state.mode,
                            "subject": subject,
                            "answer":  answer,
                        })
                        st.session_state.chat_history = []
                        st.rerun()

                    except Exception as e:
                        st.error(f"❌ Error: {e}")

        # ── Display Answer ──
        if st.session_state.last_answer:
            answer  = st.session_state.last_answer
            subject = st.session_state.last_subject
            s_color = SUBJECT_COLORS.get(subject, "#888")
            badge   = SUBJECT_BADGES.get(subject, "Universal Genius 🌟")

            st.markdown(f"""
            <div style="background:rgba(255,255,255,0.06);border:1px solid #333;
            border-radius:20px;padding:1.5rem;margin-top:1rem;">
                <span style="background:{s_color}22;color:{s_color};border:1px solid {s_color};
                border-radius:20px;padding:3px 14px;font-size:0.75rem;font-weight:700;">
                📚 {subject}</span>
                <span style="background:rgba(255,210,0,0.15);color:#ffd200;border:1px solid #ffd200;
                border-radius:20px;padding:3px 14px;font-size:0.75rem;font-weight:700;margin-left:8px;">
                {badge}</span>
                <div style="margin-top:1rem;font-size:1rem;line-height:1.8;color:#f0f0f0;
                white-space:pre-wrap;">{answer}</div>
            </div>
            """, unsafe_allow_html=True)

            # Points flash
            st.markdown(
                '<span class="points-flash">+10 Brain Points earned! ⭐</span>',
                unsafe_allow_html=True,
            )

            # ── Voice ──
            if voice_on:
                with st.spinner("🔊 Audio generate ho raha hai..."):
                    audio = text_to_audio(answer, current_mode["voice_lang"])
                if audio:
                    st.audio(audio, format="audio/mp3")
                else:
                    st.info("🔊 Voice ke liye internet chahiye.")

    elif st.session_state.last_answer:
        # show previous answer if no new upload
        answer  = st.session_state.last_answer
        subject = st.session_state.last_subject
        s_color = SUBJECT_COLORS.get(subject, "#888")
        st.markdown(f"""
        <div style="background:rgba(255,255,255,0.05);border:1px solid #333;
        border-radius:16px;padding:1.2rem;margin-top:0.5rem;color:#ccc;font-size:0.9rem;">
        📌 <b>Pichla answer</b> — <span style="color:{s_color};">{subject}</span><br><br>
        {answer[:300]}...
        </div>
        """, unsafe_allow_html=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 2: FOLLOW-UP CHAT
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab2:
    st.markdown("### 💬 Padhai Buddy — Follow-up Pucho")

    if not st.session_state.last_answer:
        st.info("Pehle Tab 1 mein ek doubt solve karo, phir yahan aur sawaal pucho! 👆")
    else:
        # Show context
        st.markdown(
            f"<div style='background:rgba(255,255,255,0.04);border-radius:12px;padding:10px 14px;"
            f"margin-bottom:1rem;font-size:0.82rem;color:#aaa;'>"
            f"📌 Context: <b style='color:#fff;'>{st.session_state.last_subject}</b> — "
            f"{st.session_state.last_answer[:120]}...</div>",
            unsafe_allow_html=True,
        )

        # Chat history display
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.markdown(f'<div class="chat-user">🧑‍🎓 {msg["text"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-ai">{current_mode["icon"]} {msg["text"]}</div>', unsafe_allow_html=True)

        # Input
        follow_q = st.text_input(
            "Kuch aur puchna hai?",
            placeholder="e.g. 'Yaar ye step samajh nahi aaya...'",
            key="follow_input",
        )
        if st.button("📨 Bhejo", type="primary"):
            if follow_q.strip():
                st.session_state.chat_history.append({"role": "user", "text": follow_q})
                with st.spinner("Soch raha hoon... 🤔"):
                    reply = followup_chat(
                        follow_q,
                        st.session_state.last_answer,
                        st.session_state.mode,
                        st.session_state.language,
                    )
                st.session_state.chat_history.append({"role": "assistant", "text": reply})
                st.rerun()

        if st.session_state.chat_history:
            if st.button("🗑️ Chat Reset Karo"):
                st.session_state.chat_history = []
                st.rerun()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TAB 3: SHARE CARD
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with tab3:
    st.markdown("### 🎴 Instagram Share Card Banao")

    if not st.session_state.last_answer:
        st.info("Pehle Tab 1 mein ek doubt solve karo! 👆")
    else:
        st.markdown(
            "<p style='color:#aaa;font-size:0.9rem;'>"
            "Niche button dabao — ek beautiful 1080×1350 card banega "
            "jo seedha Instagram par share kar sako! 📲</p>",
            unsafe_allow_html=True,
        )

        col_prev, col_dl = st.columns([1, 1])
        with col_prev:
            if st.button("🖼️ Card Generate Karo", type="primary", use_container_width=True):
                with st.spinner("Shaandaar card ban raha hai... 🎨"):
                    card_bytes = make_share_card(
                        st.session_state.last_answer,
                        st.session_state.last_subject,
                        st.session_state.mode,
                        st.session_state.last_image_bytes or b"",
                    )
                st.session_state["share_card"] = card_bytes
                st.success("Card ready hai! ✅")

        if "share_card" in st.session_state and st.session_state.share_card:
            st.image(st.session_state.share_card, caption="Preview", use_container_width=True)
            with col_dl:
                st.download_button(
                    label="📥 Download as Image",
                    data=st.session_state.share_card,
                    file_name=f"doubtsolve_{st.session_state.last_subject.lower()}_{datetime.datetime.now().strftime('%H%M%S')}.png",
                    mime="image/png",
                    use_container_width=True,
                    type="primary",
                )

        st.markdown("---")
        st.markdown("""
        <div style="text-align:center;padding:1rem;background:rgba(255,255,255,0.04);
        border-radius:14px;">
            <b>📲 Kaise share karein?</b><br>
            <span style="color:#aaa;font-size:0.88rem;">
            1. Card download karo &nbsp;→&nbsp;
            2. Instagram open karo &nbsp;→&nbsp;
            3. Story ya Post mein lagao &nbsp;→&nbsp;
            4. <b>#DoubtSolveAI</b> tag karo! 🔥
            </span>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ──
st.markdown("""
<div style="text-align:center;padding:2rem 0 1rem;color:#555;font-size:0.8rem;">
    Made with ❤️ using Streamlit + Google Gemini 1.5 Flash<br>
    🎓 DoubtSolve AI — Har Doubt Ka Jawaab!
</div>
""", unsafe_allow_html=True)
