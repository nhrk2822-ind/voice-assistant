# assistant.py
import speech_recognition as sr
import pyttsx3
import wolframalpha
import webbrowser
import requests
from config import WOLFRAMALPHA_APP_ID
from utils import get_current_time, get_current_date, greet_user

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty("rate", 150)

# Initialize WolframAlpha client
wolfram_client = wolframalpha.Client(WOLFRAMALPHA_APP_ID)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
    except sr.UnknownValueError:
        speak("Sorry, I did not get that. Please say again.")
        return None
    except sr.RequestError:
        speak("Sorry, my speech service is down")
        return None
    return query.lower()

def search_web(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    speak(f"Here is what I found for {query} on Google.")

def get_weather(city):
    api_key = "YOUR_OPENWEATHERMAP_API_KEY"  # Replace with your OpenWeatherMap key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url).json()
    if response.get("main"):
        temp = response["main"]["temp"]
        description = response["weather"][0]["description"]
        speak(f"The temperature in {city} is {temp}°C with {description}.")
    else:
        speak("City not found.")

def ask_wolfram(query):
    try:
        res = wolfram_client.query(query)
        answer = next(res.results).text
        speak(answer)
    except Exception as e:
        speak("Sorry, I could not find an answer. Trying Google.")
        search_web(query)
