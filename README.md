# Resume-Fit Analyzer

An AI-powered pipeline that analyzes how well a resume matches a job description — not with a single black-box similarity score, but through a transparent, multi-stage reasoning process built with LangChain and structured output validation.

Instead of just telling you "72% match," this project explains *why*: which required skills are matched, which are missing, how the score was reasoned through step by step, and what specific resume improvements would close the gap.

---

## Why This Project Exists

Most job-matching tools rely on embedding similarity — vectorize the resume, vectorize the job description, compute a cosine similarity score, and call that a "match." It's fast, but it's a black box: there's no reasoning, no explanation, and no way to inspect or improve the logic.

This project takes a different approach: a chain of focused, purpose-built LLM calls, each responsible for one clear task, with structured outputs validated at every stage. The result is a pipeline that's transparent, debuggable, and genuinely explains its reasoning — closer to how a human recruiter would actually evaluate a resume.

---

## Architecture

![Resume-Fit Analyzer Architecture](docs/architecture.png)

*Add the architecture diagram image above at `docs/architecture.png`.*

The pipeline runs as four sequential chains:

1. **Extract Job Requirements** — parses a raw job description into structured required skills, nice-to-have skills, and stated experience level
2. **Extract Resume Skills** — parses a raw resume into structured skills and experience
3. **Compare & Score Match** — compares both structured outputs using explicit chain-of-thought reasoning, weighting missing required skills more heavily than missing nice-to-have skills, and produces a 0–100 match score with reasoning
4. **Generate Tailored Bullets** — using the gap analysis from step 3, generates resume bullet suggestions grounded only in the candidate's real, existing experience

Each chain follows the same underlying pattern: `Prompt Template → LLM → Structured Output Parser`, chained together using LangChain Expression Language (LCEL).

---

## Key Features

- **Structured, validated output at every stage** — using Pydantic models, not raw text parsing
- **Chain-of-thought scoring** — the match score is reasoned through explicitly, not guessed in one step
- **Grounded bullet generation** — the model is constrained to only rephrase real experience, never invent skills
- **Automatic output repair** — malformed model output is automatically retried and corrected via `OutputFixingParser`, rather than crashing the pipeline
- **Evaluation framework** — a small test suite checks the pipeline's scoring against known strong-match and clear-mismatch cases, to catch regressions in prompt or model changes
- **Multi-job ranking mode** — score a single resume against multiple job postings at once, ranked by fit

---

## Tech Stack

- **Python 3.9+**
- **LangChain** — prompt templates, output parsing, chain composition (LCEL)
- **Google Gemini** (`gemini-2.5-flash`) — underlying LLM, swappable for any LangChain-supported provider
- **Pydantic v2** — structured output schemas and validation

---

## Project Structure

```
resume-fit-analyzer/
├── .env                    # API keys (gitignored, never committed)
├── .env.example             # safe template for required environment variables
├── .gitignore
├── requirements.txt
├── README.md
├── docs/
│   └── architecture.png      # pipeline architecture diagram
├── data/
│   ├── sample_job_description.txt
│   └── sample_resume.txt
├── tests/
│   └── test_pipeline.py       # evaluation suite (known match/mismatch cases)
└── src/
    ├── __init__.py
    ├── config.py                # environment setup, LLM instantiation
    ├── models.py                  # Pydantic schemas for all structured outputs
    ├── prompts.py                   # prompt templates for all four chains
    ├── chains.py                      # chain construction (prompt | llm | parser)
    └── main.py                          # pipeline orchestration, entry point
```

---

## Getting Started

### Prerequisites

- Python 3.9 or higher
- A Google Gemini API key (or an API key for any other LangChain-supported LLM provider, with minor code changes)

### Installation

```bash
git clone https://github.com/<your-username>/resume-fit-analyzer.git
cd resume-fit-analyzer

python3 -m venv .venv
source .venv/bin/activate      # macOS/Linux
.venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

### Configuration

```bash
cp .env.example .env
```

Open `.env` and add your API key:

```
GOOGLE_API_KEY=your_api_key_here
```

### Running the Pipeline

Add your job description and resume text to `data/sample_job_description.txt` and `data/sample_resume.txt`, then run:

```bash
python -m src.main
```

The pipeline prints structured JSON output at each of the four stages, ending with the tailored bullet suggestions.

### Running the Evaluation Suite

```bash
python -m tests.test_pipeline
```

This runs the pipeline against known test cases (e.g., a strong match and a clear mismatch) and reports whether the resulting scores fall within expected ranges — a lightweight but meaningful check that prompt or model changes haven't broken the pipeline's core reasoning.

---

## Example Output

```json
{
  "match_score": 78,
  "matched_skills": ["SQL", "Power BI", "Python", "Data Modeling"],
  "missing_skills": ["Kafka", "Azure Synapse"],
  "reasoning": "The candidate meets most required skills, including strong SQL and BI experience. Two required skills (Kafka, Azure Synapse) are missing, which slightly lowers the score, but the strength of the matched required skills keeps the overall fit high."
}
```

---

## Design Decisions Worth Noting

- **Why multiple small chains instead of one large prompt?** Each chain has one clear responsibility, which makes prompts easier to test, debug, and improve independently — and makes failures easier to isolate.
- **Why chain-of-thought for scoring specifically?** Asking the model to reason step by step before assigning a score produces more consistent, defensible results than asking for a number directly.
- **Why constrain the bullet-generation step so strictly?** Grounding generation in explicit rules ("never invent skills") is a deliberate guard against hallucination — the output should be a rephrasing of something true, not a new claim.

---

## Roadmap

- **Retrieval-Augmented Generation (RAG):** retrieve from a personal, curated set of past project descriptions and resume bullet variants when generating tailored suggestions, rather than relying solely on the raw resume text provided in a single run
- Simple web interface for non-technical use
- Support for additional LLM providers via configuration, without code changes

---

## License

MIT License — free to use, modify, and share.