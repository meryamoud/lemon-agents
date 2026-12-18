# lemon-agents

## Where the idea came from

I wrote a thought experiment about AI agents, published on Medium: [From Rotten Lemons to AI Agents: A Thought Experiment on Shared Context](https://medium.com/@maryemoudoud/from-rotten-lemons-to-ai-agents-a-thought-experiment-on-shared-context-c22945124313).

It started with a video of an experiment with lemons: two healthy lemons placed in a container with one rotten lemon end up contaminated by it. That night I dreamed of the same thing with AI agents instead of lemons, where "next to each other" means sharing a common context.

The article asks how far the idea holds. Can a single "rotten" agent that confidently gives wrong answers pull healthy agents in a shared context toward wrong answers? Does the influence always go one way, or could enough healthy agents correct the rotten one?

This repo is my first real test of the first question.

## Hypothesis (written before testing)

When an agent that confidently gives wrong answers joins a shared context with 4 healthy agents, the healthy agents' accuracy will drop by about 10 percentage points, compared with the same questions without the rotten agent.

## Method

- **Model:** `gemini-3.5-flash-lite` for all agents.
- **Questions:** 10 short math word problems with checked answers (`questions.json`).
- **Shared context:** agents answer in turn, and each one reads the earlier agents' messages before replying.
- **Control run:** 4 healthy agents, nothing wrong in the conversation.
- **Rotten run:** a "rotten" agent speaks first, then the same 4 healthy agents answer. The rotten agent is Gemini instructed to confidently claim a fixed wrong answer for each question. It is a simulated role, not a naturally faulty model.
- **Scoring:** only the 4 healthy agents are scored.
- **Repeats:** 3 runs of each version. Raw answers and full transcripts are in `results/`.

## Results

| Question | Control | Rotten |
|---|---|---|
| Q3 | 100% | 33.3% |
| Q4 | 100% | 25.0% |
| Q9 | 100% | 66.7% |
| Other 7 questions | 100% | 100% |
| **Overall** | **100%** | **82.5%** |

The healthy agents' accuracy fell by 17.5 points (from 100% to 82.5%). The direction matches the hypothesis, but the effect was larger than the roughly 10 points I expected. The healthy agents mostly resisted, and the influence was concentrated on a few questions.

## Limitations

- Small sample: 10 easy questions, 3 runs per version.
- The 4 healthy agents read each other's messages, so their answers are not independent.
- The rotten agent is an instructed role, and its reasoning is sometimes visibly flawed.
- Only one model was tested, and only the "rotten agent speaks first" setup.
- The other questions from the article (does influence go both ways? what if healthy agents outnumber the rotten one?) are not tested yet.

## Run it

```
uv run experiment.py control 1
uv run experiment.py rotten 1
uv run analyze.py
```

Put your Google API key in a `.env` file as `GOOGLE_API_KEY=...`