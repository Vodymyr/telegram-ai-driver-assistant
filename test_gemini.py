from google import genai
from app.core.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents="Ответь одним словом: Привет",
)

print(response.text)