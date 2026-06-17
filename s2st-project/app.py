import os
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import uuid
# Ensure compatibility shim
try:
    import cgi
except ImportError:
    import legacy_cgi as cgi

app = Flask(__name__)
CORS(app)

translator = Translator()
TEMP_DIR = "static/temp"
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)

LANGUAGES = {
    "English": "en", "Spanish": "es", "French": "fr", "German": "de",
    "Hindi": "hi", "Tamil": "ta", "Telugu": "te", "Kannada": "kn",
    "Malayalam": "ml", "Marathi": "mr", "Chinese (Simplified)": "zh-cn",
    "Japanese": "ja", "Korean": "ko", "Arabic": "ar"
}

@app.route('/')
def index():
    return render_template('index.html', languages=LANGUAGES)

@app.route('/translate_text', methods=['POST'])
def translate_text():
    data = request.json
    text = data.get('text')
    src = data.get('src', 'en')
    dest = data.get('dest', 'ta')
    
    try:
        translated = translator.translate(text, src=src, dest=dest).text
        tts = gTTS(text=translated, lang=dest)
        filename = f"{uuid.uuid4()}.mp3"
        filepath = os.path.join(TEMP_DIR, filename)
        tts.save(filepath)
        
        return jsonify({
            "input": text,
            "translated": translated,
            "audio_url": f"/static/temp/{filename}"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/translate_audio', methods=['POST'])
def translate_audio():
    if 'audio' not in request.files:
        return jsonify({"error": "No audio file"}), 400
    
    audio_file = request.files['audio']
    src = request.form.get('src', 'en')
    dest = request.form.get('dest', 'ta')
    
    # Save original
    original_path = os.path.join(TEMP_DIR, f"orig_{uuid.uuid4()}")
    audio_file.save(original_path)
    
    # Convert to WAV using pydub
    from pydub import AudioSegment
    audio_path = os.path.join(TEMP_DIR, f"{uuid.uuid4()}.wav")
    try:
        audio_segment = AudioSegment.from_file(original_path)
        audio_segment.export(audio_path, format="wav")
    except Exception as e:
        return jsonify({"error": f"Audio conversion failed: {str(e)}"}), 500
    finally:
        if os.path.exists(original_path):
            os.remove(original_path)
    
    recognizer = sr.Recognizer()
    try:
        with sr.AudioFile(audio_path) as source:
            audio_data = recognizer.record(source)
            recognized_text = recognizer.recognize_google(audio_data, language=src)
            
        translated = translator.translate(recognized_text, src=src, dest=dest).text
        tts = gTTS(text=translated, lang=dest)
        tts_filename = f"{uuid.uuid4()}.mp3"
        tts_path = os.path.join(TEMP_DIR, tts_filename)
        tts.save(tts_path)
        
        return jsonify({
            "input": recognized_text,
            "translated": translated,
            "audio_url": f"/static/temp/{tts_filename}"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
