import speech_recognition as sr
import pyttsx3


r = sr.Recognizer()

def text_to_audio(text):
    engine = pyttsx3.init()
    engine.say(text)  
    engine.runAndWait()

def record_text():
    print("Speak now...")

    with sr.Microphone() as source:

        r.adjust_for_ambient_noise(source, duration=0.1) 
        try:
            audio = r.listen(source, timeout=5)
            text = r.recognize_google(audio)
            return text
        except sr.WaitTimeoutError:
            print("No speech detected within timeout period.")
        except sr.RequestError as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))
        except sr.UnknownValueError:
            print("Speech Recognition could not understand audio. Please try again.")




def record_text_hindi():
    print("Speak now...")

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.2)
        try:
            audio = r.listen(source, timeout=5)
            text = r.recognize_google(audio, language='hi-IN')
            return text
        except sr.WaitTimeoutError:
            print("No speech detected within timeout period.")
        except sr.RequestError as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))
        except sr.UnknownValueError:
            print("Speech Recognition could not understand audio. Please try again.")
    
    return None



import speech_recognition as sr

def record_text_bengali():
    r = sr.Recognizer()
    print("Speak now...")

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.2)
        try:
            audio = r.listen(source, timeout=5)
            text = r.recognize_google(audio, language='bn-IN')
            return text
        except sr.WaitTimeoutError:
            print("No speech detected within timeout period.")
        except sr.RequestError as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))
        except sr.UnknownValueError:
            print("Speech Recognition could not understand audio. Please try again.")
    
    return None



if __name__ == "__main__":
    print("Choose language:")
    print("1. English")
    print("2. Hindi")
    print("3. Bengali")
    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        text = record_text()
    elif choice == "2":
        text = record_text_hindi()
    elif choice == "3":
        text = record_text_bengali()
    else:
        print("Invalid choice")
        text = None

    if text:
        print("You said:", text)
        text_to_audio("You said " + text)
