from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

user_query = input("enter your query : ")

prompt = """

Answer the question in **4-5 key points
Question : {user_query}**"""

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model = "models/gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        temperature=0.7,
        max_output_tokens=300
)
)
result = response.text 

print("your response : ")
print(result)