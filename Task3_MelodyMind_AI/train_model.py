import json
import numpy as np
import tensorflow as tf

from pathlib import Path
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout

# =====================================
# 1. LOAD PROCESSED MUSICAL DATA
# =====================================

print("Loading musical dataset...")

with open("processed_notes.json", "r") as file:
    notes = json.load(file)

# =====================================
# 2. CREATE MUSICAL VOCABULARY
# =====================================

vocabulary = sorted(set(notes))

note_to_int = {
    note: number
    for number, note in enumerate(vocabulary)
}

int_to_note = {
    number: note
    for note, number in note_to_int.items()
}

encoded_notes = np.array(
    [note_to_int[note] for note in notes],
    dtype=np.int32
)

vocab_size = len(vocabulary)

print("Vocabulary size:", vocab_size)

# Save vocabulary for music generation

with open("note_mapping.json", "w") as file:
    json.dump(int_to_note, file)

# =====================================
# 3. PREPARE TRAINING SEQUENCES
# =====================================

SEQUENCE_LENGTH = 50
STEP = 20
MAX_SEQUENCES = 120000

print("Preparing training sequences...")

starts = np.arange(
    0,
    len(encoded_notes) - SEQUENCE_LENGTH,
    STEP
)

if len(starts) > MAX_SEQUENCES:
    rng = np.random.default_rng(42)
    starts = np.sort(
        rng.choice(starts, MAX_SEQUENCES, replace=False)
    )

X = np.stack([
    encoded_notes[i:i + SEQUENCE_LENGTH]
    for i in starts
])

y = encoded_notes[starts + SEQUENCE_LENGTH]

print("Training sequences:", len(X))
print("Input shape:", X.shape)

# =====================================
# 4. BUILD LSTM MODEL
# =====================================

print("Building LSTM model...")

model = Sequential([
    tf.keras.Input(shape=(SEQUENCE_LENGTH,)),

    Embedding(
        input_dim=vocab_size,
        output_dim=128
    ),

    LSTM(128),

    Dropout(0.2),

    Dense(vocab_size, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# =====================================
# 5. TRAIN THE MODEL
# =====================================

print("Starting AI music model training...")

history = model.fit(
    X,
    y,
    epochs=5,
    batch_size=128,
    validation_split=0.1,
    shuffle=True
)

# =====================================
# 6. SAVE TRAINED MODEL
# =====================================

model.save("melodymind_model.keras")

print("\nTraining completed successfully!")
print("Model saved as melodymind_model.keras")
print("Vocabulary saved as note_mapping.json")