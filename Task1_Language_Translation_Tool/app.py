
import streamlit as st
import requests
import html
import streamlit.components.v1 as components

# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)


# ==========================================================
# 2. CUSTOM CSS DESIGN
# ==========================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #edf4ff 0%,
        #f8faff 50%,
        #eaf2ff 100%
    );
}

.block-container {
    max-width: 900px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}

h1 {
    color: #15365b !important;
    text-align: center;
    font-size: 2.6rem !important;
    font-weight: 800 !important;
}

.header-description {
    text-align: center;
    color: #526780 !important;
    font-size: 1.05rem;
    margin-bottom: 25px;
}

h2, h3 {
    color: #193d65 !important;
    font-weight: 700 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff !important;
    border: 1px solid #dce7f5 !important;
    border-radius: 18px !important;
    padding: 12px;
    box-shadow: 0 5px 20px rgba(30, 64, 110, 0.06);
}

.stSelectbox label,
.stTextArea label {
    color: #193d65 !important;
    font-weight: 700 !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    border: 1.5px solid #b9cce5 !important;
    border-radius: 11px !important;
    min-height: 48px;
}

.stSelectbox div[data-baseweb="select"] span {
    color: #193d65 !important;
}

.stSelectbox div[data-baseweb="select"] svg {
    fill: #2563eb !important;
}

div[data-baseweb="popover"] {
    background-color: #ffffff !important;
}

div[data-baseweb="popover"] li {
    background-color: #ffffff !important;
    color: #193d65 !important;
}

div[data-baseweb="popover"] li:hover {
    background-color: #eaf2ff !important;
}

.stTextArea textarea {
    background-color: #ffffff !important;
    color: #193d65 !important;
    -webkit-text-fill-color: #193d65 !important;
    border: 1.5px solid #b9cce5 !important;
    border-radius: 12px !important;
    font-size: 1rem !important;
    line-height: 1.6;
}

.stTextArea textarea::placeholder {
    color: #8495aa !important;
    opacity: 1 !important;
}

.stButton > button {
    background: linear-gradient(
        90deg,
        #1e40af,
        #2563eb
    ) !important;

    color: #ffffff !important;
    border: none !important;
    border-radius: 12px !important;
    min-height: 52px;
    font-size: 1.05rem !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.20);
}

.stButton > button p,
.stButton > button span {
    color: #ffffff !important;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #17368f,
        #1d4ed8
    ) !important;
}

.translation-result {
    background-color: #f0f6ff;
    color: #193d65;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #c5d8f0;
    font-size: 18px;
    line-height: 1.7;
    overflow-wrap: anywhere;
    white-space: pre-wrap;
}

.footer {
    text-align: center;
    color: #71839a !important;
    font-size: 0.85rem;
    line-height: 1.8;
    margin-top: 15px;
}

@media screen and (max-width: 600px) {
    h1 {
        font-size: 1.9rem !important;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. APPLICATION HEADER
# ==========================================================

st.title("🌍 Language Translator")

st.markdown(
    """
    <p class="header-description">
        Break language barriers with simple and quick translation.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# ==========================================================
# 4. SUPPORTED LANGUAGES
# ==========================================================

languages = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Marathi": "mr",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Italian": "it"
}


# ==========================================================
# 5. SESSION STATE
# ==========================================================

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "translation_error" not in st.session_state:
    st.session_state.translation_error = ""


def clear_inputs():
    st.session_state.input_text = ""
    st.session_state.translated_text = ""
    st.session_state.translation_error = ""


# ==========================================================
# 6. TRANSLATION FUNCTION
# ==========================================================

def translate_text(text, source_language, target_language):

    try:

        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={
                "q": text,
                "langpair": f"{source_language}|{target_language}"
            },
            timeout=15
        )

        response.raise_for_status()

        result = response.json()

        if result.get("responseStatus") != 200:
            return None, result.get(
                "responseDetails",
                "The translation service could not process your request."
            )

        translated_text = result.get(
            "responseData", {}
        ).get("translatedText")

        if not translated_text:
            return None, "No translated text was returned."

        return translated_text, None

    except requests.exceptions.Timeout:
        return None, "The translation service took too long to respond."

    except requests.exceptions.ConnectionError:
        return None, "Unable to connect. Please check your internet connection."

    except requests.exceptions.RequestException:
        return None, "A network error occurred. Please try again."

    except (KeyError, TypeError, ValueError):
        return None, "The translation service returned an invalid response."


# ==========================================================
# 7. TRANSLATION INTERFACE
# ==========================================================

with st.container(border=True):

    st.subheader("🌐 Select Languages")

    col1, col2 = st.columns(2)

    with col1:
        source_language = st.selectbox(
            "Translate from",
            list(languages.keys()),
            key="source_language"
        )

    with col2:
        target_language = st.selectbox(
            "Translate to",
            list(languages.keys()),
            index=1,
            key="target_language"
        )

    st.write("")

    st.subheader("✍️ Enter Your Text")

    input_text = st.text_area(
        "Text to translate",
        height=160,
        placeholder="Type or paste your text here...",
        key="input_text"
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        translate_button = st.button(
            "🌍 Translate Text",
            type="primary",
            use_container_width=True
        )

    with col2:
        st.button(
            "🗑️ Clear",
            use_container_width=True,
            on_click=clear_inputs
        )


# ==========================================================
# 8. TRANSLATION PROCESS
# ==========================================================

if translate_button:

    st.session_state.translated_text = ""
    st.session_state.translation_error = ""

    if not input_text.strip():

        st.session_state.translation_error = (
            "Please enter some text before translating."
        )

    elif source_language == target_language:

        st.session_state.translation_error = (
            "Please select two different languages."
        )

    else:

        with st.spinner("Translating your text..."):

            translated_text, error_message = translate_text(
                input_text,
                languages[source_language],
                languages[target_language]
            )

        if error_message:
            st.session_state.translation_error = error_message

        else:
            st.session_state.translated_text = translated_text


# ==========================================================
# 9. DISPLAY TRANSLATION RESULT
# ==========================================================

if st.session_state.translation_error:
    st.error(st.session_state.translation_error)


if st.session_state.translated_text:

    st.write("")

    with st.container(border=True):

        st.subheader("✅ Translated Result")

        safe_text = html.escape(
            st.session_state.translated_text
        )

        st.markdown(
            f'<div class="translation-result">{safe_text}</div>',
            unsafe_allow_html=True
        )

        st.write("")

        if st.button(
            "📋 Copy Translation",
            use_container_width=True
        ):

            components.html(
                f"""
                <script>
                    const text = {__import__('json').dumps(st.session_state.translated_text)};
                    navigator.clipboard.writeText(text);
                </script>
                """,
                height=0
            )

            st.success("Copy request sent. Check your clipboard permission.")


# ==========================================================
# 10. FOOTER
# ==========================================================

st.divider()

st.markdown(
    """
    <p class="footer">
        Language Translator
        <br>
        Developed using Python | Streamlit | MyMemory Translation API
        <br>
        Built as part of the CodeAlpha AI Internship
    </p>
    """,
    unsafe_allow_html=True
)
