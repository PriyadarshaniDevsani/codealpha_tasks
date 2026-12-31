
import json
import random
import numpy as np
import tensorflow as tf

from music21 import stream, note, chord, pitch

# =====================================
# 1. LOAD TRAINED MODEL
# =====================================

print("Loading MelodyMind AI model...")

model = tf.keras.models.load_model("melodymind_model.keras")

# =====================================
# 2. LOAD MUSICAL VOCABULARY
# =====================================

with open("note_mapping.json", "r") as file:
    mapping = json.load(file)

int_to_note = {
    int(key): value
    for key, value in mapping.items()
}

with open("processed_notes.json", "r") as file:
    notes = json.load(file)

note_to_int = {
    value: int(key)
    for key, value in mapping.items()
}

vocab_size = len(int_to_note)

print("Vocabulary loaded:", vocab_size)

# =====================================
# 3. PREPARE INITIAL SEQUENCE
# =====================================

SEQUENCE_LENGTH = 50

start = random.randint(0, len(notes) - SEQUENCE_LENGTH)

seed = notes[start:start + SEQUENCE_LENGTH]

pattern = [note_to_int[n] for n in seed]

# =====================================
# 4. GENERATE NEW MUSIC
# =====================================

print("Generating a new musical sequence...")

generated_notes = []

TEMPERATURE = 0.8
GENERATE_LENGTH = 200

for _ in range(GENERATE_LENGTH):

    input_sequence = np.array([pattern[-SEQUENCE_LENGTH:]])

    predictions = model.predict(input_sequence, verbose=0)[0]

    predictions = np.log(predictions + 1e-8) / TEMPERATURE

    probabilities = tf.nn.softmax(predictions).numpy()

    next_note = np.random.choice(
        vocab_size,
        p=probabilities
    )

    generated_notes.append(int_to_note[next_note])

    pattern.append(next_note)


# =====================================
# 5. CONVERT NOTES INTO MIDI
# =====================================

print("Converting generated notes into MIDI...")

output = stream.Stream()

for token in generated_notes:

    parts = token.split(".")

    if all(part.isdigit() for part in parts):

        pitches = [
            pitch.Pitch(midi=60 + int(value))
            for value in parts
        ]

        if len(pitches) == 1:
            musical_event = note.Note(pitches[0])
        else:
            musical_event = chord.Chord(pitches)

    else:
        musical_event = note.Note(token)

    musical_event.duration.quarterLength = 0.5

    output.append(musical_event)


# =====================================
# 6. SAVE GENERATED MUSIC
# =====================================

output.write("midi", fp="melodymind_generated.mid")

print("\nMusic generation completed!")
print("Generated MIDI: melodymind_generated.mid")
print("Total generated events:", len(generated_notes))
