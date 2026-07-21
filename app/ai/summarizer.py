import json
from google import genai

from app.core.config import GEMINI_API_KEY
from app.ai.system_prompt import SYSTEM_PROMPT

client = genai.Client(api_key=GEMINI_API_KEY)

MODELS = [
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash",
]


async def summarize_messages(messages: list[dict]) -> list[dict]:
    if not messages:
        return []

    prompt = SYSTEM_PROMPT

    for message in messages:
        prompt += f"{message['author']}: {message['text']}\n"

    last_error = None

    for model in MODELS:
        try:
            print(f"Using model: {model}")

            response = client.models.generate_content(
                model=model,
                contents=prompt,
            )

            try:
                return json.loads(response.text)

            except json.JSONDecodeError:
                print(response.text)
                return []

        except Exception as e:
            print(f"{model} failed: {e}")
            last_error = e

    raise last_error