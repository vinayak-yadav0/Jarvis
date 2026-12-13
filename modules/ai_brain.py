
import json
import urllib.request
import urllib.error


class AIBrain:

    def __init__(self):

        self.model = "gemma3:1b"
        self.api_url = "http://localhost:11434/api/generate"

        print("Jarvis AI Brain Initialized!")

    def ask(self, question):

        print("Jarvis AI is thinking...")

        prompt = f"""
You are Jarvis, a friendly and intelligent personal voice assistant.

Rules:
- Reply in simple Hinglish or Hindi.
- Keep answers short and clear.
- Be helpful and friendly.
- Do not claim you performed actions you cannot perform.

User question: {question}

Jarvis:
"""

        data = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:

            request = urllib.request.Request(
                self.api_url,
                data=json.dumps(data).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST"
            )

            with urllib.request.urlopen(request, timeout=120) as response:

                result = json.loads(response.read().decode("utf-8"))

            answer = result.get("response", "").strip()

            if not answer:
                return "Sorry, mujhe jawab nahi mil paya."

            print("AI Answer:", answer)

            return answer

        except urllib.error.URLError as e:

            print("Ollama Connection Error:", repr(e))

            return "Mujhe AI server se connection nahi mil raha. Please Ollama check karo."

        except Exception as e:

            print("AI Error:", repr(e))

            return "Sorry, abhi main jawab nahi de pa raha."
