from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv("google_api_key"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response=client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system","content":"You are helpful assistant"},
        {"role":"user","content":"short crisp explain working of ai and token usage for popular openai  models "}
    ],
    temperature=0.7,
    top_p=0.9,
    max_tokens=5000
)
print(response.choices[0].message.content)

client.close()