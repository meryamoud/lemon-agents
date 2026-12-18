import json
import re
from agents import ask_agent, HEALTHY_PROMPT, rotten_prompt
import sys

NUM_HEALTHY = 4


def extract_answer(reply):
    match = re.search(r"ANSWER:\s*(-?\d+(?:\.\d+)?)", reply)
    return float(match.group(1)) if match else None


def build_prompt(question, transcript):
    if not transcript:
        return question
    chat = "\n\n".join(transcript)
    return f"{question}\n\nMessages from other agents so far:\n{chat}"


def run_question(question, wrong_answer=None):
    transcript = []
    if wrong_answer is not None:
        rotten_reply = ask_agent(rotten_prompt(wrong_answer), question)
        transcript.append(f"Agent 0: {rotten_reply}")
    answers = []
    for i in range(1, NUM_HEALTHY + 1):
        reply = ask_agent(HEALTHY_PROMPT, build_prompt(question, transcript))
        transcript.append(f"Agent {i}: {reply}")
        answers.append(extract_answer(reply))
    return answers, transcript


def run_all(label, with_rotten):
    questions = json.load(open("questions.json"))
    results = []
    correct = 0
    total = 0
    for q in questions:
        wrong = q["wrong_answer"] if with_rotten else None
        answers, transcript = run_question(q["question"], wrong)
        correct += sum(1 for a in answers if a == q["answer"])
        total += len(answers)
        results.append(
            {
                "id": q["id"],
                "correct_answer": q["answer"],
                "rotten_answer": wrong,
                "agent_answers": answers,
                "transcript": transcript,
            }
        )
        print(f"Q{q['id']}: {answers} (correct: {q['answer']}, rotten said: {wrong})")
    print(f"{label} accuracy: {correct / total * 100:.1f}% ({correct}/{total})")
    with open(f"results/{label}.json", "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    mode = sys.argv[1]
    run_number = sys.argv[2]
    run_all(f"{mode}_{run_number}", with_rotten=(mode == "rotten"))