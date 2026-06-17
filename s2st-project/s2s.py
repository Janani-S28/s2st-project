import os
import threading
import tkinter as tk
from tkinter import ttk, messagebox

import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import pygame

# ---------- Language maps ----------
LANGUAGES = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Tamil": "ta",
    "Telugu": "te",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Marathi": "mr",
    "Chinese (Simplified)": "zh-cn",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Russian": "ru",
    "Portuguese": "pt",
    "Italian": "it",
    "Turkish": "tr",
}

# ---------- Translator (persistent) ----------
translator = Translator()
pygame.mixer.init()

def quick_translate(text, src_lang, dest_lang):
    """Fast translation using googletrans."""
    if not text.strip():
        return ""
    result = translator.translate(text, src=src_lang, dest=dest_lang)
    return result.text.strip()

def play_audio(file_path: str):
    if not os.path.exists(file_path):
        return
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
    except Exception as e:
        messagebox.showerror("Playback error", f"Could not play audio:\n{e}")

def perform_translation_workflow(text, input_lang_code, target_lang_code, status_var, output_text):
    if not text.strip():
        status_var.set("Ready")
        return

    # Show recognized/input text
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, f"Input: {text}\n")
    output_text.config(state="disabled")

    # Quick translate
    try:
        status_var.set("Translating…")
        translated_text = quick_translate(text, input_lang_code, target_lang_code)
    except Exception as e:
        status_var.set("Ready")
        messagebox.showerror("Translation error", str(e))
        return

    output_text.config(state="normal")
    output_text.insert(tk.END, f"Translated: {translated_text}\n")
    output_text.config(state="disabled")

    # TTS
    try:
        status_var.set("Synthesizing…")
        tts = gTTS(text=translated_text, lang=target_lang_code)
        output_file = "output_speech.mp3"
        tts.save(output_file)
    except Exception as e:
        status_var.set("Ready")
        messagebox.showerror("TTS error", str(e))
        return

    # Play
    status_var.set("Playing…")
    play_audio(output_file)
    status_var.set("Ready")

def record_and_translate(input_lang_code, target_lang_code, status_var, output_text):
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            status_var.set("Listening…")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            # Removed timeout to prevent the crash you saw
            audio = recognizer.listen(source, phrase_time_limit=10)
    except Exception as e:
        status_var.set("Ready")
        messagebox.showerror("Microphone error", str(e))
        return

    try:
        status_var.set("Recognizing…")
        recognized_text = recognizer.recognize_google(audio, language=input_lang_code)
        perform_translation_workflow(recognized_text, input_lang_code, target_lang_code, status_var, output_text)
    except Exception as e:
        status_var.set("Ready")
        messagebox.showerror("Recognition error", str(e))

# ---------- UI ----------
def start_recording(input_combo, target_combo, status_var, output_text):
    input_lang_code = LANGUAGES[input_combo.get()]
    target_lang_code = LANGUAGES[target_combo.get()]
    threading.Thread(
        target=record_and_translate,
        args=(input_lang_code, target_lang_code, status_var, output_text),
        daemon=True,
    ).start()

def translate_manual_text(text_entry, input_combo, target_combo, status_var, output_text):
    text = text_entry.get()
    input_lang_code = LANGUAGES[input_combo.get()]
    target_lang_code = LANGUAGES[target_combo.get()]
    threading.Thread(
        target=perform_translation_workflow,
        args=(text, input_lang_code, target_lang_code, status_var, output_text),
        daemon=True,
    ).start()

def build_ui():
    root = tk.Tk()
    root.title("Advanced S2ST - Text & Voice")
    root.geometry("600x520")

    main = ttk.Frame(root, padding=16)
    main.pack(fill="both", expand=True)

    # Language Selection
    labels_frame = ttk.Frame(main)
    labels_frame.pack(fill="x", pady=(0, 10))
    
    ttk.Label(labels_frame, text="From:").pack(side="left")
    input_combo = ttk.Combobox(labels_frame, values=list(LANGUAGES.keys()), state="readonly", width=15)
    input_combo.set("English")
    input_combo.pack(side="left", padx=5)

    ttk.Label(labels_frame, text="To:").pack(side="left")
    target_combo = ttk.Combobox(labels_frame, values=list(LANGUAGES.keys()), state="readonly", width=15)
    target_combo.set("Tamil")
    target_combo.pack(side="left", padx=5)

    # Voice section
    ttk.Label(main, text="Voice Translation", font=("Segoe UI", 10, "bold")).pack(anchor="w")
    status_var = tk.StringVar(value="Ready")
    record_btn = ttk.Button(main, text="🎙️ Start Recording",
                            command=lambda: start_recording(input_combo, target_combo, status_var, output_text))
    record_btn.pack(fill="x", pady=5)
    ttk.Label(main, textvariable=status_var, foreground="blue").pack(anchor="w")

    # Text section
    ttk.Separator(main, orient="horizontal").pack(fill="x", pady=15)
    ttk.Label(main, text="Text Translation", font=("Segoe UI", 10, "bold")).pack(anchor="w")
    text_entry = ttk.Entry(main)
    text_entry.pack(fill="x", pady=5)
    text_btn = ttk.Button(main, text="✍️ Translate Text",
                          command=lambda: translate_manual_text(text_entry, input_combo, target_combo, status_var, output_text))
    text_btn.pack(fill="x")

    # Output section
    ttk.Separator(main, orient="horizontal").pack(fill="x", pady=15)
    output_text = tk.Text(main, height=8, wrap="word", state="disabled")
    output_text.pack(fill="both", expand=True, pady=5)

    play_btn = ttk.Button(main, text="▶️ Replay Last Audio",
                          command=lambda: play_audio("output_speech.mp3"))
    play_btn.pack(fill="x", pady=(5, 0))

    root.mainloop()

if __name__ == "__main__":
    build_ui()
