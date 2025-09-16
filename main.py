import speech_recognition as sr
import webbrowser
import pyttsx3
import musicList
import requests
import google.generativeai as genai
from gtts import gTTS
import pygame
import os

# === Configuration ===
newsapi = "6631a1796b5a4ab99e2b4b54b85670c1"
genai.configure(api_key="AIzaSyAQ4TKwOr99W4Gu3f12IhaHuXzBYAMbGiQ")  # ✅ Replace with your key
model = genai.GenerativeModel("gemini-1.5-flash")  # You can also use "gemini-pro"

recognizer = sr.Recognizer()
engine = pyttsx3.init()

# === Speak Function ===
def speak(text):
    tts = gTTS(text)
    tts.save("temp.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()

    # Wait for playback to finish
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.stop()
    pygame.mixer.quit()  # ✅ Ensure pygame releases the file
    try:
        os.remove("temp.mp3")
    except Exception as e:
        print(f"Could not delete temp.mp3: {e}")

# === Gemini AI Response ===
def aiProcess(command):
    response = model.generate_content(command)
    return response.text.strip()

# === Command Processing ===
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        if song in musicList.music:
            link = musicList.music[song]
            webbrowser.open(link)
        else:
            speak("Song not found in the list.")
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200:
            articles = r.json().get('articles', [])
            for article in articles[:5]:
                speak(article['title'])
        else:
            speak("Failed to fetch news.")
    else:
        output = aiProcess(c)
        speak(output)

# === Main Wake Word Listener ===
if __name__ == "__main__":
    speak("Initializing Alexa...")
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)
                word = recognizer.recognize_google(audio)
                if word.lower() == "alexa":
                    speak("Yes?")
                    with sr.Microphone() as source:
                        print("Alexa Active...")
                        audio = recognizer.listen(source)
                        command = recognizer.recognize_google(audio)
                        print(f"Command: {command}")
                        processCommand(command)
        except Exception as e:
            print(f"Error: {e}")
