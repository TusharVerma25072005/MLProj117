import os
from modules.extract_audio import extract_audio
from modules.transcribe_audio import transcribe_audio
from modules.classify_text import classify_text

VIDEO_PATH = "./videos/input_video.mp4"


def analyze_video():
    
    audio_path = extract_audio(VIDEO_PATH, "temp_audio.wav")
    
    text = transcribe_audio(audio_path)
    
    result = classify_text(text)
    
    for label, score in zip(result["labels"], result["scores"]):
        print(f"{label:<10} : {score:.3f}")
    
    if os.path.exists(audio_path):
        os.remove(audio_path)
    
    return result

if __name__ == "__main__":
    analyze_video()