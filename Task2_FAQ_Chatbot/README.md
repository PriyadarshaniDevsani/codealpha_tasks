# 💡 Nexora AI – Student Project Development Chatbot

**Think. Innovate. Build.**

Nexora AI is an intelligent FAQ-based chatbot designed to assist students throughout their project development journey. It provides relevant answers to common questions related to project planning, technology selection, programming, debugging, testing, and documentation.

## 🚀 Features

- Interactive chat interface built with Streamlit.
- NLP-based question preprocessing using NLTK.
- FAQ matching using TF-IDF vectorization.
- Cosine similarity to identify the most relevant question.
- Support for multiple question variations.
- Instant responses from a structured JSON knowledge base.
- Fallback responses for unrelated or unmatched questions.
- Conversation history during the active session.

## 🛠️ Technologies Used

- Python
- Streamlit
- NLTK
- Scikit-learn
- TF-IDF
- Cosine Similarity
- JSON

## 📂 Project Structure

```text
Task2_FAQ_Chatbot/
│
├── app.py
├── knowledge_base.json
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/PriyadarshaniDevsani/CodeAlpha_NexoraAI.git
```

### 2. Navigate to the project folder

```bash
cd CodeAlpha_NexoraAI
```

### 3. Install the required libraries

```bash
py -m pip install -r requirements.txt
```

### 4. Run the application

```bash
py -m streamlit run app.py
```

The application will open in your browser.

## 🧠 How It Works

1. The chatbot loads FAQs and their answers from a JSON knowledge base.
2. NLTK tokenizes and stems the questions during preprocessing.
3. TF-IDF converts FAQ questions into numerical vectors.
4. When a student submits a question, the same preprocessing is applied.
5. Cosine similarity compares the submitted question with stored FAQs.
6. The chatbot returns the answer associated with the closest matching FAQ when the similarity score meets the required threshold.

## 🎯 Project Objective

The main objective of Nexora AI is to make student project development guidance more accessible through an interactive chatbot that uses Natural Language Processing techniques to retrieve relevant information.

## 👩‍💻 Developed By

**Priyadarshani Devsani**

AI Internship Project – CodeAlpha  
Task 2: FAQ Chatbot