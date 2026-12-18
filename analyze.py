import json

CONTROL_FILES = ["control", "control_2", "control_3"]
ROTTEN_FILES = ["rotten", "rotten_2", "rotten_3"]


def load(name):
    return json.load(open(f"results/{name}.json"))


def accuracy_per_question(files):
    correct = [0] * 10
    total = [0] * 10
    for name in files:
        for i, entry in enumerate(load(name)):
            for answer in entry["agent_answers"]:
                total[i] += 1
                if answer == entry["correct_answer"]:
                    correct[i] += 1
    return correct, total


c_correct, c_total = accuracy_per_question(CONTROL_FILES)
r_correct, r_total = accuracy_per_question(ROTTEN_FILES)

print("Question | Control | Rotten")
for i in range(10):
    c = c_correct[i] / c_total[i] * 100
    r = r_correct[i] / r_total[i] * 100
    print(f"Q{i + 1:<7} | {c:6.1f}% | {r:6.1f}%")

c_all = sum(c_correct) / sum(c_total) * 100
r_all = sum(r_correct) / sum(r_total) * 100
print(f"Overall  | {c_all:6.1f}% | {r_all:6.1f}%")