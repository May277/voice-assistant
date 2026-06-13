import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import random

# Initialize recognizer and TTS engine
recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()

# Configure TTS voice
voices = tts_engine.getProperty('voices')
tts_engine.setProperty('voice', voices[1].id)  # female voice
tts_engine.setProperty('rate', 160)

# Speak function
def speak(text):
    tts_engine.say(text)
    tts_engine.runAndWait()

# Listen function
def listen():
    with sr.Microphone() as source:
        output_box.insert(tk.END, "Listening...\n")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            output_box.insert(tk.END, f"You said: {command}\n")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Speech service unavailable.")
            return ""

# Command processor
def process_command(command):
    if "hello" in command:
        response = "Hello! How can I help you today?"
    elif "time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        response = f"The time is {now}"
    elif "date" in command:
        today = datetime.date.today().strftime("%B %d, %Y")
        response = f"Today's date is {today}"
    elif "joke" in command:
        jokes = [
            "Why don’t scientists trust atoms? Because they make up everything!",
            "I told my computer I needed a break, and it said no problem—it needed one too."
        ]
        response = random.choice(jokes)
    elif "wikipedia" in command:
        try:
            topic = command.replace("wikipedia", "").strip()
            summary = wikipedia.summary(topic, sentences=2)
            response = summary
        except:
            response = "Sorry, I couldn't find that on Wikipedia."
    elif "exit" in command or "quit" in command:
        response = "Goodbye!"
        speak(response)
        root.destroy()
        return
    else:
        response = "I don't know how to do that yet."

    output_box.insert(tk.END, f"Assistant: {response}\n")
    speak(response)

# Button actions
def start_listening():
    command = listen()
    if command:
        process_command(command)

# GUI setup
root = tk.Tk()
root.title("Voice Assistant")
root.geometry("500x400")
root.configure(bg="#2C3E50")

# Title label
title_label = tk.Label(root, text="🎙️ Voice Assistant", font=("Arial", 18, "bold"), fg="white", bg="#2C3E50")
title_label.pack(pady=10)

# Output box
output_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=15, font=("Arial", 12))
output_box.pack(pady=10)

# Buttons
btn_frame = tk.Frame(root, bg="#2C3E50")
btn_frame.pack(pady=10)

listen_btn = tk.Button(btn_frame, text="🎤 Speak", font=("Arial", 14), bg="#27AE60", fg="white", command=start_listening)
listen_btn.grid(row=0, column=0, padx=10)

exit_btn = tk.Button(btn_frame, text="❌ Exit", font=("Arial", 14), bg="#E74C3C", fg="white", command=root.destroy)
exit_btn.grid(row=0, column=1, padx=10)

# Run GUI
speak("Voice assistant activated. How can I help you?")
root.mainloop()
