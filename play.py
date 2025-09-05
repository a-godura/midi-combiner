import sys
import pygame
import time
import tempfile
import os
from combiner import combine_midi_files

def play_midi(file_path):
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    
    print(f"Playing {file_path}...")
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    print("Playback finished.")

def play_midi_timed(file_path, duration_seconds):
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    
    print(f"Playing {file_path} for {duration_seconds} seconds...")
    pygame.mixer.music.play()
    
    start_time = time.time()
    while pygame.mixer.music.get_busy() and (time.time() - start_time) < duration_seconds:
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.stop()
    print("Playback stopped.")

def demo_mode(groove_file, notes_file, offset=0):
    print("=== DEMO MODE ===")
    
    print("\n1. Playing groove file...")
    play_midi_timed(groove_file, 10)
    
    print("\nPause...")
    time.sleep(1)
    
    print("\n2. Playing notes file...")
    play_midi_timed(notes_file, 10)
    
    print("\nPause...")
    time.sleep(1)
    
    print("\n3. Combining files and playing result...")
    with tempfile.NamedTemporaryFile(suffix='.mid', delete=False) as temp_file:
        temp_output = temp_file.name
    
    try:
        combine_midi_files(groove_file, notes_file, temp_output, offset)
        play_midi_timed(temp_output, 20)
    finally:
        if os.path.exists(temp_output):
            os.unlink(temp_output)
    
    print("\n=== DEMO COMPLETE ===")

if __name__ == "__main__":
    if len(sys.argv) == 2:
        file_path = sys.argv[1]
        play_midi(file_path)
    elif len(sys.argv) == 4 and sys.argv[1] == "--demo":
        groove_file = sys.argv[2]
        notes_file = sys.argv[3]
        demo_mode(groove_file, notes_file)
    elif len(sys.argv) == 5 and sys.argv[1] == "--demo":
        groove_file = sys.argv[2]
        notes_file = sys.argv[3]
        offset = int(sys.argv[4])
        demo_mode(groove_file, notes_file, offset)
    else:
        print("Usage:")
        print("  python play.py <file_path>")
        print("  python play.py --demo <groove_file> <notes_file> [offset]")
        sys.exit(1)
