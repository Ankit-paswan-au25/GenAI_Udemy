from google import genai

client = genai.Client(
    api_key = "AIzaSyD6q-vNQz5OoJ0pbXFmh1i9avqA8w8u9rw"
)


response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents ="hi how are you"
)

print(response.text)