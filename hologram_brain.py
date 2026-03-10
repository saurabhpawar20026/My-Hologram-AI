import speech_recognition as sr
from gtts import gTTS
import pygame
import os

# Voice system setup
pygame.mixer.init()

def speak(text):
    print("AI keh raha hai:", text)
    tts = gTTS(text=text, lang='hi')
    tts.save("voice.mp3")
    pygame.mixer.music.load("voice.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        continue

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Suno... (Listening)")
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio, language='hi-IN')
        print(f"Aapne kaha: {query}")
        return query.lower()
    except:
        return ""

# ---- Main Program ----
speak("Hologram system active ho gaya hai. Boliye!")

while True:
    user_input = take_command()

    if "kaise ho" in user_input:
        speak("Main ekdum mast hoon! Aapka project kaisa chal raha hai?")
    
    elif "apna naam batao" in user_input:
        speak("Mera naam Holo-AI hai, main aapka holographic assistant hoon.")

    elif "band karo" in user_input or "alvida" in user_input:
        speak("Theek hai, ab main sone ja raha hoon. Bye!")
        break