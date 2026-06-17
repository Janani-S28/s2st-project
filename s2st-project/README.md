# 🎙️ S2ST Cascade Translation Project

This project implements a **Speech-to-Speech Translation (S2ST)** pipeline using a cascade approach:
1.  **ASR (Automatic Speech Recognition)**: Powered by OpenAI's Whisper (Whisper-Tiny).
2.  **Machine Translation**: English to French using Helsinki-NLP's OPUS-MT.

---

## 🚀 Quick Start Guide

Follow these steps to set up and run the translation pipeline.

### 1. Environment Setup
Ensure you have Python 3.8+ installed. It is recommended to use a virtual environment.

```powershell
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### 2. Generate Sample Audio
Before running the translation, you need a sample audio file. Run the utility script to generate a dummy `sample.wav`:

```powershell
python make_sample.py
```
*Note: This generates a 1-second sine wave as a placeholder. For real testing, replace `data/sample.wav` with a recording of English speech.*

### 3. Run the Translation Pipeline
Execute the main script to process the audio and see the translation:

```powershell
python src/train_cascade.py
```

---

## 📂 Project Structure

- `src/train_cascade.py`: The main execution script.
- `make_sample.py`: Utility to generate test audio data.
- `data/`: Directory where audio files are stored.
- `requirements.txt`: List of necessary Python libraries.

---

## 🛠️ Requirements
The following core libraries are used:
- `transformers`: Hugging Face library for ASR and Translation models.
- `torch`: Deep learning framework.
- `soundfile`: Library for reading/writing audio files.

---

> [!TIP]
> **Pro Tip:** If you want to use a more powerful model, you can change the `model` parameter in `src/train_cascade.py` (e.g., from `openai/whisper-tiny` to `openai/whisper-base`).
