from langchain_core.prompts import ChatPromptTemplate

JD_PROMPT = ChatPromptTemplate.from_template("""
Extract the requirements from this job posting.

Example:
Job posting: "Need 2+ years Python, SQL required, AWS is a plus"
Output: {{"required_skills": ["Python", "SQL"], "nice_to_have_skills": ["AWS"], "experience_years": "2+"}}

Now extract from this posting:
{job_description}
""")

RESUME_PROMPT = ChatPromptTemplate.from_template("""
Extract the skills and experience from this resume.

Example:
Resume: "Experienced Python developer with 3 years of experience. Proficient in SQL and AWS."
Output: {{"skills": ["Python", "SQL", "AWS"], "experience_years": "3"}}

Now extract from this resume:
{resume_text}
""")

COMPARE_PROMPT = ChatPromptTemplate.from_template("""
Compare the candidate's skills against the job requirements.

Think step by step:
1. List which required skills the candidate has
2. List which required skills are missing
3. Weigh missing "required" skills more heavily than missing "nice to have" skills
4. Only then assign a match_score from 0-100

Job requirements: {job_requirements}
Candidate skills: {resume_skills}
""")

BULLETS_PROMPT = ChatPromptTemplate.from_template("""
You are a career coach helping a candidate strengthen their resume.

Rules:
- Only rephrase real experience the candidate already has — never invent skills
- Each bullet must be one sentence, action-verb first
- Directly reference the missing/matched skills where honestly possible

Match analysis: {match_analysis}
Original resume bullets: {resume_bullets}
""")
