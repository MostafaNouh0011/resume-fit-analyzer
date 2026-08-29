# tests/test_pipeline.py
from src.main import run_pipeline

TEST_CASES = [
    {
        "name": "strong_de_match",
        "job_description": "data_engineer_jd.txt",
        "resume": "de_focused_resume.txt",
        "expected_score_range": (70, 100),
    },
    {
        "name": "clear_mismatch",
        "job_description": "graphic_designer_jd.txt",
        "resume": "de_focused_resume.txt",
        "expected_score_range": (0, 30),
    },
]

def run_evaluation():
    results = []
    for case in TEST_CASES:
        jd_text = open(f"data/{case['job_description']}").read()
        resume_text = open(f"data/{case['resume']}").read()
        output = run_pipeline(jd_text, resume_text)
        score = output["match_analysis"].match_score
        low, high = case["expected_score_range"]
        passed = low <= score <= high
        results.append({"name": case["name"], "score": score, "passed": passed})
        print(f"{'PASS' if passed else 'FAIL'} — {case['name']}: score={score}, expected {low}-{high}")
    return results

if __name__ == "__main__":
    run_evaluation()