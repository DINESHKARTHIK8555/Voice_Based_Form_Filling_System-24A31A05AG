import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import pyttsx3
import pandas as pd
import datetime

# Initialize TTS and Recognizer
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Capture voice input and convert to text"""
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print("🎙 Listening...")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"✅ You said: {text}")
        return text
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Please repeat.")
        return listen()
    except sr.RequestError:
        speak("Network error. Please check your internet connection.")
        return ""

# ---------------- GUI ----------------
root = tk.Tk()
root.title("🎙 Voice-Based Student Form Filling System")
root.geometry("750x650")
root.configure(bg="#FFF8E7")

title = tk.Label(root, text="🎓 Voice-Based Student Form", font=("Arial", 20, "bold"), bg="#FFF8E7", fg="#8B4513")
title.pack(pady=10)

# Scrollable frame setup
canvas = tk.Canvas(root, bg="#FFF8E7", highlightthickness=0)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
scroll_frame = tk.Frame(canvas, bg="#FFF8E7")
scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Form fields
fields = [
    "Full Name",
    "Roll Number / Student ID",
    "Gender",
    "Date of Birth",
    "Department / Branch",
    "Year of Study",
    "Section / Class",
    "College Name",
    "University / Board",
    "Mobile Number",
    "Address",
    "Skills",
    "Languages Known",
    "CGPA / Percentage"
]

entries = {}

def create_field(label_text):
    frame = tk.Frame(scroll_frame, bg="#FFF8E7")
    frame.pack(fill="x", pady=5, padx=25)
    label = tk.Label(frame, text=label_text, width=25, anchor="w", bg="#FFF8E7", font=("Arial", 11))
    label.pack(side="left")
    entry = tk.Entry(frame, width=45, font=("Arial", 11))
    entry.pack(side="left", padx=5)
    entries[label_text] = entry
    return entry

# Create entry boxes
for field in fields:
    create_field(field)

def fill_by_voice():
    """Voice input for all fields"""
    speak("Starting voice-based form filling. Please answer each question clearly.")
    for field in fields:
        speak(f"Please tell your {field}")
        value = listen()
        entries[field].delete(0, tk.END)
        entries[field].insert(0, value)
    speak("All fields have been filled successfully.")

def submit_form():
    """Save form data to CSV"""
    data = {field: entries[field].get() for field in fields}
    if not data["Full Name"]:
        messagebox.showwarning("Warning", "Full Name is required!")
        return

    data["Submitted On"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save to CSV
    df = pd.DataFrame([data])
    try:
        old_df = pd.read_csv("students.csv")
        df = pd.concat([old_df, df], ignore_index=True)
    except FileNotFoundError:
        pass

    df.to_csv("students.csv", index=False)
    speak("Your form has been submitted successfully.")
    messagebox.showinfo("Success", "Form submitted successfully!")

# Buttons
btn_frame = tk.Frame(scroll_frame, bg="#FFF8E7")
btn_frame.pack(pady=15)
tk.Button(btn_frame, text="🎤 Fill by Voice", command=fill_by_voice, bg="#8B4513", fg="white", font=("Arial", 12), padx=10, pady=5).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="💾 Submit Form", command=submit_form, bg="#2E8B57", fg="white", font=("Arial", 12), padx=10, pady=5).grid(row=0, column=1, padx=10)

root.mainloop()