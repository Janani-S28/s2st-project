Cascade Pipeline: The project implements a Cascaded Speech-to-Speech Translation (S2ST) flow combining ASR (Automatic Speech Recognition), MT (Machine Translation), and TTS (Text-to-Speech).
Multi-Language Support: It translates speech and text between 14+ languages including English, Tamil, French, Spanish, Japanese, and Chinese.
Triple-Interface System: The backend powers a Flask web dashboard, a native Tkinter desktop application (s2s.py), and a custom Chrome extension popup.
Local Integration: The backend server converts web audio formats using pydub, recognizes speech using Google ASR, translates with googletrans, and synthesizes speech using gTTS.
Web-Selection Translator: The Chrome extension adds a browser context menu to highlight, right-click, translate, and speak text selection on any webpage via a floating overlay.
