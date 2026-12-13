
import speech_recognition as sr
import pyttsx3


class VoiceEngine:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        print("Jarvis Voice Engine Initialized!")

    # Text to Speech
    def speak(self, text):

        print("Jarvis:", text)

        engine = None

        try:
            # Create a fresh speech engine for every message
            engine = pyttsx3.init("sapi5")

            engine.setProperty("rate", 150)
            engine.setProperty("volume", 1.0)

            engine.say(str(text))
            engine.runAndWait()

            print("Speech completed!")

        except Exception as e:
            print("TTS ERROR:", repr(e))

        finally:
            if engine is not None:
                try:
                    engine.stop()
                except Exception:
                    pass

    # Speech Recognition
    def listen(self):

        try:
            with sr.Microphone() as source:

                print("\nListening...")

                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.5
                )

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=5
                )

            print("Recognizing...")

            command = self.recognizer.recognize_google(audio)

            print("You:", command)

            return command.lower()

        except sr.WaitTimeoutError:
            print("No voice detected.")
            return ""

        except sr.UnknownValueError:
            print("Sorry, I couldn't understand.")
            return ""

        except sr.RequestError:
            print("Internet connection error.")
            return ""

        except Exception as e:
            print("Listening Error:", repr(e))
            return ""
