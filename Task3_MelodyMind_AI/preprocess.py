from pathlib import Path
import json
from music21 import converter, note, chord

# Dataset location
DATASET_PATH = Path("dataset/maestro-v3.0.0-midi/maestro-v3.0.0")

# Output location
OUTPUT_PATH = Path("processed_notes.json")


def extract_notes(midi_file):
    """Extract notes and chords from a MIDI file."""

    try:
        midi = converter.parse(str(midi_file))
        notes = []

        for element in midi.flatten().notes:

            if isinstance(element, note.Note):
                notes.append(str(element.pitch))

            elif isinstance(element, chord.Chord):
                notes.append(".".join(str(n) for n in element.normalOrder))

        return notes

    except Exception as error:
        print(f"Could not process {midi_file.name}: {error}")
        return []


def main():

    midi_files = list(DATASET_PATH.rglob("*.midi"))

    print("Total MIDI files:", len(midi_files))

    all_notes = []

    for index, midi_file in enumerate(midi_files, start=1):

        extracted = extract_notes(midi_file)
        all_notes.extend(extracted)

        if index % 100 == 0:
            print(f"Processed {index}/{len(midi_files)} files")

    with open(OUTPUT_PATH, "w") as file:
        json.dump(all_notes, file)

    print("\nPreprocessing completed!")
    print("Total musical events extracted:", len(all_notes))
    print("Saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
