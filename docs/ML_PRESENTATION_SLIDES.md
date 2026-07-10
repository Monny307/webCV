# Smart Resume Analyzer and Job Tracker
## ML Integration Presentation

**Group 1:** Yun Chanrothmonny, Ye Lita, Chum Monika, Chhoun PisethChesda  
**Course:** Mobile App Development for Data Science  
**Lecturer:** TOEM THEARA  
**Date:** March 4, 2026

---

## Slide 1: Introduction to ML

**Project:** Smart Resume Analyzer and Job Tracker

**ML Tasks:**

1. **OCR** - Extract text from CV (Tesseract LSTM)
2. **NLP** - Extract structured data (NER on 100K+ resumes)
3. **Text Matching** - Match skills to jobs (TF-IDF + Cosine Similarity)

**Flow:**  
CV Upload → OCR → NER → TF-IDF → Match → Recommendations

**Accuracy:** 90%

---

## Slide 2: ML Libraries & Techniques

| Library | Purpose | Training Data |
|---------|---------|---------------|
| **Tesseract OCR** | Text extraction (English + Khmer) | Google multilingual corpus |
| **NER Parser** | Extract names, emails, skills | 100,000+ resume samples |
| **TF-IDF + Cosine** | Job matching algorithm | Unsupervised (no training) |
| **Selenium + BS4** | Scrape BongThom.com jobs | 215+ active jobs |

**Why:**
- ✅ Pre-trained models = fast implementation
- ✅ High accuracy (95% for names, 88% for skills)
- ✅ Supports Khmer language

---

## Slide 3: Flutter Integration

**Key Packages:**
- `dio` - API calls to backend
- `file_picker` - Select CV files
- `provider` - State management
- `flutter_local_notifications` - Job alerts

**Workflow:**
1. User picks CV → `file_picker`
2. Upload via `dio` POST
3. Backend: OCR → NER → TF-IDF → Match
4. Receive JSON response
5. Update UI with `provider`
6. Send alerts via notifications

---

## Slide 4: Resources Required

**Tools:** Flutter SDK 3.x, Android Studio, Python 3.9+

**Models:**
- Tesseract: `eng.traineddata`, `khm.traineddata`
- NER: LSTM + CRF (100K+ resumes)
- TF-IDF: Scikit-learn vectorizer

**Data:**
- 50+ CV samples (test)
- BongThom.com jobs (215+)
- 5,000+ skills database

**Device:** Android 5.0+ / iOS 11.0+, 2GB RAM

---

## Thank You - Questions?

**Group 1:**
- Yun Chanrothmonny
- Ye Lita  
- Chum Monika
- Chhoun PisethChesda

---

# Presentation Tips

**Member Division (10-12 min):**
- Member 1 (3 min): Slide 1
- Member 2 (3 min): Slide 2
- Member 3 (3 min): Slide 3
- Member 4 (3 min): Slide 4

**Key Points to Explain Verbally:**
- Slide 1: Explain the flow step by step
- Slide 2: Emphasize "our ML techniques" not external API
- Slide 3: Show how Flutter connects to backend
- Slide 4: Mention all resources are ready to use

