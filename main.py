from dotenv import load_dotenv
from google import genai

load_dotenv()


client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="What is 12 * 7? Answer with just the number.",
)

print(response.text)

if __name__ == "__main__":
    print("Hello from lemon-agents!")

