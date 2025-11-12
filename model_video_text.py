
from modules.extract_frames import extract_frames
from modules.extract_text import extract_text_from_frames
from modules.classify_text import classify_text

VIDEO_PATH = "./videos/input_video.mp4"

def analyze_video(video_path=VIDEO_PATH, frame_rate=1):

    frames = extract_frames(video_path, frame_rate)
    
    text = extract_text_from_frames(frames)
    
    result = classify_text(text)
    
    for label, score in zip(result["labels"], result["scores"]):
        print(f"{label:<10} : {score:.3f}")
    
    return result

if __name__ == "__main__":
    analyze_video()