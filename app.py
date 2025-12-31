# This is my small project on recogniting jarvis of text 
# This is using by python

import speech_recognition as sr  # sr is for identify the text speach
import webbrowser
import pyttsx3    
# pyttsx3 is a tools which support to execute the identify speach

# pip install pockets phoenix

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
def processCommand(c):
      if "open google" in c.lower():
          webbrowser.open("https://google.com")
      elif "open instagram" in c.lower():
          webbrowser.open("https://instagram.com")
      elif "open lindlen" in c.lower():
          webbrowser.open("https://lindlen.com")
      elif "open facebook" in c.lower():
          webbrowser.open("https://facebook.com")
          
if __name__ == "__main__":
    speak(" initializing Jarvis------")
    while True:
        # listen for the wake word "Jarvis"
        # obtain audio from the microphones 
                
                
        # recognize speech using sphinx 
        print("recognizing...")
        try:
            r = sr.Recognizer()
            with sr.Microphone() as source:
                print("Listening.....!")
                audio = r.listen(source,timeout=10 , phrase_time_limit=1)
            word= r.recognize_google(audio)
            if(word.lower()=="jarvis"):
                speak("ya")
            
            # listen for command 
            with sr.Microphone() as source:
                print("jarvis active..")
                audio = r.listen(source)
                command = r.recognize_google(audio)
                
                processCommand(command)
        except Exception as e:   
            print(" Error ; {0}".format(e))                           