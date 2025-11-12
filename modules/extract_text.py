import easyocr

reader = easyocr.Reader(['en'])

def extract_text_from_frames(frames):
    
    all_text = []
    for i, frame in enumerate(frames):
        result = reader.readtext(frame)
        text = " ".join([r[1] for r in result])
        if text.strip():
            all_text.append(text)
    return " ".join(all_text)