import streamlit as st
from app.main import MusicLLM
from app.utils import *
from io import BytesIO
from dotenv import load_dotenv

load_dotenv()

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Music Composer",
    page_icon="🎵",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

/* MAIN BACKGROUND IMAGE */

.stApp {
    background:
        linear-gradient(
            rgba(0,0,0,0.75),
            rgba(15,23,42,0.85)
        ),
        url("https://images.unsplash.com/photo-1516280440614-37939bbacd81?q=80&w=1920&auto=format&fit=crop");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;

    color: white;
}

/* REMOVE HEADER */

header {
    visibility: hidden;
}

/* TITLE */

.title {
    font-size: 70px;
    font-weight: 700;
    text-align: center;
    margin-top: 10px;

    background: linear-gradient(
        to right,
        #ff4ecd,
        #7c3aed,
        #38bdf8
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from {
        text-shadow: 0 0 10px #ff4ecd;
    }

    to {
        text-shadow: 0 0 35px #38bdf8;
    }
}

/* FLOATING ANIMATION */

.float {
    animation: floating 4s ease-in-out infinite;
}

@keyframes floating {
    0% {
        transform: translateY(0px);
    }

    50% {
        transform: translateY(-10px);
    }

    100% {
        transform: translateY(0px);
    }
}

/* SUBTITLE */

.subtitle {
    text-align: center;
    font-size: 22px;
    color: #e2e8f0;
    margin-bottom: 30px;
}

/* GLASS CARD */

.glass {
    background: rgba(255,255,255,0.08);

    padding: 35px;

    border-radius: 25px;

    backdrop-filter: blur(12px);

    border: 1px solid rgba(255,255,255,0.15);

    box-shadow: 0 8px 32px rgba(0,0,0,0.4);

    margin-top: 20px;
}

/* TEXT INPUT */

.stTextInput input {
    border-radius: 15px !important;

    padding: 15px !important;

    border: 2px solid #7c3aed !important;

    background-color: rgba(255,255,255,0.08) !important;

    color: white !important;

    font-size: 16px !important;
}

/* SELECT BOX */

.stSelectbox div[data-baseweb="select"] {
    border-radius: 15px !important;

    background-color: rgba(255,255,255,0.08) !important;
}

/* BUTTON */

.stButton>button {

    width: 100%;

    background: linear-gradient(
        90deg,
        #ec4899,
        #8b5cf6
    );

    color: white;

    border: none;

    padding: 16px;

    border-radius: 15px;

    font-size: 20px;

    font-weight: bold;

    transition: 0.3s ease;

    margin-top: 10px;
}

.stButton>button:hover {

    transform: scale(1.05);

    background: linear-gradient(
        90deg,
        #8b5cf6,
        #06b6d4
    );

    box-shadow: 0 0 25px rgba(139,92,246,0.7);
}

/* AUDIO PLAYER */

audio {
    width: 100%;
    margin-top: 20px;
    border-radius: 12px;
}

/* EXPANDER */

.streamlit-expanderHeader {
    font-size: 18px;
    color: white;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #cbd5e1;
    margin-top: 40px;
}

/* ANIMATED ICONS */

.music-note {
    font-size: 40px;
    animation: pulse 1.5s infinite;
}

@keyframes pulse {

    0% {
        transform: scale(1);
    }

    50% {
        transform: scale(1.2);
    }

    100% {
        transform: scale(1);
    }
}

</style>
""", unsafe_allow_html=True)

# ---------------- HERO SECTION ---------------- #

st.markdown("""
<div class='float'>
    <h1 class='title'>🎵 AI MUSIC COMPOSER</h1>
</div>

<p class='subtitle'>
Generate cinematic AI-powered music compositions with melody, harmony & rhythm
</p>
""", unsafe_allow_html=True)

# ---------------- MAIN CONTAINER ---------------- #

st.markdown("<div class='glass'>", unsafe_allow_html=True)

col1, col2 = st.columns([2,1])

with col1:

    music_input = st.text_input(
        "🎼 Describe your music",
        placeholder="Example: Emotional piano with cinematic orchestra and soft violin..."
    )

with col2:

    style = st.selectbox(
        "🎧 Music Style",
        ["Sad", "Happy", "Jazz", "Romantic", "Extreme"]
    )

# ---------------- GENERATE BUTTON ---------------- #

if st.button("✨ Generate AI Music") and music_input:

    generator = MusicLLM()

    progress = st.progress(0)

    with st.spinner("🎶 AI is composing your masterpiece..."):

        progress.progress(15)

        melody = generator.generate_melody(music_input)

        progress.progress(35)

        harmony = generator.generate_harmony(melody)

        progress.progress(55)

        rhythm = generator.generate_rythm(melody)

        progress.progress(75)

        composition = generator.adapt_style(
            style,
            melody,
            harmony,
            rhythm
        )

        melody_notes = melody.split()

        melody_freqs = note_to_frequencies(melody_notes)

        harmony_chords = harmony.split()

        harmony_notes = []

        for chord in harmony_chords:
            harmony_notes.extend(chord.split('-'))

        harmony_freqs = note_to_frequencies(harmony_notes)

        all_freqs = melody_freqs + harmony_freqs

        wav_bytes = generate_wav_bytes_from_notes_freq(all_freqs)

        progress.progress(100)

    st.balloons()

    st.success("🎉 Music Generated Successfully!")

    # AUDIO PLAYER

    st.audio(
        BytesIO(wav_bytes),
        format='audio/wav'
    )

    # COMPOSITION DETAILS

    with st.expander("📜 Composition Summary"):

        st.markdown(f"""

### 🎹 Generated Composition

---

### 🎼 Melody

`{melody}`

---

### 🎵 Harmony

`{harmony}`

---

### 🥁 Rhythm

`{rhythm}`

---

### 🎧 Style

**{style}**

---

### ✨ Final Composition

{composition}

""")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FOOTER ---------------- #

st.markdown("""

<div class='footer'>

<hr>

<h3>🎵 Built with ❤️ by Deepak Yadav</h3>

<p>AI-Powered Music Generation Platform</p>

</div>

""", unsafe_allow_html=True)