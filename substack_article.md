![The Nano Banana AI Recruiter](file:///C:/Users/User/.gemini/antigravity/brain/7c35f860-b26a-4b4b-a87f-3ccf2412af2e/nano_banana_recruiter_1772378656421.png)

# How I Built an AI Agent to Help My Screening Team

*And how you can build one too, in under 100 lines of Python.*

---

Last week, my hiring manager pinged me: *"We have 200+ resumes for the Product Manager role. Can you shortlist by Friday?"*

I looked at the pile. Then I looked at my calendar. Then I did what any reasonable engineer would do — I built an AI agent to do it for me.

Here's exactly how I did it, what worked, what broke, and the code you can steal to do it yourself.

---

## The Problem

Screening resumes is one of the most repetitive, high-volume tasks in any hiring pipeline. A recruiter spends an average of **6-7 seconds** per resume on an initial scan. Multiply that by hundreds of applicants, and you've got hours of mind-numbing work that's prone to inconsistency.

I wanted something that could:
- Read a Job Description (JD) and truly *understand* the requirements.
- Parse a candidate's resume (PDF or text).
- Output a **structured evaluation** — not just "good" or "bad," but a match score, specific strengths, skill gaps, and even tailored interview questions.

---

## The Architecture (It's Simpler Than You Think)

The entire agent is built with **3 Python files** and one free API:

```
candidate_screener/
├── parser.py       # Reads resumes (PDF/TXT)
├── evaluator.py    # The AI brain (LangChain + Gemini)
├── main.py         # Orchestration & batch processing
├── .env            # Your API key
└── sample_jd.txt   # The job description
```

**Tech Stack:**
- **LLM:** Google Gemini (free tier — no credit card needed)
- **Framework:** LangChain + Pydantic for structured output
- **PDF Parsing:** pdfplumber

The key insight? I didn't build a chatbot. I built a **pipeline**. The AI doesn't have a conversation — it receives structured input and returns structured output. Every. Single. Time.

---

## Step 1: Parsing the Documents

Before the AI can evaluate anything, it needs to read the files. I wrote a simple parser that handles both `.pdf` and `.txt` files:

```python
import pdfplumber

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            return "\n".join(page.extract_text() for page in pdf.pages)
    else:
        with open(file_path, 'r') as f:
            return f.read()
```

Nothing fancy. It just works.

---

## Step 2: Forcing Structured Output (The Secret Sauce)

This is where most people go wrong with LLMs. They ask the AI to "evaluate a resume" and get back a wall of unstructured text. Useless for any real workflow.

Instead, I used **Pydantic** to define *exactly* what I wanted back:

```python
from pydantic import BaseModel, Field
from typing import List

class ScreeningReport(BaseModel):
    match_score: int = Field(description="0-100 match percentage")
    strengths: List[str]
    missing_skills: List[str]
    reasoning: str
    interview_questions: List[str]
```

When you bind this schema to the LLM, it's *forced* to return data in this exact format. No hallucinated essays. No "it depends." Just clean, structured JSON that you can pipe into a spreadsheet, a database, or a Slack notification.

---

## Step 3: The AI Prompt (Be Specific, Be Ruthless)

The prompt is where you inject domain expertise. I told the AI to act as a **senior technical recruiter with 15+ years of experience**:

```python
prompt = """
You are an expert technical recruiter.
Compare the JD requirements with the resume.
Assign a match score from 0 to 100.
Identify specific strengths and missing skills.
Generate custom interview questions based on the gaps.
"""
```

The specificity matters. A vague prompt like "evaluate this resume" gives you vague results. A prompt that says "assign a score, list gaps, generate questions" gives you actionable intelligence.

---

## Step 4: Batch Processing

Once the single-resume evaluation worked, I scaled it to process an entire folder of resumes in one run:

```python
resumes = [
    "resume_ananya.txt",   # Strong match
    "resume_rajesh.txt",   # Overqualified
    "resume_ishaan.txt",   # Junior
    "resume_priya.txt",    # Wrong domain
]

for resume in resumes:
    report = evaluate_candidate(jd_text, resume)
    print(f"{resume}: {report.match_score}%")
```

---

## The Results

I ran the agent against 4 test profiles for a **Product Manager (3-5 years)** role. Here's what it produced:

| Candidate | Profile | Score | Verdict |
|---|---|---|---|
| Ananya Sharma | 4-yr PM, IIM Bangalore | 88% | ✅ Strong Match |
| Rajesh Malhotra | 12-yr Director, IIT/ISB | 65% | ❔ Overqualified |
| Ishaan Gupta | Fresh grad, DTU | 35% | ❌ Too Junior |
| Priya Iyer | Graphic Designer, NID | 15% | ❌ Wrong Domain |

The AI didn't just score them — it *explained* why. For Rajesh, it noted he was "a high-caliber overqualified match" who would likely seek more seniority. For Ishaan, it acknowledged his "high potential" but correctly flagged the experience gap. For Priya, it recognized transferable soft skills but firmly noted the absence of any PM experience.

**That's the kind of nuance you need.**

---

## What I Learned

### 1. Structured output changes everything
The moment I stopped asking the AI for "opinions" and started demanding structured data, the quality skyrocketed. Pydantic + LangChain is the secret weapon.

### 2. Free doesn't mean bad
Google Gemini's free tier handled everything I threw at it. The only limitation was rate limits (about 15 requests per minute), which I solved with a simple `time.sleep(10)` between evaluations.

### 3. The prompt is your product spec
Think of your system prompt as a product requirements document for the AI. The more specific you are about what you want, the better the output. "Be an expert recruiter" is good. "Assign a score, list 3 strengths, identify gaps, generate 4 interview questions" is better.

### 4. Start with text, then add PDF
I wasted time debugging PDF parsing early on. Start with plain `.txt` resumes to validate your AI logic, then add PDF support later. It's the same text extraction problem, just with an extra library.

---

## Try It Yourself

The entire project is open and ready to run:

```bash
pip install langchain langchain-google-genai pdfplumber pydantic python-dotenv
```

1. Get a free API key from [Google AI Studio](https://aistudio.google.com/).
2. Drop it in a `.env` file.
3. Add your JD and resumes.
4. Run `python main.py`.

That's it. Under 100 lines of core logic, and your screening team just got a tireless new colleague.

---

## What's Next?

I'm planning to add:
- **A web interface** so non-technical recruiters can drag-and-drop resumes.
- **Multi-JD support** to screen one candidate against multiple open roles.
- **Email integration** to automatically pull resumes from an inbox.

If you build something cool with this, reply to this post. I'd love to see it.

---

*If you found this useful, subscribe for more practical AI builds. No theory. No hype. Just things that work.*
