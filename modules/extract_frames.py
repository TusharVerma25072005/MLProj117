import cv2

def extract_frames(video_path, frame_rate=1):
    
    vidcap = cv2.VideoCapture(video_path)
    fps = vidcap.get(cv2.CAP_PROP_FPS)
    interval = int(fps * frame_rate)

    frames = []
    count = 0
    while(True):
        success, frame = vidcap.read()
        if not success:
            break
        if count % interval == 0:
            frames.append(frame)
        count += 1
    vidcap.release()
    return frames
