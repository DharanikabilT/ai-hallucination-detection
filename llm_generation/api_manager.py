
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai


# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load .env from the project root
ENV_PATH = PROJECT_ROOT / ".env"
load_dotenv(dotenv_path=ENV_PATH)


class GeminiAPI:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")
        self.model = os.getenv("GEMINI_MODEL")

        if not api_key:
            raise ValueError(
                f"GEMINI_API_KEY is missing. Check: {ENV_PATH}"
            )

        if not self.model:
            raise ValueError(
                f"GEMINI_MODEL is missing. Check: {ENV_PATH}"
            )

        self.client = genai.Client(api_key=api_key)

    def generate_response(self, question):

        if not isinstance(question, str) or not question.strip():
            raise ValueError("Question cannot be empty.")

        response = self.client.models.generate_content(
            model=self.model,
            contents=question.strip()
        )

        answer = response.text

        if not answer:
            raise RuntimeError("Gemini returned an empty response.")

        return answer
