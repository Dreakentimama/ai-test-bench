# AI Test Bench

**Find out which AI model answers your questions best.**

A model can sound confident and still be wrong. This tool marks each answer against a rule you write, so you can compare models fairly.

![AI Test Bench screenshot](screenshot.png)

The **leaderboard** shows each model's score. The **table** shows which questions each one passed. The answers shown are **made-up samples**, not real model output.

## How it works

```
test cases + model answers  ->  bench.py marks them  ->  scores and a pass/fail table
```

## Run it

You need Python 3 and Git.

```bash
git clone https://github.com/Dreakentimama/ai-test-bench.git
cd ai-test-bench
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens at http://localhost:8501. No API key is needed.

## Try this

1. Pick a case at the bottom of the page to see both answers and the rule.
2. Copy `fixtures/answers.json`, put real answers from a model in it, and upload it in the sidebar.
3. Break it: answer `The capital is not Tokyo`. It still passes.

## What is in the folder

| File | What it does |
|---|---|
| `bench.py` | Marks the answers |
| `app.py` | The web page |
| `fixtures/` | Sample questions and answers |

## Data format

- Case: `{"id", "prompt", "check", "value"}`, where `check` is `exact`, `contains`, `not_contains` or `regex`
- Answers: `{"model name": {"case id": "answer text"}}`

## Run the tests

```bash
python -m unittest discover -s tests -t .
```

## Limits / What this does NOT stop

- Text rules do not understand meaning.
- It does not call models. You collect the answers.
- A few questions say little about overall quality.
- Each answer is marked once, so changes between runs are missed.
