# import os
# from dotenv import load_dotenv
# import google.generativeai as genai

# # Load .env variables
# load_dotenv()
# GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

# if not GEMINI_API_KEY:
#     raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

# # Configure Gemini
# genai.configure(api_key=GEMINI_API_KEY)

# # Choose a model
# model = genai.models.get("gemini-pro")  # or "gemini-1" for smaller model

# def generate_text(prompt):
#     """Generate text using Gemini API"""
#     try:
#         response = model.generate_text(prompt)
#         return response.text
#     except Exception as e:
#         print("Error:", e)
#         return None

# if __name__ == "__main__":
#     user_prompt = input("Enter your prompt: ")
#     result = generate_text(user_prompt)
#     print("\nGenerated Response:\n", result)



from google import genai
from google.genai import types , Tool
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

# user_prompt = input("enter your prompt : ")

def get_weather(city:str):
    return f"the weather in the {city} is sunny"

user_query = input("enter your query : ")

image_path = input("enter image path : ")

with open(image_path , "rb") as image_file:
    image_bytes = image_file.read()
    
    
image_input = types.Part.from_bytes(data=image_bytes , mime_type="image/jpeg" )
text_input = types.Part.from_text(text=user_query)

content = [
    types.Content(role="user", parts=[image_input, text_input])
]

prompt = f"""
Explain the image in at leat **4-5 key points
Question : {content}**"""



# prompt = f"""
# Explain the following question clearly in **3-5 bullet points** ,
# do not answer in less than 50 words,
# Question : {user_query}"""

response = client.models.generate_content(
    model = "models/gemini-2.5-flash",
    contents = prompt,
    config = {
        # "max_output_tokens" : 1000,
        "temperature" : 0.1
    },
    # tools=[get_weather]
)

print(response.text)


