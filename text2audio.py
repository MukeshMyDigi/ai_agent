from gtts import gTTS
import pygame
import time
import os


def play_audio(path):
    pygame.mixer.init()
    pygame.mixer.music.load(path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(1)
    pygame.mixer.music.stop()
    pygame.mixer.quit()
    
def hin2audio(text, path):
    if os.path.exists(path):
        os.remove(path)

    tts = gTTS(text, lang='hi')
    tts.save(path)

def eng2audio(text, path):
    if os.path.exists(path):
        os.remove(path)

    tts = gTTS(text, lang='en')
    tts.save(path)
   
def bengali2audio(text, path):
    if os.path.exists(path):
        os.remove(path)

    tts = gTTS(text, lang='bn')  # Language code for Bengali is 'bn'
    tts.save(path)

def punjabi2audio(text, path):
    if os.path.exists(path):
        os.remove(path)

    tts = gTTS(text, lang='pa')  # Language code for Punjabi is 'pa'
    tts.save(path)

def marathi2audio(text, path):
    if os.path.exists(path):
        os.remove(path)

    tts = gTTS(text, lang='mr')  # Language code for Marathi is 'mr'
    tts.save(path)

def tamil2audio(text, path):
    if os.path.exists(path):
        os.remove(path)

    tts = gTTS(text, lang='ta')  # Language code for Tamil is 'ta'
    tts.save(path)

def telugu2audio(text, path):
    if os.path.exists(path):
        os.remove(path)

    tts = gTTS(text, lang='te')  # Language code for Telugu is 'te'
    tts.save(path)

# Example usage
# text = "Hello, this is a test."
# audio_path = "punjabi_audio.mp3"
# punjabi2audio(text, audio_path)
# play_audio(audio_path)
 