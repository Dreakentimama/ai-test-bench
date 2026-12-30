# AI Test Bench
Score model answers against simple rules and compare models side by side.

```
cases.json + answers.json  ->  bench.py  ->  leaderboard and pass/fail matrix
```

## Run
    pip install -r requirements.txt
    streamlit run app.py

Tests: `python -m unittest discover -s tests -t .`

It runs offline on sample data. **The sample answers are made up**, not real model output.
To test a real model, paste its answers into a file shaped like `fixtures/answers.json` and upload it.

## Data contract
- Case: `{"id", "prompt", "check", "value"}`; checks: `exact`, `contains`, `not_contains`, `regex`
- Answers: `{"model name": {"case id": "answer text"}}`

## Limits / What this does NOT stop
- Text rules do not judge meaning: "not Tokyo" passes a `contains Tokyo` check.
- It does not call models; you collect the answers.
- A few cases say little about overall quality.
- It runs each answer once, so it misses answers that vary between runs.
