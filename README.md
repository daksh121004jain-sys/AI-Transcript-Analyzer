# 🧠 AI Interview Evaluation System

An AI-powered tool that analyzes interview transcripts and generates structured evaluations including strengths, weaknesses, hiring decisions, and scores.

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd interview-summarizer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add API Key

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_api_key_here
```

Get your API key from: https://console.groq.com

---

### 4. Run the script
```bash
python summarizer.py sample_transcripts/sample1.txt
```

---

## 📂 Project Structure
```bash
.
├── summarizer.py
├── requirements.txt
├── .env
└── sample_transcripts/
    ├── sample1.txt
    └── sample2.txt
```

---

## 🤖 LLM Provider & Model

- **Provider:** Groq  
- **Model:** llama-3.1-8b-instant  

### Why Groq?
- Fast inference  
- Generous free-tier limits  
- Reliable structured outputs  

---

## 🧠 Prompting Approach

The system uses an iteratively refined prompt to:

- Extract key topics  
- Evaluate candidate strengths and weaknesses  
- Assess communication and problem-solving  
- Generate a hiring decision  
- Provide quantitative scores  

The final prompt enforces:
- Structured output  
- Evidence-based reasoning  
- Critical (not overly positive) evaluation  

---

## 🪞 Reflection

One surprising observation was how much prompt structure impacts output quality. The initial version produced reasonable summaries but lacked depth and critical evaluation. Adding structured sections like strengths and weaknesses improved usefulness, but the biggest improvement came from enforcing evidence-based reasoning and a hiring decision.

Another insight was that models tend to default to overly positive and generic responses unless explicitly guided. Adding constraints like "be critical" and "avoid generic statements" made the output more realistic and closer to an actual interviewer’s evaluation.

Given more time, I would improve the system by adding transcript chunking for long inputs, generating structured JSON outputs, and building a simple UI (e.g., Streamlit). I would also experiment with multiple models to improve consistency.

### Limitations:
- Dependent on transcript quality  
- Weak inputs lead to "insufficient signal"  
- Long transcripts require truncation or chunking  
- No interactive follow-up capability  

---

## 🚀 Future Improvements

- Candidate comparison dashboard  
- Export reports (PDF/JSON)  
- Audio → Transcript → Evaluation pipeline  
- Streamlit-based UI  
- Multi-model ensemble  

---

## 📌 Summary

This project evolved from a simple summarizer into an AI-powered interview evaluation engine capable of producing structured, explainable, and decision-oriented outputs.
