from google import genai
from dotenv import load_dotenv
import os

load_dotenv(".env")

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Say hello in simple English."
)

print(response.text)