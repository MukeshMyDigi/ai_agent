# import whisper 

# model = whisper.load_model("base") 

# result = model.transcribe("/home/mukesh/MDR/AI Agent/Learn_English_Naturally.mp3") 
# print(result["text"])

import whisper
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import warnings

# Suppress FP16 warning on CPU
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")

# Load Whisper model
model = whisper.load_model("base")

# Record audio from microphone
def record_audio(duration=10, fs=16000, output_file="microphone_input.wav"):
    print(f"🎤 Recording for {duration} seconds... Speak now!")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.int16)
    sd.wait()  # Wait until recording is finished
    wav.write(output_file, fs, recording)
    print("✅ Recording complete and saved to", output_file)
    return output_file

# Record 10 seconds of audio
audio_path = record_audio(duration=10)

# Transcribe audio
result = model.transcribe(audio_path)

# Print transcription
print("\n📝 Transcription:\n")
print(result["text"])
