# fullstack_developer_capstone

Repository: xrwvm-fullstack_developer_capstone (forked from the IBM Skills Network starter code)

## Project name: Best Cars

Full stack web application for a car dealership: users can register, log in, browse dealers, filter them by state, read reviews with sentiment analysis and post their own.

| Part | Location |
|---|---|
| React frontend | `server/frontend` |
| Django backend, authentication and car models | `server/djangoapp`, `server/djangoproj` |
| Express + MongoDB API | `server/database` |
| Sentiment analyzer (Flask + NLTK) | `server/djangoapp/microservices` |
| CI workflow | `.github/workflows/main.yml` |
| Deployment | `server/Dockerfile`, `server/deployment.yaml` |

## AI assistance

An AI assistant (Claude) helped with the environment setup and wrote much of the implementation (Django views, models and API clients, Express routes, React registration page, static pages, CI workflow and deployment files), as well as job titles and English wording on the About page and this README.
