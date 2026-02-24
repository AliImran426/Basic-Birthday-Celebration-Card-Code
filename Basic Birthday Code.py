import pygame
import os
import time
import threading
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def play_music(mp3File):
    pygame.mixer.init()
    pygame.mixer.music.load(resource_path(mp3File))
    pygame.mixer.music.play()

def wait_for_input():
    input()
    pygame.mixer.music.stop()
# to play music just remove # from music and input thread and put hpday.mp3 file in the same folder as this code

#music_thread = threading.Thread(target=play_music, args=('hpday.mp3',))
#input_thread = threading.Thread(target=wait_for_input)

#music_thread.start()
#input_thread.start()

def typing_animation(text, delay=0.05):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_wish(name="Random Guy"):
    print()
    typing_animation(f" Happy Birthday to you..... {name}! ")
    typing_animation("Wishing you a great year ahead")
    print()

def print_cake(name="Random Guy"):
    name = name.center(12)
    print(f'''
       ,   ,   ,   ,
      |~~~|~~~|~~~|
     _|___________|_
    |               |
    |  {name} |
    |_______________|
    (_______________)
''')

if __name__ == "__main__":
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print_wish("Random Guy")
        print_cake("Random Guy")
        time.sleep(10)
