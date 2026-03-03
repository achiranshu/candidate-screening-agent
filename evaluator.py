from typing import List
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
import os
from dotenv import load_dotenv

# Load environment variables (API Key)
load_dotenv()

class ScreeningReport(BaseModel):
    match_score: int = Field(description="Match percentage between resume and JD (0-100)")
    strengths: List[str] = Field(description="Key areas where the candidate matches or exceeds JD requirements")
    missing_skills: List[str] = Field(description="Critical skills or experiences from the JD that are not present in the resume")
    reasoning: str = Field(description="A brief explanation for the match score")
    interview_questions: List[str] = Field(description="3-5 tailored questions to ask the candidate to probe their fit or clarify gaps")

def get_evaluator_agent():
    """
    Initializes the Gemini model and the prompt.
    """
    model = ChatGoogleGenerativeAI(
        model="gemini-flash-latest",
        temperature=0.2,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )
    
    parser = PydanticOutputParser(pydantic_object=ScreeningReport)
    
    prompt = ChatPromptTemplate.from_template(
        template="""
        You are an expert technical recruiter with 15+ years of experience.
        Your task is to analyze the provided Job Description (JD) and the Candidate's Resume.
        
        ### Job Description:
        {jd_text}
        
        ### Candidate Resume:
        {resume_text}
        
        ### Instructions:
        1. Compare the core requirements of the JD with the technical skills and experience in the resume.
        2. Assign a match score from 0 to 100.
        3. Identify specific strengths and missing skills.
        4. Provide custom interview questions based on the candidate's profile and the JD gaps.
        
        {format_instructions}
        """
    )
    
    # Simple chain construction
    chain = prompt | model | parser
    return chain, parser

def evaluate_candidate(jd_text: str, resume_text: str):
    """
    Runs the evaluation and returns a ScreeningReport object.
    """
    chain, parser = get_evaluator_agent()
    
    try:
        result = chain.invoke({
            "jd_text": jd_text,
            "resume_text": resume_text,
            "format_instructions": parser.get_format_instructions()
        })
        return result
    except Exception as e:
        print(f"Error during evaluation: {e}")
        return None
