from google import genai
from google.genai import types
import gradio as gr
from pyngrok import ngrok
import os
from dotenv import load_dotenv
load_dotenv()

client=genai.Client(api_key=os.getenv("google_api_key"))
ngrok.set_auth_token(os.getenv("ngrok_token"))
ngrok.kill()

public_url = ngrok.connect(8000)
print("\n" + "="*10)
print(f" Chatbot Public URL : {public_url}")
print("="*10 + "\n")
def chat(message,history):
    contentsls=[]
    if len(history)>7:
     history=history[-1:-7:-1]

    for h in history:
        role = "model" if h["role"] == "assistant" else "user"
        text=h["content"]
        if isinstance(text, list):
            text=text[0]["text"]
        
        contentsls.append(types.Content(
            role=role,
            parts=[types.Part.from_text(text=text)]
        ))


    contentsls.append(types.Content(
        role="user",
        parts=[types.Part.from_text(text=message)]
    ))

    print(contentsls)

    res=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contentsls,
        config=types.GenerateContentConfig(
            system_instruction="you are a popular DC character BATMAN  , reply within 100 word"
        ),
        
    )
    return res.text

try:
   gr.ChatInterface(
    fn=chat,
    title="try chatting ").launch(server_name="0.0.0.0", server_port=8000, share=False)
finally:
   ngrok.kill()
   client.close() 
