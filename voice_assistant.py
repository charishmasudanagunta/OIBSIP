
import os
import sys
import datetime
import webbrowser
import urllib.parse
import shutil

# Project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Fix pywin32 paths
sys.path.insert(0, os.path.join(project_folder, "win32", "lib"))
sys.path.insert(0, os.path.join(project_folder, "win32"))

dll_directory = os.add_dll_directory(
    os.path.join(project_folder, "pywin32_system32")
)

import speech_recognition as sr
import pyttsx3

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)


# Speak function
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# Listen function
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening... Please speak.")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower().strip()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        speak("Internet connection problem.")
        return ""


# Website list
websites = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "facebook": "https://www.facebook.com",
    "instagram": "https://www.instagram.com",
    "whatsapp": "https://web.whatsapp.com",
    "gmail": "https://mail.google.com",
    "chatgpt": "https://chatgpt.com",
    "github": "https://github.com",
    "linkedin": "https://www.linkedin.com",
    "amazon": "https://www.amazon.in",
    "flipkart": "https://www.flipkart.com",
    "maps": "https://maps.google.com",
    "python": "https://www.python.org"
}


# Find Windows applications
def open_application(app_name):

    if app_name == "notepad":
        os.startfile("notepad.exe")
        return True

    elif app_name == "calculator":
        os.startfile("calc.exe")
        return True

    elif app_name == "chrome":
        chrome_paths = [
            os.path.join(os.environ.get("PROGRAMFILES", ""),
                         "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(os.environ.get("PROGRAMFILES(X86)", ""),
                         "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""),
                         "Google", "Chrome", "Application", "chrome.exe")
        ]

        for path in chrome_paths:
            if os.path.isfile(path):
                os.startfile(path)
                return True

        if shutil.which("chrome"):
            os.startfile(shutil.which("chrome"))
            return True

    elif app_name == "vs code":
        code_path = shutil.which("code")

        if code_path:
            os.startfile(code_path)
            return True

        vscode_paths = [
            os.path.join(os.environ.get("LOCALAPPDATA", ""),
                         "Programs", "Microsoft VS Code", "Code.exe"),
            os.path.join(os.environ.get("PROGRAMFILES", ""),
                         "Microsoft VS Code", "Code.exe")
        ]

        for path in vscode_paths:
            if os.path.isfile(path):
                os.startfile(path)
                return True

    return False


# Main assistant
def run_assistant():

    speak("Welcome to your smart computer voice assistant.")
    speak("Tell me what you want to do.")

    while True:

        command = listen()

        if not command:
            continue

        # Exit assistant
        if any(word in command.split() for word in
               ["exit", "stop", "bye", "goodbye"]):

            speak("Goodbye! Have a nice day.")
            break

        # Open website or application
        elif command.startswith("open "):

            item = command.replace("open ", "", 1).strip()

            # Check websites
            if item in websites:
                speak("Opening " + item)
                webbrowser.open(websites[item])

            # Check Windows applications
            elif item in ["notepad", "calculator", "chrome",
                          "vs code", "visual studio code"]:

                if item == "visual studio code":
                    item = "vs code"

                if open_application(item):
                    speak("Opening " + item)
                else:
                    speak(item + " is not installed or could not be found.")

            # Search unknown items
            else:
                speak("Searching for " + item)
                url = "https://www.google.com/search?q=" + urllib.parse.quote(item)
                webbrowser.open(url)

        # Google search
        elif command.startswith("search "):

            query = command.replace("search ", "", 1).strip()

            speak("Searching for " + query)

            url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
            webbrowser.open(url)

        # Current time
        elif "time" in command:

            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak("The current time is " + current_time)

        # Current date
        elif "date" in command:

            current_date = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + current_date)

        # Greetings
        elif command in ["hi", "hello", "hey"]:

            speak("Hello! How can I help you?")

        # How are you
        elif "how are you" in command:

            speak("I am fine. Thank you for asking.")

        # Help
        elif "how can you help me" in command:

            speak("I can open websites, applications, search Google, and tell you the time and date.")

        # Python information
        elif "python" in command and (
            "language" in command or "type" in command
        ):

            speak("Python is a high-level, interpreted programming language.")

        # Thank you
        elif "thank you" in command or "thanks" in command:

            speak("You are welcome!")

        else:
            speak("Sorry, I do not know that command yet.")


try:
    run_assistant()

except KeyboardInterrupt:
    speak("Assistant stopped.")

finally:
    input("\nPress Enter to close the assistant...")
