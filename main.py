import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musicLib
import requests             
import os
from dotenv import load_dotenv
from google import genai 
from google.genai import types              # For optional safety settings

load_dotenv()  # loads from .env

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def speak(text):
    print(f"Tara: {text}")
    engine = pyttsx3.init('sapi5')
    engine.setProperty('volume', 1.0)
    engine.setProperty('rate', 200)
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.1)

def aiProcessor(command):
    prompt = f"""You are a virtual assistant named Tara, skilled in general tasks like Alexa and Google Assistant. 
Keep responses concise and friendly.

User: {command}
Tara:"""

    try:
        # Generate content using the new client
        response = client.models.generate_content(
            model="gemini-2.5-flash",          # Correct model name in new API
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.7,
                max_output_tokens=200
            )
        )
        return response.text.strip()
    except Exception as e:
        print(f"Gemini error: {e}")
        return "Sorry, I'm having trouble connecting to my brain right now."

def processCommand(c):
    if "open google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in c.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in c.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLib.music.get(song)
        if link:
            webbrowser.open(link)
        else:
            speak(f"Sorry, I couldn't find the song {song}")
    else:
        output = aiProcessor(c)
        speak(output)

if __name__ == "__main__":
    recognizer = sr.Recognizer()
    speak("Tara Loading... speak up")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                word = recognizer.recognize_google(audio).lower().strip()
                print(f"You said: {word}")

            if word == "hey tara":
                time.sleep(1)
                print("Tara Activated")
                speak("Yes Tanvi, how can I help you?")
                time.sleep(2)

                with sr.Microphone() as source:
                    print("Tara's Active...")
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
                    command = recognizer.recognize_google(audio).lower()
                    print(f"You said: {command}")

                    processCommand(command)

        except sr.UnknownValueError:
            print("Sorry, I didn't catch that.")
        except Exception as e:
            print(f"Sorry the error was: {e}")