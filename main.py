import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import pyttsx3
import json
import datetime

# Initialize Vosk model and TTS engine
model = Model("Codingal\VoiceAssistant(Offline)\model")
recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
tts_engine = pyttsx3.init()

# Callback function to capture audio data
def audio_callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))
# function to process user input and respond
def process_query(query):
    query = query.lower()
    if "time" in query:
        now = datetime.datetime.now().strftime("%H:%M")
        response = f"The current time is {now}."
    elif "date" in query:
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        response = f"Today's date is {today}."
    else:
        response = "I didn't understand that. Please try again."
    return response
def speak(text):
    print("Assistant:", text)
    tts_engine.say(text)
    tts_engine.runAndWait()
# open the audio stream
with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',channels=1, callback=audio_callback):
    print("Listening... Say something (Ctrl+C to stop).")
    while True:
        data = audio_queue.get()

        if recognizer.AcceptWaveform(data):
            result = recognizer.Result()
            text = json.loads(result).get("text", "")
            if text:
                print("You:", text)
                response = process_query(text)
                speak(response)