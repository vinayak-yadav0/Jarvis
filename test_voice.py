import pyttsx3

engine = pyttsx3.init("sapi5")

engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

print("Voice test started...")

engine.say("Hello! I am Jarvis. Can you hear me?")
engine.runAndWait()

print("Voice test completed.")