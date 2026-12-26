# Kiln — Initial Architecture

## Goal

Turn uploaded business data into reliable analytics while keeping raw inputs traceable and AI answers evidence-based.

## Data flow

```text
CSV upload
   |
   v
FastAPI ingestion + schema inspection
   |
   v
Bronze: immutable source snapshot + ingestion metadata
   |
   v
Silver: standardised records + validation + quarantine
   |
   v
Gold: analytics-ready business models (dbt)
   |
   +------> Data quality and pipeline observability
   |
   +------> Dashboard and business metrics
   |
   +------> Anomaly detection
   |
   +------> AI assistant (approved read-only queries only)
```

## Layer responsibilities

- **Bronze:** retain the uploaded source faithfully, record file metadata and ingestion identity, and support reproducible reprocessing.
- **Silver:** normalise types and values, deduplicate according to documented business keys, and quarantine invalid rows with reason codes.
- **Gold:** expose tested, documented business metrics and dimensions for reporting and safe AI access.

## Trust and safety controls

- Validate file size, format, encoding, and schema before processing.
- Treat uploaded content as untrusted input.
- Use parameterised SQL and least-privilege database roles.
- Expose only approved Gold models to the AI query layer.
- Enforce read-only access, query validation, statement timeouts, and result limits.
- Store query evidence with AI answers so users can inspect how a result was derived.
- Enforce workspace-level authorisation at every API and data-access boundary.

## Initial technology choices

Next.js + TypeScript, FastAPI, PostgreSQL, Parquet, dbt Core, Prefect, Polars, scikit-learn, Docker Compose, and pytest.

These are initial choices, not irreversible commitments. Revisit them when measured requirements justify a change.

## Decisions still to validate

- Authentication and workspace membership model.
- Raw file storage location and retention policy.
- Supported CSV size and processing limits.
- Business keys for deduplication in each supported dataset.
- Deployment topology and managed services.
