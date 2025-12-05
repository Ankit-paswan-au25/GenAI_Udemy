#from dotenv import load_dotenv
from openai import OpenAI

#load_dotenv()
client = OpenAI(
    api_key = "AIzaSyD6q-vNQz5OoJ0pbXFmh1i9avqA8w8u9rw",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model = "gemini-2.5-flash",
    messages = [{"role":"user","content":"hey there how are you"}]
)



print(response.choices[0].message.content)