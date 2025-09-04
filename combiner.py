import sys
from mido import MidiFile, MidiTrack, Message, MetaMessage

def combine_midi_files(file1_path, file2_path, output_path, offset=0):
    # Load the MIDI files
    midi1 = MidiFile(file1_path)
    midi2 = MidiFile(file2_path)
    
    # Create a new MIDI file with the same metadata as the second MIDI file
    output_midi = MidiFile()
    output_midi.ticks_per_beat = midi2.ticks_per_beat
    
    # Get the note values and timing information
    notes1 = []
    notes2 = []
    combined_notes = []
    previously_played = [0] * 256
    
    # track with correct timing
    for track in midi1.tracks:
        for msg in track:
            if msg.type == 'note_on' or msg.type == 'note_off':
                notes1.append(msg)
            elif type(msg) == MetaMessage:
                combined_notes.append(msg)

    # the track with correct notes
    for track in midi2.tracks:
        for msg in track:
            if msg.type == 'note_on':
                notes2.append(msg)

    if offset > 0:
        notes2 = notes2[offset:]
    elif offset < 0:
        notes_removed = 0
        for i in range(len(notes1)):
            if notes1[i].type == 'note_on':
                notes_removed = notes_removed + 1
                if notes_removed > offset:
                    break
            notes1 = notes1[1:]
    
    # Combine the note values from the second file with the timing from the first file
    min_length = min(len(notes1), len(notes2))
    notes2_index = 0
    
    for i in range(len(notes1)):
        if notes2_index >= len(notes2):
            break

        timing_msg = notes1[i]
        note_msg = notes2[notes2_index]
        desired_note = 0

        if timing_msg.type == 'note_on':
            previously_played[timing_msg.note] = note_msg.note
            desired_note = note_msg.note
            notes2_index = notes2_index + 1
        else:
            if (previously_played[timing_msg.note] == 0):
                print("\n\n\n\n<--------ERROR-------->\n\n\n\n")
            desired_note = previously_played[timing_msg.note]
            previously_played[timing_msg.note] = 0


        combined_msg = Message(type=timing_msg.type, channel=timing_msg.channel, note=desired_note, velocity=timing_msg.velocity, time=timing_msg.time)
        combined_notes.append(combined_msg)
    
    # Create a new track and add the combined notes
    output_track = MidiTrack()
    output_track.extend(combined_notes)
    print(f'track: {output_track}')
    
    # Add the track to the output MIDI file
    output_midi.tracks.append(output_track)
    
    # Save the output MIDI file
    output_midi.save(output_path)

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python combine_midi.py <file1_path> <file2_path> <output_path> <matching_offset>")
        sys.exit(1)
    
    file1_path = sys.argv[1]
    file2_path = sys.argv[2]
    output_path = sys.argv[3]
    matching_offset = int(sys.argv[4])
    
    combine_midi_files(file1_path, file2_path, output_path, matching_offset)
