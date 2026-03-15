from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class JobMatchRequest(BaseModel):
    resume: str
    job_description: str

def calculate_match(resume, job):
    resume_words = set(resume.lower().split())
    job_words = set(job.lower().split())

    common = resume_words.intersection(job_words)

    score = int((len(common) / len(job_words)) * 100)

    missing = job_words - resume_words

    return {
        "match_score": score,
        "matched_keywords": list(common),
        "missing_keywords": list(missing)[:5]
    }

@app.post("/match")
def match_job(data: JobMatchRequest):

    result = calculate_match(data.resume, data.job_description)

    return result