---

# # 📘 **IntroEval AI**

### **An AI-powered tool to evaluate student introductions using rubric-based scoring + semantic similarity**

🔍 **Transcript → Scored Evaluation → Actionable Feedback**

---

## 🚀 **Overview**

**IntroEval AI** automatically evaluates a student's spoken introduction using:

* ✔️ **Rule-based scoring** (keywords, filler words, length checks)
* ✔️ **Semantic similarity** (SentenceTransformer embeddings)
* ✔️ **Rubric-driven weighting** (Excel/CSV rubric)
* ✔️ **Clean Streamlit interface** for quick scoring

This project was built as part of the **Nirmaan Education AI Intern Case Study**.

---

## 📂 **Project Structure**

```
ai-intern-case-study-repo/
│
├── app.py                     # Streamlit UI (Simple, clean, user-friendly)
├── scoring.py                 # Core scoring logic (rule-based + semantic)
├── rubric_loader.py           # Loads rubric Excel into structured criteria
├── utils.py                   # Text cleaning, tokenizing, filler-count functions
│
├── requirements.txt           # Dependencies
├── README.md                  # You are here!
├── product_thinking.md        # Why this approach + future improvements
│
└── result_example.json        # Sample output format
```

---

## 🔧 **Features**

### 🧠 **AI-Enhanced Scoring**

* Computes **semantic similarity** between transcript & rubric criteria
* Uses **MiniLM-L6-v2 embeddings** for speed + accuracy

### 📏 **Rubric-Based Evaluation**

* Import your own rubric (`.xlsx`)
* Or use the **default built-in rubric**

### 🎤 **Flexible Inputs**

* Paste transcript
* Upload `.txt` file
* Or use sample transcript

### 📊 **Clear Output Breakdown**

* Overall score
* Per-criterion scoring
* Keyword matches
* Filler word analysis
* JSON downloadable report

---

## 🛠️ **How to Run Locally**

### 1️⃣ Clone or download repo

```bash
git clone https://github.com/YOUR_USERNAME/speakscore-ai.git
cd speakscore-ai
```

### 2️⃣ Create virtual environment

#### Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Streamlit app

```bash
streamlit run app.py
```

### 5️⃣ Open app in browser

👉 `http://localhost:8501/`

---

## 📁 **Rubric & Sample Files**

This project supports rubric files and sample transcripts.

Use your own rubric OR load from the provided paths:

* Rubric Excel → **`/mnt/data/Case study for interns.xlsx`**
* Sample Transcript → **`/mnt/data/Sample text for case study.txt`**

You can upload these in the UI or place them inside the repo.

---

## 🧮 **How the Scoring Works**

### **1. Rule-Based Scoring**

* Keyword presence
* Length requirements
* Filler word penalty
* Structure checks

### **2. Semantic Matching**

Using SentenceTransformers:

* Embeds the transcript
* Embeds each rubric criterion
* Computes cosine similarity

### **3. Weighted Scoring**

* Each criterion has a weight
* Final score = normalized weighted sum

---

## 🌈 **UI Preview**

✔ Clean
✔ Minimalist
✔ Simple flow
✔ Always shows “Compute Score” button

---

## 🧭 **Future Enhancements (Roadmap)**

* 🎙️ Direct audio input → automatic speech-to-text
* 📈 Train a regression model using real labeled data
* 🤖 Provide personalized improvement suggestions
* 🧑‍🏫 Teacher dashboard & class-level analytics

---

## 🤝 **Contributing**

Feel free to open issues or PRs.
Feedback & improvements are welcome!

---

## ⭐ **Support This Project**

If you found this useful:
➡️ Star ⭐ the repository
➡️ Share it with peers
➡️ Fork & contribute

---
