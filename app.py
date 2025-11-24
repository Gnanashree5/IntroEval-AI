# app.py (Simple UI version)
import streamlit as st
from pathlib import Path
import pandas as pd
import json

from rubric_loader import load_rubric
from scoring import score_all

st.set_page_config(page_title="Intro Evaluator (Simple UI)", layout="centered")
st.title("AI Intro Evaluator — Simple UI")

st.markdown("**How to use:** Provide either a transcript (paste/upload/sample) and optionally a rubric. If no rubric is provided, a default rubric will be used. Click **Compute Score** to evaluate.")

# --- Transcript input ---
st.header("1) Transcript")
col1, col2 = st.columns([2,1])
with col1:
    transcript_text = st.text_area("Paste transcript here", height=200)
    uploaded_txt = st.file_uploader("Or upload transcript (.txt)", type=["txt","csv","json"], key="trans")
with col2:
    if st.button("Load sample transcript"):
        sample_path = Path("/mnt/data/Sample text for case study.txt")
        if sample_path.exists():
            transcript_text = sample_path.read_text(encoding='utf-8')
            st.session_state['transcript_from_sample'] = True
            st.success("Sample transcript loaded.")
        else:
            st.error(f"Sample transcript not found at {sample_path}")

# prefer uploaded file if provided
if uploaded_txt is not None:
    try:
        raw = uploaded_txt.read()
        transcript_text = raw.decode('utf-8')
    except:
        transcript_text = str(raw)

# --- Rubric input ---
st.header("2) Rubric (optional)")
uploaded_rubric = st.file_uploader("Upload rubric Excel (.xlsx) — optional", type=["xlsx","xls"], key="rubric")
use_default_uploaded = st.checkbox("Use uploaded rubric file at /mnt/data/Case study for interns.xlsx if present", value=True)

# try to load rubric from uploaded file, then from known path, else fallback to built-in default
criteria = None
if uploaded_rubric is not None:
    # save to temp file and load
    import tempfile
    tf = tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx")
    tf.write(uploaded_rubric.read())
    tf.flush()
    try:
        criteria = load_rubric(tf.name)
        st.success("Rubric loaded from uploaded file.")
    except Exception as e:
        st.error(f"Failed to load uploaded rubric: {e}")
elif use_default_uploaded:
    default_path = Path("/mnt/data/Case study for interns.xlsx")
    if default_path.exists():
        try:
            criteria = load_rubric(str(default_path))
            st.success(f"Rubric loaded from {default_path}")
        except Exception as e:
            st.error(f"Failed to load default rubric: {e}")

# Fallback built-in rubric if none loaded
if criteria is None:
    st.info("No rubric provided or failed to load. Using built-in default rubric (interpretable & lightweight).")
    criteria = [
        {'id': 'Content', 'description': 'Mentions relevant skills, projects, role and objective.', 'keywords': ['machine learning','computer vision','project','internship','ai','data'], 'weight': 40, 'min_words': 30, 'max_words': 180},
        {'id': 'Structure', 'description': 'Has greeting, name, and closing.', 'keywords': ['my name is','i am','hello','hi','thank you','thanks'], 'weight': 25, 'min_words': None, 'max_words': None},
        {'id': 'Fluency', 'description': 'Low filler words and smooth flow.', 'keywords': ['um','uh','like','so','actually'], 'weight': 20, 'min_words': None, 'max_words': None},
        {'id': 'Length', 'description': 'Appropriate length and concise.', 'keywords': [], 'weight': 15, 'min_words': 40, 'max_words': 120},
    ]

# Sidebar: scoring params
st.sidebar.header("Scoring parameters")
alpha = st.sidebar.slider("Rule-based weight α", 0.0, 1.0, 0.6)
beta = st.sidebar.slider("Semantic weight β", 0.0, 1.0, 0.4)
if abs(alpha+beta-1.0) > 1e-6:
    st.sidebar.info("α and β will be normalized automatically. (sum != 1)")

# Always show Compute Score button
compute = st.button("Compute Score")

if compute:
    if not transcript_text or transcript_text.strip() == "":
        st.error("Please paste or upload a transcript (or load the sample) before computing.")
    else:
        # normalize weights
        s = alpha + beta
        if s == 0:
            a, b = 0.6, 0.4
        else:
            a, b = alpha/s, beta/s
        with st.spinner("Scoring... model may download (one-time)."):
            result = score_all(transcript_text, criteria, alpha=a, beta=b)

        st.success(f"Overall score: {result['overall_score']} / 100")
        st.subheader("Per-criterion breakdown")
        for c in result['per_criterion']:
            st.markdown(f"**{c['criterion']}**  —  score (raw): {c['score_raw']} / {c['criterion_weight']}")
            st.write(f"- Keywords expected: {', '.join(c.get('keywords_expected', [])) or '—'}")
            st.write(f"- Keywords found: {', '.join(c.get('keywords_found', [])) or '—'}")
            st.write(f"- Semantic similarity: {c.get('semantic_similarity')}")
            st.write(f"- Notes: word_count={c.get('word_count')}, filler_count={c.get('filler_count')}")
            st.write("---")

        # Download full result JSON
        st.download_button("Download result (JSON)", data=json.dumps(result, indent=2), file_name="score_result.json", mime="application/json")
