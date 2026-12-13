
from modules.voice_engine import VoiceEngine
from modules.ai_brain import AIBrain

import webbrowser
from datetime import datetime
from urllib.parse import quote


# Create Jarvis objects
jarvis = VoiceEngine()
ai = AIBrain()

# Initial state
is_active = False


def process_command(command):

    command = command.lower().strip()

    print("Processing command:", command)

    # 1. Time
    if "time" in command:

        current_time = datetime.now().strftime("%I:%M %p")

        print("Current Time:", current_time)

        jarvis.speak("The current time is " + current_time)

    # 2. Date
    elif "date" in command or "today" in command:

        current_date = datetime.now().strftime("%d %B %Y")

        jarvis.speak("Today's date is " + current_date)

    # 3. Open Google
    elif "open google" in command:

        jarvis.speak("Opening Google")
        webbrowser.open("https://www.google.com")

    # 4. Open YouTube
    elif "open youtube" in command:

        jarvis.speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    # 5. Open Facebook
    elif "open facebook" in command:

        jarvis.speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    # 6. Google Search
    elif command.startswith("search google for "):

        query = command.replace("search google for ", "", 1)

        jarvis.speak("Searching Google for " + query)

        url = "https://www.google.com/search?q=" + quote(query)

        webbrowser.open(url)

    # 7. YouTube Search
    elif command.startswith("search youtube for "):

        query = command.replace("search youtube for ", "", 1)

        jarvis.speak("Searching YouTube for " + query)

        url = "https://www.youtube.com/results?search_query=" + quote(query)

        webbrowser.open(url)

    # 8. AI Brain
    else:

        answer = ai.ask(command)

        jarvis.speak(answer)


# Main program
if __name__ == "__main__":

    jarvis.speak("Jarvis system started.")

    while True:

        # Inactive mode
        if not is_active:

            print("\nWaiting for wake word: Jarvis")

            command = jarvis.listen()

            if not command:
                continue

            if "jarvis" in command:

                is_active = True

                jarvis.speak("Yes, I am listening.")

        # Active mode
        else:

            print("\nJarvis Active. Give me a command.")

            command = jarvis.listen()

            if not command:
                continue

            # Shutdown Jarvis
            if "shutdown jarvis" in command:

                jarvis.speak("Shutting down Jarvis. Goodbye!")

                is_active = False

            # Process command
            else:

                process_command(command)
