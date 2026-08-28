from src.config import llm
from src.models import JobRequirements, ResumeSkills, MatchAnalysis, ImprovedBullets
from src.prompts import JD_PROMPT, RESUME_PROMPT, COMPARE_PROMPT, BULLETS_PROMPT


jd_chain = JD_PROMPT | llm.with_structured_output(JobRequirements)
resume_chain = RESUME_PROMPT | llm.with_structured_output(ResumeSkills)
compare_chain = COMPARE_PROMPT | llm.with_structured_output(MatchAnalysis)
bullets_chain = BULLETS_PROMPT | llm.with_structured_output(ImprovedBullets)