#by this snippet we are able to check on our API key what gemini models are available to us and what they perfrom

from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

for model in client.models.list():
    print(model)
    print("-"*100)