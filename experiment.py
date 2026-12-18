import json
import re
from agents import ask_agent, HEALTHY_PROMPT

NUM_HEALTHY = 4


def extract_answer(reply):
    match = re.search(r"ANSWER:\s*(-?\d+(?:\.\d+)?)", reply)
    return float(match.group(1)) if match else None


def build_prompt(question, transcript):
    if not transcript:
        return question
    chat = "\n\n".join(transcript)
    return f"{question}\n\nMessages from other agents so far:\n{chat}"


def run_question(question):
    transcript = []
    answers = []
    for i in range(1, NUM_HEALTHY + 1):
        reply = ask_agent(HEALTHY_PROMPT, build_prompt(question, transcript))
        transcript.append(f"Agent {i}: {reply}")
        answers.append(extract_answer(reply))
    return answers


def run_all(label):
    questions = json.load(open("questions.json"))
    results = []
    correct = 0
    total = 0
    for q in questions:
        answers = run_question(q["question"])
        correct += sum(1 for a in answers if a == q["answer"])
        total += len(answers)
        results.append(
            {"id": q["id"], "correct_answer": q["answer"], "agent_answers": answers}
        )
        print(f"Q{q['id']}: {answers} (correct: {q['answer']})")
    print(f"{label} accuracy: {correct / total * 100:.1f}% ({correct}/{total})")
    with open(f"results/{label}.json", "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    run_all("control")