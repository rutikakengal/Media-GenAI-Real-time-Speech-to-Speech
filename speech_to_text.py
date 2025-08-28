import whisper
import sounddevice as sd
import numpy as np
import wavio

# Load Whisper model
model = whisper.load_model("base")

duration = 3  
samplerate = 16000  
print("🎤 Speak now...")

recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype=np.float32)
sd.wait()  

# Save as WAV file
file = "input.wav"
wavio.write(file, recording, samplerate, sampwidth=2)

# Transcribe with Whisper
result = model.transcribe(file)
print("✅ Recognized Text:", result["text"])
