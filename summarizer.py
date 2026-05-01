import os
import sys
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=API_KEY)

MODEL = "llama-3.1-8b-instant"  # fast + high free limit


def read_transcript(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def build_prompt(transcript):
    return f"""
You are a senior hiring manager conducting a post-interview evaluation.

Your task is to critically assess the candidate STRICTLY based on the transcript.
Do NOT assume anything not explicitly stated.

You must extract signals, not summarize blindly.

-------------------------------------

OUTPUT FORMAT (STRICT):

1. Topics Covered:
- List key technical and non-technical topics discussed

2. Candidate Profile:
- Role: (e.g., Backend Engineer, Data Analyst)
- Seniority: (Intern / Junior / Mid / Senior)
- Justification: 1–2 lines based ONLY on evidence

3. Strengths:
- Bullet points
- Each point must be supported by something implied or stated

4. Concerns / Weaknesses:
- Bullet points
- Mention gaps, vague answers, or missed depth
- If none, say "no major concerns"

5. Communication & Thinking:
- 2–3 lines evaluating clarity, structure, and reasoning

6. Final Verdict:
- Hire / Lean Hire / Lean No Hire / No Hire
- 1–2 line justification

7. Scores (out of 10):
- Technical Depth:
- Communication:
- Problem Solving:
- Ownership:
- Overall:

-------------------------------------

RULES:

- Be slightly critical, not overly generous
- Avoid generic phrases like "good understanding"
- Use "insufficient signal" if data is missing
- Prefer evidence over assumptions
- Keep it concise but insightful

-------------------------------------
Transcript:
\"\"\"
{transcript[:8000]}  
\"\"\"
"""

def summarize(transcript, retries=3):
    prompt = build_prompt(transcript)

    for attempt in range(retries):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=800
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            print("Retrying in 5 seconds...")
            time.sleep(5)

    return "❌ Failed after multiple retries."

def main():
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <file_path>")
        return

    file_path = sys.argv[1]

    print("Reading transcript...")
    transcript = read_transcript(file_path)

    print("Generating summary...\n")
    result = summarize(transcript)

    print("====== OUTPUT ======\n")
    print(result)


if __name__ == "__main__":
    main()