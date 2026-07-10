# Flutter Mobile Migration Guide — CV-WCT Job Portal

This document describes a phase-by-phase plan to convert the existing Next.js + Flask web project into a native Flutter mobile app that consumes the same backend APIs.

## Overview

- Your Flask REST API backend remains unchanged. Flutter will act as a new native client consuming the existing endpoints.
- This is a native mobile rewrite (not a port). Focus on a solid API client, auth handling, CV upload flow, and the CV builder UI.

---

## Phase 0 — Setup & Architecture Decisions (1 week)

- Install Flutter and verify environment:

```bash
# Download Flutter SDK from flutter.dev
flutter doctor
```

- State management recommendation: **Riverpod** (testable and scalable).

- Suggested project structure:

```
lib/
  core/
    api/
    models/
    constants/
  features/
    auth/
    jobs/
    cv/
    profile/
    applications/
    alerts/
    notifications/
    saved_jobs/
  shared/
    widgets/
    theme/
```

- Important packages (add to `pubspec.yaml`): `dio`, `flutter_riverpod`, `flutter_secure_storage`, `google_sign_in`, `flutter_facebook_auth`, `go_router`, `file_picker`, `firebase_messaging`, `flutter_local_notifications`, `flutter_pdfview`, `image_picker`, `cached_network_image`, `fl_chart`.

---

## Phase 1 — Core Foundation (1–2 weeks)

- Implement a reusable API client (`lib/core/api/api_client.dart`) using `Dio` with interceptors for JWT and refresh tokens.
- Implement secure token storage with `flutter_secure_storage`.
- Create Dart data models mirroring backend models: `User`, `Job`, `CV`, `Application`, `JobAlert`, `JobNotification`.
- Add app theme and global styles in `lib/shared/theme`.

---

## Phase 2 — Authentication Screens (1 week)

- Build `Login`, `Signup`, `ForgotPassword`, and `ResetPassword` screens. Use the same endpoints (`/api/auth/login`, `/api/auth/signup`, `/api/auth/forgot-password`, `/api/auth/reset-password`).
- Implement OAuth with native SDKs (`google_sign_in`, `flutter_facebook_auth`) and forward provider tokens to your backend (`/api/auth/oauth/google`, etc.).
- Implement auth guard via `go_router` and Riverpod state.

---

## Phase 3 — Job Features (1–2 weeks)

- Job list screen: `GET /api/jobs` with search, filters, infinite scroll, and pull-to-refresh.
- Job detail screen: `GET /api/jobs/:id`, apply to job via `POST /api/applications`, save/unsave via `POST/DELETE /api/saved-jobs/:id`.
- Saved Jobs screen: `GET /api/saved-jobs` with swipe-to-remove.

---

## Phase 4 — CV Management (2 weeks)

- CV Upload: Use `file_picker` and `Dio` multipart to `POST /api/analyze-cv` (same backend endpoint).
- CV Builder: Multi-step UI for Personal Info, Summary, Experience, Education, Skills, Preview & Save. Use `PageView` or `Stepper`.
- CV List & Management: `GET /api/profile/cvs`, `DELETE`, and `PATCH` endpoints as provided by the backend.

---

## Phase 5 — Profile & Settings (1 week)

- View/Edit profile: `GET/PUT /api/profile`.
- Profile photo upload: `image_picker` + multipart upload.
- Change password: `POST /api/auth/change-password`.

---

## Phase 6 — Notifications & Alerts (1 week)

- In-app notifications: `GET /api/notifications/active-cv` + read actions.
- Job alerts CRUD: `GET/POST/PATCH/DELETE /api/job-alerts`.
- Add push notifications with Firebase Cloud Messaging (FCM):

  - Backend additions: store FCM tokens per user and send FCM pushes from alert scheduler.
  - Flutter: `firebase_messaging`, register token and POST to backend `POST /api/users/fcm-token`.

---

## Phase 7 — Application Tracker (1 week)

- Implement applications list and status updates: `GET /api/applications`, `POST /api/applications`, `PATCH /api/applications/:id`.
- UI: tabbed or Kanban-like view (All | Applied | Interview | Offer | Rejected).

---

## Phase 8 — Admin Panel (Optional, 1–2 weeks)

- Decide whether admin functionality is required on mobile. If yes, implement screens mapping to admin endpoints: `/api/admin/stats`, `/api/admin/users`, `/api/admin/jobs`.

---

## Phase 9 — Polish & Launch Prep (1–2 weeks)

- Deep linking and OAuth callback handling (app links / universal links).
- Offline handling and caching (e.g., `connectivity_plus`).
- App icons and splash (use `flutter_launcher_icons` and `flutter_native_splash`).
- Build commands:

```bash
# Android
flutter build apk --release
flutter build appbundle --release

# iOS
flutter build ipa --release
```

---

## Full Roadmap Summary (estimates)

| Phase | Duration | Backend Changes? |
|---|---:|---|
| 0 — Setup & Architecture | 1 week | None |
| 1 — Core Foundation | 1–2 weeks | None |
| 2 — Authentication | 1 week | None |
| 3 — Job Features | 1–2 weeks | None |
| 4 — CV Management | 2 weeks | None |
| 5 — Profile & Settings | 1 week | None |
| 6 — Notifications & Push | 1 week | Add FCM token endpoint |
| 7 — Application Tracker | 1 week | None |
| 8 — Admin (optional) | 1–2 weeks | None |
| 9 — Polish & Launch | 1–2 weeks | None |

**Total:** ~12–16 weeks (depending on team size and parallel work)

---

## Key Points & Recommendations

- Your Flask backend requires minimal changes — the mobile app mostly reuses the same API.
- Prioritize a robust API client and secure JWT management early (Phase 1).
- Treat the CV Builder as a major UI task and allocate extra time.
- Implement FCM for a true mobile push-notification experience — this will require a small backend addition to store device tokens.

---

If you want, I can:

- create a small starter Flutter repo scaffold with the recommended packages and a sample `ApiClient` and `Auth` flow, or
- open this file in the editor for additional edits.
