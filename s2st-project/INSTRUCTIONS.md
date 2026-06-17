# Step-by-Step Instructions to Run the S2ST Project

Follow these instructions in order to set up and run the Speech-to-Speech Translation code.

### Step 1: Open Terminal
Open your terminal (PowerShell or Command Prompt) and navigate to the project directory:
```powershell
cd c:\Users\ADMIN\s2st-project
```

### Step 2: Set up Virtual Environment (Optional but Recommended)
If you haven't already, create and activate a virtual environment to keep your dependencies isolated:
```powershell
# Create the environment
python -m venv .venv

# Activate the environment
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Required Libraries
Install all the necessary Python packages listed in `requirements.txt`:
```powershell
pip install -r requirements.txt
```

### Step 4: Generate the Test Audio File
The translation script expects an audio file at `data/sample.wav`. Run this command to generate a placeholder file:
```powershell
python make_sample.py
```

### Step 5: Run the Translation Pipeline
Finally, run the main script to perform Speech Recognition (ASR) and Translation:
```powershell
python src/train_cascade.py
```

### Expected Output
When you run the final script, you should see output similar to this:
```text
ASR output: hello world
Translation: Bonjour le monde
```

---

## Troubleshooting
- **Missing `data/` folder**: If the script fails because the `data` directory is missing, create it manually: `mkdir data`.
- **Torch errors**: If you have issues with `torch`, ensure you have a compatible version of Python (3.8 - 3.11).
- **Soundfile errors**: You may need to install `libsndfile` if you are on a bare-bones system, though on Windows it usually comes with the `soundfile` pip package.
