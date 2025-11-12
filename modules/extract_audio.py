import subprocess
import os

def extract_audio(input_video_path, output_audio_path = "output_audio.wav"):
    
    os.makedirs(os.path.dirname(output_audio_path) or ".", exist_ok=True)
    command = [
        "ffmpeg",
        "-i", input_video_path,
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "2",
        output_audio_path,
        "-y"
    ]
    subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    
    return output_audio_path

