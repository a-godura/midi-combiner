# MIDI Combiner

A Python tool that combines the rhythm/timing of one MIDI file with the notes of another, creating a more humanized and dynamic sound for piano and other instruments that would otherwise sound robotic.

## Overview

This project takes two MIDI files:
- **Rhythm source** (file1): Provides the natural timing and velocity variations
- **Note source** (file2): Provides the musical notes/melody

The combiner maps the notes from the second file onto the timing structure of the first file, preserving the human feel of the rhythm while using the desired musical content.

## Files

- `combiner.py` - Main script that combines MIDI files
- `play.py` - Script for playing MIDI files (uses pygame)
- `Notes.mid` - Sample notes file
- `Groov.mid` - Sample rhythm file

## Usage

### Combining MIDI Files

```bash
python combiner.py <rhythm_file> <notes_file> <output_file> <matching_offset>
```

#### Parameters

- `rhythm_file`: MIDI file providing the timing/rhythm (e.g., `Groov.mid`)
- `notes_file`: MIDI file providing the notes/melody (e.g., `Notes.mid`)
- `output_file`: Name for the combined output file
- `matching_offset`: Integer offset to align the note sequences

#### Example

```bash
python combiner.py Groov.mid Notes.mid output.mid 0
```

### Playing and Testing

The `play.py` script provides playback functionality and a demo mode:

#### Play a single MIDI file:
```bash
python play.py <file_path>
```

#### Demo mode (compare before/after):
```bash
python play.py --demo <groove_file> <notes_file> [offset]
```

The demo mode will:
1. Play the groove file for 10 seconds
2. Play the notes file for 10 seconds  
3. Combine the files and play the result for 20 seconds

#### Demo Example:
```bash
python play.py --demo Groov.mid Notes.mid 0
```

## How It Works

1. Extracts timing information (note_on/note_off events) from the rhythm file
2. Extracts note values from the notes file
3. Maps each note from the notes file to the corresponding timing event from the rhythm file
4. Preserves the original velocity and timing variations for a natural sound
5. Outputs a new MIDI file with the combined result

## Requirements

- Python 3.x
- `mido` library for MIDI file handling
- `pygame` library for playback (optional)

Install dependencies:
```bash
pip install mido pygame
```

## Use Cases

- Adding human timing to programmatically generated melodies
- Applying the groove of a live performance to a different melody
- Creating more natural-sounding MIDI sequences
- Quickly humanizing robotic-sounding piano parts