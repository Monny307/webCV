"""
Framework-Independent Job Recommendation Module
================================================
Pure Python ML module for job-resume matching using TF-IDF and cosine similarity.
Can be used in FastAPI, Flask, Django, or any Python backend.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Tuple, Optional
import numpy as np


class JobRecommender:
    """
    Job recommendation engine using TF-IDF vectorization and cosine similarity.
    
    This class is completely framework-independent and only depends on:
    - scikit-learn (TF-IDF and cosine similarity)
    - numpy (for array operations)
    
    Usage:
        recommender = JobRecommender()
        results = recommender.recommend(resume_text, job_texts, job_ids)
    """
    
    def __init__(self, 
                 stop_words: str = "english",
                 max_features: Optional[int] = None,
                 ngram_range: Tuple[int, int] = (1, 2)):
        """
        Initialize the recommender with TF-IDF configuration.
        
        Args:
            stop_words: Language for stop words (default: "english")
            max_features: Maximum number of features for TF-IDF (None = unlimited)
            ngram_range: N-gram range for TF-IDF (default: unigrams + bigrams)
        """
        self.vectorizer = TfidfVectorizer(
    stop_words=stop_words,
    max_features=max_features,
    ngram_range=ngram_range,
    lowercase=True,
    strip_accents='unicode',
    min_df=2,
    max_df=0.85,
    sublinear_tf=True
)
        self.job_matrix = None  # To store TF-IDF matrix of job descriptions
        self.job_ids = None     # To store corresponding job IDs
    
    
    def build_index(self, job_texts: List[str], job_ids: List[int]) -> None:
        """
        Build the TF-IDF index from job descriptions.
        This should be called whenever jobs are added/updated in the database.
        
        Args:
            job_texts: List of job description texts
            job_ids: List of corresponding job IDs
            
        Returns:
            None (stores vectorizer and matrix internally)
            
        Example:
            job_texts = ["Python developer with 5 years...", "Java engineer..."]
            job_ids = [1, 2]
            recommender.build_index(job_texts, job_ids)
        """
        if len(job_texts) != len(job_ids):
            raise ValueError("job_texts and job_ids must have the same length")
        
        if not job_texts:
            raise ValueError("job_texts cannot be empty")
        
        # Fit the vectorizer and transform job descriptions
        self.job_matrix = self.vectorizer.fit_transform(job_texts)
        self.job_ids = job_ids
    
    
    def recommend(self, 
                  resume_text: str, 
                  top_n: int = 10,
                  min_score: float = 0.0) -> List[Dict]:
        """
        Get job recommendations for a given resume.
        
        Args:
            resume_text: The resume text to match against jobs
            top_n: Number of top recommendations to return (default: 10)
            min_score: Minimum similarity score threshold (0.0 to 1.0)
            
        Returns:
            List of dicts with keys: 'job_id', 'score', 'rank'
            Sorted by score (highest first)
            
        Example:
            results = recommender.recommend(
                resume_text="Python developer with ML experience...",
                top_n=5,
                min_score=0.1
            )
            # Returns: [{'job_id': 42, 'score': 0.85, 'rank': 1}, ...]
        """
        if self.job_matrix is None or self.job_ids is None:
            raise RuntimeError("Index not built. Call build_index() first.")
        
        if not resume_text or not resume_text.strip():
            raise ValueError("resume_text cannot be empty")
        
        # Transform resume text using the same vectorizer
        resume_vector = self.vectorizer.transform([resume_text])
        
        # Compute cosine similarity between resume and all jobs
        scores = cosine_similarity(resume_vector, self.job_matrix).flatten()
        
        # Filter by minimum score
        valid_indices = np.where(scores >= min_score)[0]
        
        # Sort by score (descending) and take top N
        sorted_indices = valid_indices[scores[valid_indices].argsort()[::-1]][:top_n]
        
        # Build result list
        results = [
            {
                "job_id": self.job_ids[i],
                "score": float(scores[i]),  # Convert numpy float to Python float
                "rank": rank + 1
            }
            for rank, i in enumerate(sorted_indices)
        ]
        
        return results


# ========================================================================
# STANDALONE FUNCTIONS (for simpler use cases)
# ========================================================================

def build_index(job_texts: List[str], job_ids: List[int]) -> Tuple[TfidfVectorizer, np.ndarray, List[int]]:
    """
    Standalone function to build TF-IDF index.
    
    Args:
        job_texts: List of job description texts
        job_ids: List of corresponding job IDs
        
    Returns:
        Tuple of (vectorizer, job_matrix, job_ids)
        
    Example:
        vectorizer, matrix, ids = build_index(job_texts, job_ids)
    """
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        lowercase=True
    )
    matrix = vectorizer.fit_transform(job_texts)
    return vectorizer, matrix, job_ids


def recommend(resume_text: str, 
              job_texts: List[str],
              job_ids: Optional[List[int]] = None,
              top_n: int = 10,
              min_score: float = 0.0) -> List[Dict]:
    """
    Standalone function for one-shot recommendation.
    Builds index on-the-fly (no pre-training needed).
    
    Use this for small datasets or infrequent queries.
    For production, use the JobRecommender class with pre-built index.
    
    Args:
        resume_text: The resume text to match
        job_texts: List of job descriptions
        job_ids: List of job IDs (optional, will use indices if not provided)
        top_n: Number of recommendations
        min_score: Minimum similarity threshold
        
    Returns:
        List of dicts with 'job_id', 'score', 'rank'
        
    Example:
        results = recommend(
            resume_text="Python ML engineer...",
            job_texts=["Python dev...", "Java dev..."],
            job_ids=[1, 2],
            top_n=5
        )
    """
    if not job_texts:
        raise ValueError("job_texts cannot be empty")
    
    if job_ids is None:
        job_ids = list(range(len(job_texts)))
    
    if len(job_texts) != len(job_ids):
        raise ValueError("job_texts and job_ids must have same length")
    
    # Build index
    recommender = JobRecommender()
    recommender.build_index(job_texts, job_ids)
    
    # Get recommendations
    return recommender.recommend(resume_text, top_n, min_score)


# ========================================================================
# BATCH PROCESSING
# ========================================================================

def batch_recommend(resume_texts: List[str],
                    job_texts: List[str],
                    job_ids: List[int],
                    top_n: int = 10) -> List[List[Dict]]:
    """
    Get recommendations for multiple resumes at once (more efficient).
    
    Args:
        resume_texts: List of resume texts
        job_texts: List of job descriptions
        job_ids: List of job IDs
        top_n: Number of recommendations per resume
        
    Returns:
        List of recommendation lists (one per resume)
        
    Example:
        results = batch_recommend(
            resume_texts=["Resume 1...", "Resume 2..."],
            job_texts=["Job 1...", "Job 2..."],
            job_ids=[1, 2],
            top_n=5
        )
        # results[0] = recommendations for first resume
    """
    recommender = JobRecommender()
    recommender.build_index(job_texts, job_ids)
    
    return [
        recommender.recommend(resume_text, top_n)
        for resume_text in resume_texts
    ]


# ========================================================================
# UTILITY FUNCTIONS
# ========================================================================

def get_feature_names(job_texts: List[str], top_n: int = 20) -> List[str]:
    """
    Extract top N most important features (words/phrases) from job descriptions.
    Useful for debugging and understanding what the model focuses on.
    
    Args:
        job_texts: List of job descriptions
        top_n: Number of top features to return
        
    Returns:
        List of top feature names
    """
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(job_texts)
    
    # Sum TF-IDF scores across all documents
    feature_scores = matrix.sum(axis=0).A1
    top_indices = feature_scores.argsort()[::-1][:top_n]
    
    feature_names = vectorizer.get_feature_names_out()
    return [feature_names[i] for i in top_indices]


def explain_match(resume_text: str, 
                  job_text: str,
                  top_n: int = 10) -> Tuple[float, List[str]]:
    """
    Explain why a resume matches a job by showing top matching terms.
    
    Args:
        resume_text: Resume text
        job_text: Job description
        top_n: Number of top matching terms to show
        
    Returns:
        Tuple of (similarity_score, top_matching_terms)
    """
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    
    # Transform both texts
    vectors = vectorizer.fit_transform([resume_text, job_text])
    
    # Calculate similarity
    score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    
    # Get feature names and their weights
    feature_names = vectorizer.get_feature_names_out()
    resume_weights = vectors[0].toarray().flatten()
    job_weights = vectors[1].toarray().flatten()
    
    # Find common features with highest weights
    common_weights = resume_weights * job_weights
    top_indices = common_weights.argsort()[::-1][:top_n]
    
    top_terms = [feature_names[i] for i in top_indices if common_weights[i] > 0]
    
    return float(score), top_terms
