import speech_recognition as sr
import pyttsx3
import time
import google.generativeai as genai


genai.configure(api_key="AIzaSyCaYjLoYLq3LUOCAzqrddObY_7BYEaFF4A")

model = genai.GenerativeModel("gemini-2.5-flash")
recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


def ask_gemini(prompt):
    try:
        response = model.generate_content(
            f"You are JARVIS, an AI assistant. Answer politely.\nUser: {prompt}"
        )
        return response.text
    except Exception as e:
        return "I'm having trouble connecting to the server."



if __name__ == "__main__":
    speak("Initializing Jarvis.")
    print("Say 'Jarvis' to activate.")

    while True:
        try:
            with sr.Microphone(device_index=1) as source:
                recognizer.listen(source)
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=5)

            wake_word = recognizer.recognize_google(audio).lower()
            print("Heard:", wake_word)

            
            if "jarvis" in wake_word:
                time.sleep(1)
                engine.say("Yes, I'm listening...")


                with sr.Microphone(device_index=1) as source:
                    recognizer.listen(source)
                    print("Speak your question...")
                    audio = recognizer.listen(source, timeout=6)

                user_text = recognizer.recognize_google(audio).lower()
                print("You:", user_text)

                # Gemini Reply
                gemini_response = ask_gemini(user_text)
                engine.say(gemini_response)
                engine.runAndWait()
                
        except Exception as e:
            print("Error:", e)
