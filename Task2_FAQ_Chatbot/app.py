import json
import streamlit as st

from pathlib import Path
from nltk.tokenize import RegexpTokenizer
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Nexora AI",
    page_icon="💡",
    layout="centered"
)


# =====================================================
# 2. CUSTOM DESIGN
# =====================================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background:
        radial-gradient(circle at 15% 10%, #19344A 0%, transparent 35%),
        linear-gradient(135deg, #0B1422, #101D30 55%, #102B35);
    color: #F1F5F9;
}

/* Main content width and spacing */
.block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 2rem;
}

/* Main branding */
.main-title {
    text-align: center;
    font-size: 46px;
    font-weight: 800;
    letter-spacing: 4px;
    color: #64D8CB;
    margin-bottom: 5px;
}

/* Tagline */
.subtitle {
    text-align: center;
    font-size: 15px;
    letter-spacing: 2px;
    color: #A9C5D1;
    margin-bottom: 30px;
}

/* Section headings */
h3 {
    color: #E2F5F3 !important;
    font-weight: 650 !important;
}

/* Chat message cards */
[data-testid="stChatMessage"] {
    background-color: rgba(29, 43, 64, 0.85);
    border: 1px solid rgba(100, 216, 203, 0.13);
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Chat input area */
[data-testid="stChatInput"] {
    border: 1px solid #376B70;
    border-radius: 14px;
    background-color: #17283B;
}

/* Input focus */
[data-testid="stChatInput"]:focus-within {
    border-color: #64D8CB;
    box-shadow: 0 0 0 2px rgba(100, 216, 203, 0.12);
}

/* General text */
p {
    color: #D5DFEA;
    line-height: 1.7;
}

/* Divider */
hr {
    border-color: rgba(100, 216, 203, 0.2);
}

/* Footer */
.footer-text {
    text-align: center;
    color: #91A7B8;
    font-size: 12px;
    line-height: 1.8;
    letter-spacing: 0.4px;
}

</style>
""", unsafe_allow_html=True)
# =====================================================
# 3. LOAD KNOWLEDGE BASE
# =====================================================

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "knowledge_base.json"

try:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        knowledge_base = json.load(file)

except FileNotFoundError:
    st.error("Knowledge base file not found. Please check the project files.")
    st.stop()

except json.JSONDecodeError:
    st.error("Knowledge base contains invalid JSON. Please check the file.")
    st.stop()


# =====================================================
# 4. NLP PREPROCESSING
# =====================================================

tokenizer = RegexpTokenizer(r'\w+')
stemmer = PorterStemmer()

stop_words = {
    "a", "an", "the", "is", "are", "was", "were",
    "what", "how", "do", "does", "can", "could",
    "should", "i", "we", "you", "my", "your",
    "to", "of", "in", "for", "and", "or", "it"
}


def preprocess_text(text):

    tokens = tokenizer.tokenize(text.lower())

    processed_words = []

    for word in tokens:

        if word not in stop_words:
            processed_words.append(stemmer.stem(word))

    return processed_words


# =====================================================
# 5. PREPARE FAQ QUESTIONS
# =====================================================

faq_questions = []
faq_answers = []

for item in knowledge_base:

    questions = [item["question"]] + item.get("variations", [])

    for question in questions:

        faq_questions.append(question)
        faq_answers.append(item["answer"])

# =====================================================
# 6. TF-IDF AND COSINE SIMILARITY
# =====================================================

vectorizer = TfidfVectorizer(
    tokenizer=preprocess_text,
    token_pattern=None,
    ngram_range=(1, 2)
)
if not faq_questions:
    st.error("The knowledge base is empty. Please add some FAQs.")
    st.stop()
faq_vectors = vectorizer.fit_transform(faq_questions)


# =====================================================
# 7. FIND THE BEST ANSWER
# =====================================================

def get_response(user_question):

    # Reject empty questions
    if not user_question.strip():
        return "Please enter a question."

    # Convert the question into a TF-IDF vector
    user_vector = vectorizer.transform([user_question])

    # Check whether the question contains known vocabulary
    if user_vector.nnz == 0:
        return (
            "I couldn't find a relevant answer in my knowledge base. "
            "Please ask about student project development."
        )

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )

    # Find the best matching FAQ
    best_match_index = similarity_scores.argmax()

    best_score = similarity_scores[0][best_match_index]

    # Minimum similarity required
    SIMILARITY_THRESHOLD = 0.30

    if best_score < SIMILARITY_THRESHOLD:

        return (
            "I couldn't find a sufficiently relevant answer "
            "in my knowledge base. Try asking about project "
            "ideas, development, programming, testing, or documentation."
        )

    return faq_answers[best_match_index]

# =====================================================
# 8. APPLICATION INTERFACE
# =====================================================

st.markdown(
    '<div class="main-title">NEXORA AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Think. Innovate. Build.</div>',
    unsafe_allow_html=True
)

st.write("")

st.markdown(
    "### 💡 Your Student Project Development Assistant"
)

st.write(
    "Ask questions about project ideas, technology selection, "
    "development, debugging, documentation, and more."
)


# =====================================================
# 9. CHAT HISTORY AND CONVERSATION DISPLAY
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! Welcome to Nexora AI. "
                "How can I help you with your project development journey?"
            )
        }
    ]

# Display the complete conversation in chronological order
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# =====================================================
# 10. USER INPUT AND AI RESPONSE
# =====================================================

user_question = st.chat_input(
    "Message Nexora AI..."
)

if user_question:

    # Save user question
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    # Generate chatbot response
    response = get_response(user_question)

    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Refresh the interface to display both messages
    st.rerun()


# =====================================================
# 11. FOOTER
# =====================================================

st.write("")

st.markdown("---")

st.markdown(
    "<center>Powered by NLP, TF-IDF and Cosine Similarity"
    "<br>Developed by Priyadarshani Devsani</center>",
    unsafe_allow_html=True
)