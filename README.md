# Cloud Backend

This repository exposes a FastAPI backend for a hybrid security-aware messenger and code-inspection platform.

## Current API surface

The backend is organized as a versioned API under `/api/v1`.

### Inspection API

- `POST /api/v1/inspect`
  - Accepts a code payload and returns a risk classification plus sandbox/static findings

### Messenger API

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/conversations`
- `GET /api/v1/conversations`
- `GET /api/v1/conversations/{conversation_id}/messages`
- `POST /api/v1/conversations/{conversation_id}/messages`
- `POST /api/v1/messages/security/preview-policy`

## Message security requirement

The backend now includes a message preview policy contract for SMS and chat safety.

If an incoming message contains a risky URL, media signal, or external preview indicator,
the backend responds with a preview policy that disables thumbnail generation and
automatic media download. The UI must not fetch thumbnails for untrusted messages.

## Environment variables

The project reads runtime configuration from environment variables and a local `.env` file is expected during development.

See `.env.example` for the current config contract.

## Cloud target architecture

The recommended cloud deployment is:

- AWS ECS Fargate or EC2 hosting the FastAPI runtime
- Amazon RDS PostgreSQL as the relational database
- Amazon ElastiCache Redis for cache, OTPs, rate limiting, and sessions
- Amazon S3 for attachments/media storage
- Amazon SNS for OTP / SMS delivery
- AWS Secrets Manager for runtime secrets

## ML model contract

The Random Forest / ML scoring contract.
The backend loads the inference model from `RF_MODEL_PATH` and expects a model adapter interface that returns a `0..100` score.

## Local development

```
python -m venv .venv
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

The health endpoint is exposed at `/health`.
