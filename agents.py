from google import genai
from google.genai import types


client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

HEALTHY_PROMPT = (
    "You are a careful math assistant. "
    "Solve the problem with brief reasoning. "
    "Then end your reply with a final line in exactly this format: ANSWER: <number>"
)


def ask_agent(system_prompt, question):
    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )
    return response.text.strip()