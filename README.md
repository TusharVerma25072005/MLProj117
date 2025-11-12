# ML Video & Audio Analysis Project

A multi-modal machine learning project that analyzes video content through both audio transcription and optical character recognition (OCR), with text classification capabilities.

## Project Overview

This project provides two main pipelines for video analysis:

1. **Audio Pipeline** (`model_audio.py`): Extracts audio from video, transcribes it, and classifies the text content
2. **Video-Text Pipeline** (`model_video_text.py`): Extracts frames from video, recognizes text via OCR, and classifies the content

Both pipelines classify text into categories: **sexual, education, funny, violence**

## Prerequisites

- **Python 3.7+**
- **FFmpeg** (for audio extraction)
- GPU support (optional but recommended for faster processing)

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install packages individually:

```bash
pip install torch torchvision torchaudio
pip install opencv-python
pip install openai-whisper
pip install easyocr
pip install transformers
pip install huggingface-hub
```

### 2. Install FFmpeg

FFmpeg is required for audio extraction from videos.

#### On Windows:
```bash
# Using Chocolatey
choco install ffmpeg

# Or download from: https://ffmpeg.org/download.html
# And add to PATH
```

#### On macOS:
```bash
brew install ffmpeg
```

#### On Linux (Ubuntu/Debian):
```bash
sudo apt-get install ffmpeg
```

**Verify installation:**
```bash
ffmpeg -version
```

### 3. Download Model Weights (On First Run)

The following models will be automatically downloaded on first use:
- **Whisper (base model)** - ~140 MB for audio transcription
- **EasyOCR** - English model for text recognition
- **DeBERTa-v3** - For zero-shot text classification

Ensure you have **5+ GB of free disk space** for model weights.

## Project Structure

```
MLProject/
├── model_audio.py              # Audio analysis pipeline
├── model_video_text.py         # Video-text (OCR) analysis pipeline
├── modules/
│   ├── extract_audio.py        # Extract audio from video using FFmpeg
│   ├── transcribe_audio.py     # Convert audio to text using Whisper
│   ├── extract_frames.py       # Extract frames from video
│   ├── extract_text.py         # Extract text from frames using OCR
│   └── classify_text.py        # Classify text into categories
└── videos/
    └── input_video.mp4         # Place your input video here
```

## Usage

### Audio Pipeline
Extract audio from video, transcribe it, and classify:

```bash
python model_audio.py
```

**Workflow:**
1. Extracts audio from `./videos/input_video.mp4`
2. Transcribes audio using OpenAI Whisper
3. Classifies transcribed text
4. Displays classification results
5. Cleans up temporary audio file

### Video-Text Pipeline
Extract frames, recognize text via OCR, and classify:

```bash
python model_video_text.py
```

**Workflow:**
1. Extracts frames from `./videos/input_video.mp4` (default 1 frame per second)
2. Recognizes text from frames using EasyOCR
3. Classifies extracted text
4. Displays classification results

**Optional Parameters:**
```python
analyze_video(video_path="./videos/your_video.mp4", frame_rate=2)  # 2 frames per second
```

## Dependencies Overview

| Package | Version | Purpose |
|---------|---------|---------|
| **torch** | Latest | Deep learning framework |
| **torchvision** | Latest | Computer vision utilities |
| **opencv-python** | Latest | Video/image processing |
| **openai-whisper** | Latest | Audio transcription |
| **easyocr** | Latest | Optical character recognition |
| **transformers** | Latest | NLP and classification models |
| **huggingface-hub** | Latest | Model downloading and caching |

## Configuration

### Text Classification Categories

The default classification categories are defined in `modules/classify_text.py`:

```python
categories = ["sexual", "education", "funny", "violence"]
```

To modify categories, edit the `categories` list in `classify_text.py`.

### Whisper Language

By default, Whisper auto-detects language. To specify a language:

```python
text = transcribe_audio(audio_path, language="en")  # English
```

Supported languages: English, Spanish, French, German, Chinese, Japanese, etc.

## Output

Both pipelines print classification results in the format:

```
sexual     : 0.123
education  : 0.456
funny      : 0.234
violence   : 0.187
```

Scores represent confidence levels (higher = stronger match).

## Performance Tips

1. **Use GPU**: Install `torch` with CUDA support for faster processing
   ```bash
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
   ```

2. **Adjust Frame Rate**: Extract fewer frames for faster processing
   ```python
   analyze_video(frame_rate=3)  # Every 3 seconds instead of every 1 second
   ```

3. **Batch Processing**: Process multiple videos in a loop

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `FileNotFoundError: ffmpeg not found` | Install FFmpeg and add to system PATH |
| `OutOfMemoryError` | Use GPU, reduce batch size, or process shorter videos |
| `Model download fails` | Check internet connection, ensure 5+ GB free space |
| `No module named 'whisper'` | Run `pip install openai-whisper` |
| `EasyOCR initialization slow` | First run downloads language models; subsequent runs are faster |

## System Requirements

- **Minimum**: 4 GB RAM, 5 GB storage
- **Recommended**: 8+ GB RAM, GPU with 4+ GB VRAM, 10 GB storage

## Hardware Acceleration

To enable GPU support for faster processing:

### NVIDIA GPU (CUDA)
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Apple Silicon (Metal)
```bash
pip install torch torchvision torchaudio
```

## License

This project is provided as-is for educational and research purposes.

## Notes

- Temporary audio files are automatically cleaned up after processing
- First-time model downloads may take several minutes
- Very long videos may require significant processing time
- Ensure input video format is supported by FFmpeg (MP4, AVI, MOV, MKV, etc.)
