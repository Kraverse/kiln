# Kiln

**From raw data to reliable intelligence.**

Kiln is an intelligent data operations platform for turning business data into trustworthy, usable insights. It is being built local-first, with a small-business workflow as the initial product and an architecture that can evolve into a developer-focused data tool.

## Product workflow

1. Upload business data (CSV in the first release).
2. Inspect files, detect schemas, and map columns.
3. Preserve source data in the **Bronze** layer.
4. Clean, standardise, deduplicate, and quarantine invalid records in **Silver**.
5. Publish analytics-ready models in **Gold**.
6. Monitor pipeline runs and data quality.
7. Explore business metrics and anomalies.
8. Ask questions in natural language and receive answers grounded in approved analytics and query evidence.

## Engineering principles

- Preserve raw inputs; never silently overwrite source data.
- Quarantine invalid records and explain why they failed validation.
- Make ingestion repeatable and idempotent.
- Track lineage, pipeline state, and data quality.
- Isolate workspaces and protect tenant data.
- Restrict AI to approved, read-only analytical queries with validation and limits.
- Ground AI explanations in returned data; do not invent causes or metrics.
- Add distributed infrastructure only when measured workload requires it.

## Planned architecture

| Area | Initial choice |
|---|---|
| Web application | Next.js + TypeScript |
| API | Python + FastAPI |
| Operational database | PostgreSQL |
| Analytical files | Parquet |
| Transformations | SQL + dbt Core |
| Orchestration | Prefect |
| Data processing | Polars (evaluate against workload) |
| Anomaly detection | scikit-learn |
| AI interface | LLM API behind a guarded, read-only query layer |
| Local environment | Docker Compose |
| Tests and CI | pytest + GitHub Actions |

The initial release deliberately avoids Kafka, Spark, Kubernetes, and multiple databases until there is a demonstrated need.

## Repository layout

```text
kiln/
├── backend/           # FastAPI service and data operations
├── frontend/          # Next.js application
├── dbt/               # Analytics models and tests
├── orchestration/     # Prefect flows
├── infrastructure/    # Docker and local infrastructure
├── tests/             # Cross-component and integration tests
├── sample_data/       # Small, non-sensitive fixtures
├── docs/              # Architecture and engineering decisions
├── .env.example
├── .gitignore
└── docker-compose.yml
```

## Development status

**Status: Foundation in progress.** The initial FastAPI service, PostgreSQL service, and Docker Compose development environment are committed. Runtime verification is the next step.

### First milestones

- [x] Establish repository conventions and initial architecture.
- [x] Create a reproducible local environment with Docker Compose.
- [x] Configure PostgreSQL with persistent local storage and health checks.
- [x] Implement FastAPI liveness (`/health`) and database readiness (`/ready`) endpoints.
- [ ] Verify the stack locally with Docker Desktop.
- [ ] Define ingestion metadata and workspace boundaries.
- [ ] Build and test the Bronze → Silver → Gold data path.

## Data for development

The initial public example dataset is the [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail). Do not commit private, customer-identifiable, or production business data.

## Configuration

Copy `.env.example` to `.env` for local development. Never commit secrets or real credentials.

## License

No license has been selected yet. Until one is added, all rights are reserved by default.
