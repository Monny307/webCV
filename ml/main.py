"""
Job Recommendation API
======================
FastAPI backend with TF-IDF job recommendations.
Supports resume upload (PDF, DOCX, TXT) and raw text input.
"""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from src.recommender import JobRecommender
from src.resume_parser import extract_text
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd


# =============================================================================
# STARTUP: Load jobs and build TF-IDF index
# =============================================================================

def load_jobs_data():
    """Load jobs from CSV and build recommendation index."""
    try:
        import os
        csv_path = os.path.join(os.path.dirname(__file__), 'data', 'jobs_final.csv')
        jobs_df = pd.read_csv(csv_path)
        jobs_df = jobs_df.fillna({
            'title': 'Unknown Title',
            'experience_level': 'Not Specified',
            'years_experience': 'Not Specified',
            'skills': 'Not Specified',
            'responsibilities': 'Not Specified',
            'keywords': 'Not Specified'
        })
        return jobs_df.to_dict('records')
    except FileNotFoundError:
        raise RuntimeError("jobs_final.csv not found. Please ensure the file exists.")

# Load data and build index once at startup
jobs_data = load_jobs_data()
job_texts = [job['job_text'] for job in jobs_data]
job_ids = [job['job_id'] for job in jobs_data]

recommender = JobRecommender()
recommender.build_index(job_texts, job_ids)


# =============================================================================
# PYDANTIC MODELS
# =============================================================================

class RecommendRequest(BaseModel):
    resume_text: str
    top_n: int = 10


class JobMatch(BaseModel):
    job_id: str
    title: str
    experience_level: str
    skills: str
    match_score: float
    job_text_preview: str


class RecommendResponse(BaseModel):
    recommendations: List[JobMatch]
    total_jobs: int


# =============================================================================
# FASTAPI APP
# =============================================================================

app = FastAPI(
    title="Job Recommendation API",
    description="ML-powered job recommendations using TF-IDF. Upload a resume or paste text to get matched jobs.",
    version="1.0.0"
)

# CORS middleware for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    """Health check endpoint."""
    return {
        "message": "Job Recommendation API is running!",
        "version": "1.0.0",
        "jobs_loaded": len(jobs_data),
        "endpoints": {
            "upload": "POST /upload - Upload resume file (PDF, DOCX, TXT)",
            "recommend": "POST /recommend - Submit resume text directly",
            "docs": "GET /docs - Swagger UI"
        }
    }


# =============================================================================
# HELPER FUNCTION
# =============================================================================

def get_recommendations(resume_text: str, top_n: int = 10) -> RecommendResponse:
    """Get job recommendations for given resume text."""
    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume text cannot be empty")
    
    try:
        results = recommender.recommend(resume_text, top_n=top_n)
        
        recommendations = []
        for result in results:
            job = next((j for j in jobs_data if j['job_id'] == result['job_id']), None)
            if job:
                recommendations.append(JobMatch(
                    job_id=job['job_id'],
                    title=job.get('title', 'Unknown'),
                    experience_level=job.get('experience_level', 'Unknown'),
                    skills=job.get('skills', 'Unknown'),
                    match_score=round(result['score'], 3),
                    job_text_preview=job.get('job_text', '')[:200] + '...'
                ))
        
        return RecommendResponse(
            recommendations=recommendations,
            total_jobs=len(jobs_data)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")


# =============================================================================
# API ENDPOINTS
# =============================================================================

@app.post("/upload", response_model=RecommendResponse)
async def upload_resume(file: UploadFile = File(...)):
    """
    Upload a resume file and get job recommendations.
    
    Accepts: PDF, DOCX, TXT files
    Returns: Top 10 matching jobs
    """
    # Validate file type
    allowed_extensions = ['.pdf', '.docx', '.txt']
    filename = file.filename or ""
    if not any(filename.lower().endswith(ext) for ext in allowed_extensions):
        raise HTTPException(
            status_code=400, 
            detail=f"Unsupported file type. Allowed: {', '.join(allowed_extensions)}"
        )
    
    try:
        # Read file content
        file_bytes = await file.read()
        
        if not file_bytes:
            raise HTTPException(status_code=400, detail="Empty file uploaded")
        
        # Extract text from resume
        resume_text = extract_text(file_bytes, filename)
        
        if not resume_text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from file")
        
        # Get recommendations
        return get_recommendations(resume_text, top_n=10)
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")


@app.post("/recommend", response_model=RecommendResponse)
def recommend_jobs(request: RecommendRequest):
    """
    Get job recommendations from raw resume text.
    
    Args:
        resume_text: The resume content as plain text
        top_n: Number of recommendations to return (default: 10)
    
    Returns:
        List of matching jobs with scores
    """
    return get_recommendations(request.resume_text, top_n=request.top_n)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
