# Speech-to-Text Transcription

Real-time speech-to-text using SpeechRecognition and OpenAI's Whisper with GPU acceleration (CUDA).

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

If you don't have an CUDA supported Nvidia graphics card, you can skip the relevant packages. Your CPU will be used instead.


### 2. Configure

Edit `main.py`:

```python
WHISPER_LANGUAGE = "en"    # Language code
WHISPER_MODEL = "small"    # tiny, base, small, medium, large
MIC_NAME = "Jabra"         # Microphone name substring
```

To find your microphone:
```bash
python -c "import speech_recognition; print(speech_recognition.Microphone.list_microphone_names())"
```

## Run

```bash
python main.py
```

Stop with **Ctrl+C**.

## How It Works

Listens in the background and transcribes each detected speech phrase using Whisper on GPU (falls back to CPU if needed).
Code adapted based on [this example](https://github.com/Uberi/speech_recognition/blob/master/examples/microphone_recognition.py) from SpeechRecognition libary.
