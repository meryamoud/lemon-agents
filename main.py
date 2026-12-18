from dotenv import load_dotenv

load_dotenv()

import json
from agents import ask_agent, HEALTHY_PROMPT

questions = json.load(open("questions.json"))
q = questions[0]

answer = ask_agent(HEALTHY_PROMPT, q["question"])

print("Question:", q["question"])
print("Agent answered:", answer)
print("Correct answer:", q["answer"])
