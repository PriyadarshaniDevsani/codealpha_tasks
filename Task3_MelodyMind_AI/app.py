import streamlit as st
import subprocess
import sys
from pathlib import Path

st.set_page_config(
    page_title="MelodyMind AI",
    page_icon="🎼",
    layout="centered"
)

BASE_DIR = Path(__file__).resolve().parent

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #D8C08A, #E8D5A8, #D8C08A);
    color: #302313;
}

.block-container {
    max-width: 900px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* HEADER */
.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 800;
    color: #302313;
    letter-spacing: 1px;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #49351E;
    margin-top: 10px;
}

/* INTRODUCTION BOX */
.hero-box {
    background: linear-gradient(135deg, #C9A24D, #D8B46A);
    border: 1px solid #A17A32;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    margin: 30px 0;
    color: #302313;
    font-size: 16px;
}

/* HEADINGS */
h1, h2, h3 {
    color: #302313 !important;
}

/* NORMAL TEXT */
.stMarkdown p {
    color: #49351E;
}

/* GENERATE MUSIC BUTTON */
.stButton > button {
    background: linear-gradient(135deg, #C9A24D, #E5C77E) !important;
    color: #302313 !important;
    border: 1px solid #A17A32 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px !important;
}

.stButton > button:hover {
    background: #B58A36 !important;
    color: white !important;
    border: 1px solid #8D6729 !important;
}

/* CUSTOM SUCCESS MESSAGE */
.success-card {
    background: linear-gradient(135deg, #C9A24D, #D8B46A);
    border: 1px solid #A17A32;
    border-radius: 12px;
    padding: 18px 22px;
    margin: 16px 0;
    color: #302313;
    font-size: 16px;
    font-weight: 600;
}

/* CUSTOM READY MESSAGE */
.ready-card {
    background: linear-gradient(135deg, #C9A24D, #D8B46A);
    border: 1px solid #A17A32;
    border-radius: 12px;
    padding: 18px 22px;
    margin: 16px 0;
    color: #302313;
    font-size: 16px;
    font-weight: 600;
}

/* DOWNLOAD BUTTON */
.stDownloadButton > button {
    background: linear-gradient(135deg, #49351E, #302313) !important;
    color: #F0D58E !important;
    border: 1px solid #A17A32 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 12px 22px !important;
    transition: 0.3s ease;
}

.stDownloadButton > button p,
.stDownloadButton > button span,
.stDownloadButton > button div {
    color: #F0D58E !important;
}

.stDownloadButton > button svg {
    fill: #F0D58E !important;
    color: #F0D58E !important;
}

.stDownloadButton > button:hover {
    background: linear-gradient(135deg, #745329, #49351E) !important;
    border: 1px solid #E5C77E !important;
}

/* DIVIDER */
hr {
    border-color: #A17A32;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #49351E;
    font-size: 13px;
    margin-top: 35px;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">🎼 MelodyMind AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Where Artificial Intelligence Meets Music</div>',
    unsafe_allow_html=True
)


# INTRODUCTION
st.markdown("""
<div class="hero-box">
    Discover the art of AI-powered music creation.
    <br><br>
    MelodyMind AI uses deep learning to understand
    musical patterns and compose new sequences.
</div>
""", unsafe_allow_html=True)


# MUSIC GENERATION
st.subheader("🎹 Create Your Music")

st.write(
    "Let artificial intelligence turn learned musical patterns "
    "into a new composition."
)


if st.button("✦ Generate Music", use_container_width=True):

    with st.spinner("Composing your music... Please wait."):

        result = subprocess.run(
            [sys.executable, "generate_music.py"],
            capture_output=True,
            text=True,
            cwd=BASE_DIR
        )

    if result.returncode == 0:

        st.markdown("""
        <div class="success-card">
            ✓ Your music has been generated successfully!
        </div>
        """, unsafe_allow_html=True)

        midi_file = BASE_DIR / "melodymind_generated.mid"

        if midi_file.exists():

            st.markdown("""
            <div class="ready-card">
                ♫ Your new musical composition is ready.
            </div>
            """, unsafe_allow_html=True)

            st.download_button(
                label="⬇ Download Your Composition",
                data=midi_file.read_bytes(),
                file_name="MelodyMind_Generated.mid",
                mime="audio/midi",
                use_container_width=False
            )

        else:
            st.warning("Generated MIDI file was not found.")

    else:
        st.error("Music generation failed.")
        st.code(result.stderr or result.stdout)


# ABOUT SECTION
st.divider()

st.subheader("✨ About MelodyMind AI")

st.write("""
MelodyMind AI is an AI-powered music generation project
built using a Long Short-Term Memory (LSTM) neural network.

The model is trained on classical piano MIDI compositions
to learn musical patterns and generate new sequences.
""")


# TECHNOLOGIES
st.divider()

st.subheader("⚙️ Technologies Behind the Music")

st.write(
    "Python  •  TensorFlow  •  Keras  •  Music21  •  Streamlit"
)


# FOOTER
st.markdown("""
<div class="footer">
    MelodyMind AI | Transforming Patterns into Music
    <br><br>
    Think. Create. Compose.
</div>
""", unsafe_allow_html=True)