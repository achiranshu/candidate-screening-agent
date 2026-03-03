# AI Candidate Screening Agent 🚀

An intelligent screening tool that evaluates resumes against job descriptions using Google Gemini and LangChain.

## Features
- **PDF & Text Support**: Automatically extracts text from resumes in both formats.
- **Structured Evaluation**: Provides a match score (0-100), strengths, missing skills, and reasoning.
- **Smart Interviewing**: Generates 3-5 tailored interview questions based on candidate gaps.
- **Batch Processing**: Screen multiple candidates at once and get a summary report.

## Tech Stack
- **LLM**: Google Gemini
- **Orchestration**: LangChain + Pydantic
- **PDF Parsing**: pdfplumber

## Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd candidate_screener
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment**:
   Create a `.env` file in the root directory and add your Google Gemini API Key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

4. **Run the Screener**:
   ```bash
   python main.py
   ```

## Usage
- Place your Job Description in `sample_jd.txt`.
- Place candidate resumes in the project folder (Update paths in `main.py` for batch mode).
- Run the script and view the structured report in your terminal!

## License
MIT
