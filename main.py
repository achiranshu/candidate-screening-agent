import sys
import os
import time
from parser import extract_text, read_text_file
from evaluator import evaluate_candidate
import json

def process_resume(jd_text, resume_path):
    print(f"\n--- Evaluating Resume: {resume_path} ---")
    if not os.path.exists(resume_path):
        print(f"Error: Resume file not found: {resume_path}")
        return None

    try:
        resume_text = extract_text(resume_path)
        report = evaluate_candidate(jd_text, resume_text)
        return report
    except Exception as e:
        print(f"Error processing {resume_path}: {e}")
        return None

def main():
    jd_path = "sample_jd.txt"
    resumes = [
        "sample_resume.txt",  # Standard Match (~4 years)
        "resume_senior.txt",   # Overqualified (>10 years)
        "resume_junior.txt",   # Underqualified (<1 year)
        "resume_designer.txt"  # Irrelevant role
    ]
    
    if not os.path.exists(jd_path):
        print(f"Error: Job description file not found: {jd_path}")
        return

    print("=== Candidate Screening Manager: Batch Mode ===")
    jd_text = read_text_file(jd_path)
    
    results = []

    for res_path in resumes:
        report = process_resume(jd_text, res_path)
        if report:
            print(f"NAME: {res_path}")
            print(f"MATCH SCORE: {report.match_score}%")
            print(f"REASONING: {report.reasoning[:150]}...")
            results.append((res_path, report))
        
        # Adding a short sleep to avoid rate limiting
        print("Waiting to avoid rate limits...")
        time.sleep(10)

    print("\n" + "="*40)
    print("FINAL SUMMARY REPORT")
    print("="*40)
    # Sort results by score
    results.sort(key=lambda x: x[1].match_score, reverse=True)
    for path, report in results:
        indicator = "✅" if report.match_score >= 70 else "❔" if report.match_score >= 40 else "❌"
        print(f"{indicator} {path.ljust(20)}: {report.match_score}%")
    print("="*40)

if __name__ == "__main__":
    main()
