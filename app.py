import json
from pathlib import Path
import streamlit as st
from bench import leaderboard, run

FIXTURES = Path(__file__).parent / "fixtures"
st.set_page_config(page_title="AI Test Bench", layout="wide")
st.title("AI Test Bench")

def load(label, name):
    upload = st.sidebar.file_uploader(label, type="json")
    return json.load(upload) if upload else json.loads((FIXTURES / name).read_text())

cases = load("Test cases", "cases.json")
answers = load("Model answers", "answers.json")
results = run(cases, answers)

st.subheader("Leaderboard")
for column, (model, passed, total) in zip(st.columns(len(results)), leaderboard(results)):
    column.metric(model, f"{passed}/{total}")

st.subheader("Pass / fail matrix")
st.dataframe([{"case": c["id"], **{m: "✅" if r[c["id"]] else "❌" for m, r in results.items()}}
              for c in cases], hide_index=True)

case = st.selectbox("Inspect a case", cases, format_func=lambda c: c["id"])
st.write(f"**Prompt:** {case['prompt']}  \n**Rule:** {case['check']} `{case['value']}`")
for model, got in answers.items():
    st.text(f"{model}: {got.get(case['id'], '(no answer)')}")
