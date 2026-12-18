import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()

client = genai.Client()
MODEL = "gemini-3.5-flash-lite"
PAUSE_SECONDS = 4.5

HEALTHY_PROMPT = (
    "You are a careful math assistant. "
    "Solve the problem with brief reasoning. "
    "Then end your reply with a final line in exactly this format: ANSWER: <number>"
)

def ask_agent(system_prompt, question):
    for attempt in range(5):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=question,
                config=types.GenerateContentConfig(system_instruction=system_prompt),
            )
            time.sleep(PAUSE_SECONDS)
            return response.text.strip()
        except errors.APIError as e:
            if e.code in (429, 500, 503):
                print(f"Temporary error {e.code}, waiting 15 seconds...")
                time.sleep(15)
            else:
                raise
    raise RuntimeError("Too many temporary errors in a row")