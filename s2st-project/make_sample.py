import numpy as np
import soundfile as sf

sr = 16000
t = np.linspace(0, 1, int(sr * 1), False)
sig = 0.05 * np.sin(2 * np.pi * 220 * t)
sf.write("data/sample.wav", sig, sr)
print("Saved data/sample.wav")
