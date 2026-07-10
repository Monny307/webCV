# Machine Learning Job Recommender & Resume Parser

This directory contains the machine learning core of the WebCV system. It implements an AI-powered resume parser and a job matching recommendation engine.

---

## 🧠 System Architecture

The engine is built on standard Natural Language Processing (NLP) models:
1. **Resume Text Extraction**: Extracts text blocks from incoming PDF, DOCX, and TXT resume uploads using high-level layout parsers (`pdfminer.six` and `python-docx`).
2. **Feature Engineering (TF-IDF)**: Compiles job description keywords and resume vocabularies using Term Frequency-Inverse Document Frequency (TF-IDF) representation, capturing unigrams and bigrams.
3. **Similarity Indexing (Cosine Similarity)**: Measures angular distance between the vector representation of a candidate's resume and all stored job listings in the index to generate rank-ordered matches.

```
Upload Resume (PDF/DOCX) ──► Extract Plain Text ──► Compute TF-IDF Vectors
                                                                │
                                                                ▼
Recommend Top N Jobs  ◄──  Calculate Cosine Similarity  ◄── Match against Job Matrix
```

---

## 📂 Folder Structure

The code is organized according to standard machine learning pipeline conventions:

```
ml/
├── data/                    # Datasets folder
│   └── jobs_final.csv       # Job listing database used for search indexing
│
├── src/                     # Core ML algorithm package
│   ├── __init__.py          # Marks src/ as a python package
│   ├── recommender.py       # TF-IDF JobRecommender algorithm module
│   └── resume_parser.py     # PDF, DOCX, and TXT text extraction functions
│
├── main.py                  # FastAPI route handlers
├── requirements.txt         # Package dependencies
└── Dockerfile               # Containerized ML build configuration
```

---

## 🚀 Setup & Execution

### 1. Run Standalone with Docker
You can easily spin up the ML recommendation API in its own isolated container:
```bash
cd ml
docker build -t webcv-ml-recommender .
docker run -p 8000:8000 webcv-ml-recommender
```
The API Swagger docs will be hosted at [http://localhost:8000/docs](http://localhost:8000/docs).

---

### 2. Manual Local Execution

1. **Create and activate a virtual environment**:
   ```bash
   cd ml
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/macOS:
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the API server**:
   ```bash
   python main.py
   ```
   The service will run locally at `http://127.0.0.1:8000`.

---

## 🛠️ API Reference

### 1. Upload Resume
Uploads a resume file and returns matching jobs from the index.
- **Endpoint**: `POST /upload`
- **Content-Type**: `multipart/form-data`
- **Arguments**:
  - `file`: UploadFile (PDF, DOCX, or TXT)
- **Response**:
```json
{
  "recommendations": [
    {
      "job_id": "job_01",
      "title": "Senior Python Developer",
      "experience_level": "Senior",
      "skills": "Python, Django, PostgreSQL",
      "match_score": 0.854,
      "job_text_preview": "Looking for a Python Developer to build scaling backend APIs..."
    }
  ],
  "total_jobs": 215
}
```

### 2. Match Raw Text
Get job matches for direct copy-pasted resume text.
- **Endpoint**: `POST /recommend`
- **Content-Type**: `application/json`
- **Request Body**:
```json
{
  "resume_text": "Experienced web developer specializing in React, Node.js, and MongoDB.",
  "top_n": 5
}
```
- **Response**: Same structured JSON array containing rank-ordered matches.
