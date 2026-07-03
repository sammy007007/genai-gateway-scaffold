from google import genai
from google.genai import types
import os
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(api_key=os.getenv("google_api_key"))

res = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="How does AI work? in few lines",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=1024),
        # max_output_tokens=500,
        temperature=1.5,
        top_p=0.95,
        system_instruction="you are a comedian, reply within 100 word"
        
    ),
)

print(res.text)
client.close()

