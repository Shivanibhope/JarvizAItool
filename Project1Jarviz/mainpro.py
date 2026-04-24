import speech_recognition  as sr
import webbrowser
import pyttsx3
import music
import time # Import time for a small pause if needed
# pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init() 



def speak(text):
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.3)


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = music.music[song]
        webbrowser.open(link)




if __name__ == "__main__":
    speak("Initializing App....")
    print("Jarvis is ready. Waiting for wake word.")
    while True:
        # Listen for the wake word "Jenny"
        # obtain audio from the microphone
        print("recognizing...")
        try:
            with sr.Microphone(device_index=1) as source:
                print("Listening...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
                word = recognizer.recognize_google(audio).lower()
                print("Heard:", word)
                #word = recognizer.recognize_google(audio).lower()
         

                #if "hello" in word or "hi" in word:
                if "Jarviz":
                    time.sleep(1)
                    engine.say("Hello! How can I help you?")
                    
                    time.sleep(3)
                    #Listen for command
                    with sr.Microphone() as source:
                        print("Jarvis Active...Listening for command...")
                        audio = recognizer.listen(source , timeout=5)
                        command = recognizer.recognize_google(audio)
                    processCommand(command)
        except Exception as e:
            print("Error; {0}".format(e))