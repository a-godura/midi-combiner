import sys
import pygame

def play_midi(file_path):
    # Initialize pygame
    pygame.init()
    
    # Set up the MIDI player
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    
    # Play the MIDI file
    print(f"Playing {file_path}...")
    pygame.mixer.music.play()
    
    # Wait for the music to finish
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    print("Playback finished.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python play_midi.py <file_path>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    play_midi(file_path)
