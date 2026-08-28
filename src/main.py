from src.chains import jd_chain, resume_chain, compare_chain, bullets_chain


def load_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def run_pipeline(job_description_text: str, resume_text: str) -> dict:
    try:
        print("Step 1/4 — Extracting job requirements...")
        job_requirements = jd_chain.invoke({
            "job_description": job_description_text,
        })
        print(job_requirements.model_dump_json(indent=2))

        print("\nStep 2/4 — Extracting resume skills...")
        resume_skills = resume_chain.invoke({
            "resume_text": resume_text,
        })
        print(resume_skills.model_dump_json(indent=2))

        print("\nStep 3/4 — Comparing and scoring match...")
        match_analysis = compare_chain.invoke({
            "job_requirements": job_requirements.model_dump_json(),
            "resume_skills": resume_skills.model_dump_json(),
        })
        print(match_analysis.model_dump_json(indent=2))

        print("\nStep 4/4 — Generating tailored bullet suggestions...")
        improved_bullets = bullets_chain.invoke({
            "match_analysis": match_analysis.model_dump_json(),
            "resume_bullets": resume_text,
        })
        print(improved_bullets.model_dump_json(indent=2))

        return {
            "job_requirements": job_requirements,
            "resume_skills": resume_skills,
            "match_analysis": match_analysis,
            "improved_bullets": improved_bullets,
        }

    except Exception as e:
        print(f"\nPipeline failed at some stage: {e}")
        raise


if __name__ == "__main__":
    jd_text = load_text("data/sample_job_description.txt")
    resume_text = load_text("data/sample_resume.txt")
    run_pipeline(jd_text, resume_text)
