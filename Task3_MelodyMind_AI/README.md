# 🎼 MelodyMind AI
### Where Artificial Intelligence Meets Music

MelodyMind AI is an AI-powered music generation application that uses a Long Short-Term Memory (LSTM) neural network to learn musical patterns from classical piano MIDI compositions and generate new musical sequences.

## ✨ Features

- AI-powered music generation using an LSTM model.
- Trained on classical piano MIDI compositions.
- Generates new musical sequences automatically.
- Converts generated sequences into MIDI files.
- Simple and interactive Streamlit interface.
- Download generated compositions.

## 🛠️ Technologies Used

- Python
- TensorFlow & Keras
- NumPy
- Music21
- Streamlit

## 🧠 Model Architecture

The project uses a Recurrent Neural Network with an LSTM layer.

The model includes:

- Embedding Layer
- LSTM Layer
- Dropout Layer
- Dense Output Layer

The model learns patterns from processed musical events and uses them to predict subsequent events.

## 📂 Project Structure

```text
CodeAlpha_Music_Generation/
│
├── CodeAlpha_Music_Generation/
│
├── app.py
├── preprocess.py
├── train_model.py
├── generate_music.py
├── requirements.txt
├── README.md
├── .gitignore
├── melodymind_model.keras
├── melodymind_generated.mid
├── note_mapping.json
└── processed_notes.json
```

*Note: The project structure may include additional files and folders.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PriyadarshaniDevsani/CodeAlpha_Music_Generation.git```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha_Music_Generation
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

## 🎹 How It Works

1. MIDI files are processed to extract musical events.
2. The extracted events are converted into numerical representations.
3. An LSTM neural network is trained to learn musical patterns.
4. The trained model predicts new musical events.
5. The generated sequence is converted into a MIDI file.
6. Users can download their AI-generated composition through the application.

## 📚 Dataset

This project uses the MAESTRO v3.0.0 MIDI dataset, containing classical piano performances.

Dataset credit: MAESTRO Dataset.

The dataset is distributed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0).

## 🚀 Project Objective

The objective of MelodyMind AI is to explore the application of deep learning in music generation and demonstrate how an LSTM neural network can learn musical patterns to create new sequences.

## 👩‍💻 Developed As

CodeAlpha AI Internship – Task 3: Music Generation with AI.

---

**MelodyMind AI | Transforming Patterns into Music**

*Think. Create. Compose.*