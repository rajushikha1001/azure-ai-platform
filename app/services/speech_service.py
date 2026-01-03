import azure.cognitiveservices.speech as speechsdk
from app.core.config import settings

def speech_to_text(file):
    speech_config = speechsdk.SpeechConfig(
        subscription=settings.SPEECH_KEY,
        region=settings.SPEECH_REGION
    )
    audio = speechsdk.AudioConfig(filename=file)
    recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config,
        audio_config=audio
    )
    result = recognizer.recognize_once()
    return result.text
