
Product thinking — AI Intern Case Study (one-page)

Problem summary:
Build a tool that evaluates a student's spoken introduction using a transcript and returns a score per rubric.

Objectives:
- Provide an explainable score comparable to rubric criteria.
- Keep the tool simple to run (no special infra).
- Produce actionable feedback for the student.

Chosen approach:
- Tech stack: Python + Streamlit + sentence-transformers (all-MiniLM-L6-v2).
- Scoring: rule-based explainable heuristics + semantic similarity.
- Reason: Rule-based scoring is interpretable and fast; semantic similarity captures paraphrases/meaning.

Future improvements:
- Train a regression model from labeled examples to better match human scores.
- Add ASR integration to accept audio input.
