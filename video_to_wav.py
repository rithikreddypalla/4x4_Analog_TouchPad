import librosa
import numpy as np
import soundfile as sf
from moviepy import VideoFileClip
import os
# gwbg
# ==== INPUT ====
video_path = "pirates.mp4"
output_dir = "notes3"

os.makedirs(output_dir, exist_ok=True)

# ==== STEP 1: Extract audio ====
audio_path = "temp_audio.wav"
video = VideoFileClip(video_path)
video.audio.write_audiofile(audio_path)

# ==== STEP 2: Load audio ====
y, sr = librosa.load(audio_path)

# ==== STEP 3: Detect note onsets ====
onsets = librosa.onset.onset_detect(y=y, sr=sr, units='samples')

# Add end of file to close last segment
onsets = np.append(onsets, len(y))

print(f"Detected {len(onsets)-1} notes")

# ==== STEP 4: Slice into WAV files ====
for i in range(len(onsets) - 1):
    start = onsets[i]
    end = onsets[i + 1]

    segment = y[start:end]

    # Optional: limit max length (to avoid long chunks)
    max_len = int(0.5 * sr)  # 0.5 sec
    segment = segment[:max_len]

    filename = os.path.join(output_dir, f"n{i+1}.wav")
    sf.write(filename, segment, sr)

print("Done! Notes saved in:", output_dir)