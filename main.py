from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
from typing import List, Optional
from datetime import date
import uuid

app = FastAPI()

# In-memory storage
candidates = {}

# ----------------------------
# Health Check Endpoint
# ----------------------------
@app.get("/health")
def health_check():
    return JSONResponse(status_code=200, content={"status": "OK"})


# ----------------------------
# Upload Resume
# ----------------------------
@app.post("/candidates")
async def upload_candidate(
    full_name: str = Form(...),
    dob: date = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: float = Form(...),
    skill_set: str = Form(...),
    resume: UploadFile = File(...)
):
    
    # Validate file type
    if resume.filename.split(".")[-1].lower() not in ["pdf", "doc", "docx"]:
        raise HTTPException(status_code=400, detail="Invalid file type")

    candidate_id = str(uuid.uuid4())

    candidates[candidate_id] = {
        "id": candidate_id,
        "full_name": full_name,
        "dob": dob,
        "contact_number": contact_number,
        "contact_address": contact_address,
        "education_qualification": education_qualification,
        "graduation_year": graduation_year,
        "years_of_experience": years_of_experience,
        "skill_set": skill_set.split(","),
        "resume_filename": resume.filename
    }

    return {"message": "Candidate added successfully", "id": candidate_id}


# ----------------------------
# List Candidates (with filters)
# ----------------------------
@app.get("/candidates")
def list_candidates(
    skill: Optional[str] = None,
    experience: Optional[float] = None,
    graduation_year: Optional[int] = None
):
    result = []

    for candidate in candidates.values():
        if skill and skill.lower() not in [s.lower() for s in candidate["skill_set"]]:
            continue
        if experience and candidate["years_of_experience"] != experience:
            continue
        if graduation_year and candidate["graduation_year"] != graduation_year:
            continue
        result.append(candidate)

    return result


# ----------------------------
# Get Candidate by ID
# ----------------------------
@app.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: str):
    if candidate_id not in candidates:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidates[candidate_id]


# ----------------------------
# Delete Candidate
# ----------------------------
@app.delete("/candidates/{candidate_id}")
def delete_candidate(candidate_id: str):
    if candidate_id not in candidates:
        raise HTTPException(status_code=404, detail="Candidate not found")

    del candidates[candidate_id]
    return {"message": "Candidate deleted successfully"}
