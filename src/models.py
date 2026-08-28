from pydantic import BaseModel, Field
from typing import List


class JobRequirements(BaseModel):
    required_skills: List[str] = Field(description="Hard requirements the candidate must have")
    nice_to_have_skills: List[str] = Field(description="Preferred but not required skills")
    experience_years: str = Field(description="Stated experience requirement, e.g. '2+', '0-3'")


class ResumeSkills(BaseModel):
    skills: List[str] = Field(description="All technical and relevant skills mentioned in the resume")
    experience_years: str = Field(description="Candidate's stated or inferable years of experience")


class MatchAnalysis(BaseModel):
    match_score: int = Field(description="0-100 fit score")
    matched_skills: List[str] = Field(description="Skills present in both job requirements and resume")
    missing_skills: List[str] = Field(description="Required job skills not found in the resume")
    reasoning: str = Field(description="Brief explanation of the score, following step-by-step reasoning")


class ImprovedBullets(BaseModel):
    bullets: List[str] = Field(description="Exactly 3 improved resume bullet points")