
# AI Intern Case Study — Intro Evaluator (Repository)

This repository is a complete, runnable implementation for the Nirmaan Education AI intern case study.
It follows the rubric, metrics and scoring described in the uploaded case files.

## Included files
- Core app and modules:
  - `app.py` — Streamlit UI
  - `scoring.py` — scoring logic (rule-based + semantic)
  - `rubric_loader.py` — loads rubric Excel
  - `utils.py` — helpers
- Docs:
  - `product_thinking.md`
  - `README.md`
- Requirements:
  - `requirements.txt`
- Reference (uploaded by user — **not copied** into repo; paths are provided below):
  - Rubric Excel (use this path in the UI): `/mnt/data/Case study for interns.xlsx`
  - Sample transcript (use this path in the UI): `/mnt/data/Sample text for case study.txt`
  - Case instructions PDF (for your reference): `/mnt/data/Nirmaan AI intern Case study instructions.pdf`
  - Original email (.eml): `/mnt/data/Next Steps – AI Intern Case Study (Nirmaan Education)- Unstop.eml`

## How to run locally
1. Ensure the uploaded rubric and sample transcript are available at the exact paths above.
2. Create virtual env and install requirements:
   ```
   python -m venv .venv
   source .venv/bin/activate   # (or .venv\Scripts\activate on Windows)
   pip install -r requirements.txt
   ```
3. Run the app:
   ```
   streamlit run app.py
   ```
4. In the UI, either upload a rubric or point the app to the rubric at:
   `/mnt/data/Case study for interns.xlsx`

## Notes
- The repository expects the rubric Excel at the path above. If you prefer to upload it in the Streamlit UI, that also works.
- The scoring implementation combines rule-based checks (keywords, filler, length) with semantic similarity using sentence-transformers.
