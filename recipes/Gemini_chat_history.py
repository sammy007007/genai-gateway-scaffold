from google import genai
import os
from dotenv import load_dotenv
load_dotenv()


client = genai.Client(api_key=os.getenv("google_api_key"))

res = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[
        {
            "role": "model",
            "parts": [{"text": "You are a concise assistant that answers briefly."}]
        },
        {
            "role": "user",
            "parts": [{"text": "Explain how AI works in a few words"}]
        }
    ]
)

print(res.text)
client.close()

