# ML Integration Form - Smart Resume Analyzer and Job Tracker

**Student/Team Name:** Group 1 (Yun Chanrothmonny, Ye Lita, Chum Monika, Chhoun PisethChesda)

**Date:** March 4, 2026

---

## 1) Introduction to ML (in your project)

**Project topic/title:**  
Smart Resume Analyzer and Job Tracker

**Group:**  
Group 1

**ML task(s) used in the app (e.g., OCR / classification / detection):**
- **OCR (Optical Character Recognition)** - Extract text from scanned PDF/image CVs
- **NLP (Natural Language Processing)** - Text classification and information extraction to parse CV content
- **Text Matching & Recommendation** - Match candidate skills with job requirements

**Input → Output (one line):**  
PDF/DOCX resume file → Structured candidate data (name, email, skills, experience) + Matching job recommendations

---

## 2) Chosen ML library/framework

**Library/framework name:**
- **Tesseract OCR** (for optical character recognition)
- **External ML API** (http://138.197.13.244:8000) for NLP resume parsing
- **Selenium + BeautifulSoup** (for automated job scraping)

**Why you chose it (2–3 reasons):**

1. **Tesseract OCR:**
   - Free and open-source with support for multiple languages (English, Khmer)
   - High accuracy (90-95%) on scanned documents
   - Well-documented with large community support

2. **External ML API:**
   - Pre-trained NLP models specifically designed for resume parsing
   - Saves development time - no need to train our own ML models
   - Provides accurate structured output (JSON format) ready to use

3. **Selenium + BeautifulSoup:**
   - Selenium handles JavaScript-heavy job websites that load content dynamically
   - BeautifulSoup is efficient for parsing HTML and extracting data
   - Enables automated daily job updates without manual effort

---

## 3) How you will integrate it in Flutter

**Flutter package/plugin(s) you will use:**

**For API Communication:**
- **`dio`** or **`http`** - Make HTTP requests to Flask backend API
  - Upload CV files (multipart/form-data)
  - Fetch job listings and recommendations
  - Handle authentication with JWT tokens

**For File Handling:**
- **`file_picker`** - Allow users to select CV files (PDF/DOCX) from their device
- **`permission_handler`** - Request storage access permissions on Android/iOS
- **`path_provider`** - Get device file paths for temporary storage

**For Displaying Results:**
- **`flutter_pdfview`** - Display uploaded CV files within the app
- **`cached_network_image`** - Show company logos efficiently

**For State Management:**
- **`provider`** or **`riverpod`** - Manage app state (CV data, job listings, user profile)

**For Notifications:**
- **`flutter_local_notifications`** - Show job match alerts to users

**For Form Building:**
- **`flutter_form_builder`** - Build CV input forms and job search filters

**How it works:**
1. User selects CV file using `file_picker` package
2. Flutter sends file to Flask backend using `dio` package (HTTP POST)
3. Backend processes CV with Tesseract OCR and ML API
4. Backend returns JSON response with extracted data and job matches
5. Flutter displays results using `provider` for state management
6. App sends local notifications for new job matches using `flutter_local_notifications`

---

## 4) Resources required (tools/packages/device/model/data)

**Tools (IDE/SDKs):**
- **Flutter SDK 3.x** - Mobile app development framework
- **Dart 3.x** - Programming language for Flutter
- **Android Studio** - IDE with Android SDK for Android development
- **VS Code** - Alternative IDE with Flutter extensions
- **Xcode** (for iOS development on macOS)
- **Python 3.9+** - For Flask backend
- **Git** - Version control

**Packages (Flutter dependencies):**

*pubspec.yaml main dependencies:*
- `dio: ^5.4.0` - HTTP client for API calls
- `file_picker: ^6.1.1` - File selection
- `flutter_pdfview: ^1.3.2` - PDF viewing
- `provider: ^6.1.1` - State management
- `shared_preferences: ^2.2.2` - Token storage
- `cached_network_image: ^3.3.1` - Image caching
- `flutter_local_notifications: ^16.3.0` - Notifications
- `permission_handler: ^11.2.0` - Permissions
- `flutter_form_builder: ^9.1.1` - Forms
- `intl: ^0.18.1` - Date formatting

**Device (Android/iOS/emulator):**
- **Android:** Physical devices (Android 6.0+) or Android Emulator from Android Studio
- **iOS:** Physical devices (iOS 12+) or iOS Simulator (requires macOS with Xcode)
- **Testing devices:** Both Android and iOS for cross-platform testing
- **Minimum requirements:**
  - Android: API Level 23 (Android 6.0) or higher
  - iOS: iOS 12.0 or higher

**Model (prebuilt/custom + file format if any):**
- **Tesseract OCR:** Pre-trained language models (`.traineddata` files)
  - English language model: `eng.traineddata`
  - Khmer language model: `khm.traineddata`
  - Located in Tesseract installation directory on backend server

- **External ML API:** Pre-trained NLP model (hosted remotely)
  - API endpoint: `http://138.197.13.244:8000/upload`
  - Model type: Named Entity Recognition (NER) + Information Extraction
  - No local model file needed - accessed via REST API

- **Job Matching:** Custom keyword-based algorithm
  - Uses TF-IDF vectorization (no separate model file)
  - Implemented in Python backend code

**Data (dataset/source if needed):**
- **CV Test Data:** Sample resume files in PDF and DOCX formats for testing
- **Job Listings:** Scraped from BongThom.com job portal (215+ active jobs)
- **User Data:** Stored in PostgreSQL database (users, profiles, CVs, applications)
- **Training Data:** Not required - using pre-trained models
- **Skill Database:** List of 5000+ technical skills for matching (stored in database)

---

## Summary

Our Flutter app will use ML in three main ways:

1. **OCR (Tesseract)** - Extracts text from CV images/scanned PDFs on the backend
2. **NLP (External API)** - Analyzes CV text to extract structured information (name, skills, experience)
3. **Job Matching** - Uses keyword matching algorithm to recommend relevant jobs

The Flutter app communicates with our Flask backend via REST API, sending CV files and receiving structured results. All heavy ML processing happens on the backend server, keeping the mobile app lightweight and fast.

---

**Prepared by:** Group 1  
**Course:** Mobile App Development for Data Science  
**Lecturer:** TOEM THEARA
