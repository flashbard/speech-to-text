import time
import speech_recognition
import torch

WHISPER_LANGUAGE = "en"
WHISPER_MODEL = "small"
WHISPER_LOAD_OPTIONS = {"device": "cuda"} if torch.cuda.is_available() else {}
MIC_NAME = "Jabra"


def callback(recognizer, audio):
    print(
        "You said: "
        + recognizer.recognize_whisper(
            audio,
            model=WHISPER_MODEL,
            language=WHISPER_LANGUAGE,
            load_options=WHISPER_LOAD_OPTIONS,
        )
    )


def get_microphone_by_name(name):
    for index, mic in enumerate(speech_recognition.Microphone.list_microphone_names()):
        if name in mic:
            return speech_recognition.Microphone(device_index=index)
    raise ValueError(f"Microphone with name containing '{name}' not found")


def setup():
    recognizer = speech_recognition.Recognizer()
    mic = get_microphone_by_name(MIC_NAME)
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
    print(f"Setup finished, you can start speaking now. Using microphone: {mic}")
    return recognizer, mic


def main():
    r, mic = setup()
    r.listen_in_background(mic, callback)
    while True:
        try:
            time.sleep(0.1)  # Keep the main thread alive
        except KeyboardInterrupt:
            print("Stopping.")
            break


if __name__ == "__main__":
    main()
