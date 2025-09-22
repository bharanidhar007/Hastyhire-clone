
# HastyHire - Complete Repo (Interviews + Billing + ATS)
This is a merged repository that includes:
- Backend: FastAPI with modules: auth, jobs, interviews, media, billing (Stripe wired), integrations (Greenhouse stub)
- Frontend: Next.js (pages for home, recruiter dashboard, interview recording/playback, pricing)
- Docker Compose: postgres, redis (optional), backend, frontend
- Scripts to bootstrap a demo environment

Important:
- Populate `.env` with real values before using Stripe or Greenhouse features.
- Recording files are stored locally under `/tmp/hasty_media` in this demo. For production, use S3/MinIO.
- This repo is intended as a developer starting point. Harden before production (TLS, authentication, webhook security).
