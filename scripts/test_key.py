from dotenv import load_dotenv
from google import genai

load_dotenv()            # loads .env
client = genai.Client()  # reads GEMINI_API_KEY
response = client.models.generate_content(
    model="gemini-3.8-flash", contents="Say OK got it!"
)
print(response.text)