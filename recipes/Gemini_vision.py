import os,io
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image

load_dotenv()

with open('download.jpg', 'rb') as f:
    image_bytes = f.read()

with io.BytesIO(image_bytes) as imgStream:
    img = Image.open(imgStream)
    img.show()

client = genai.Client(api_key=os.getenv("google_api_key"))
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=[
      types.Part.from_bytes(
        data=image_bytes,
        mime_type='image/jpeg',
      ),
      'Caption this image.'
    ]
  )

print(response.text)
client.close()