# Customer Data Ingestion Pipeline

## Overview
A full-stack data engineering pipeline containing three Dockerized services:
1. **Mock Server (Flask):** Serves mock customer JSON data with pagination.
2. **Pipeline Service (FastAPI):** Uses the `dlt` library to fetch, parse, and upsert data into the database.
3. **Database (PostgreSQL):** Stores the processed customer records.

## Prerequisites
- Docker Desktop
- Python 3.10+ (for local testing)

## How to Run

1. **Build and start all services:**
   ```bash
   docker compose up -d --build
Verify the Mock Server:

Bash
curl "http://localhost:5000/api/customers?page=1&limit=5"
Run the Ingestion Pipeline:

Bash
curl -X POST http://localhost:8000/api/ingest
Verify the Database Records:

Bash
curl "http://localhost:8000/api/customers?page=1&limit=5"
API Documentation
Mock Server (Port 5000)
GET /api/customers - Fetch paginated mock data (Params: page, limit).

GET /api/customers/{id} - Fetch a single mock customer.

GET /api/health - Health check.

Pipeline Service (Port 8000)
POST /api/ingest - Triggers the dlt pipeline to pull from Flask and merge into PostgreSQL.

GET /api/customers - Fetch paginated records from PostgreSQL (Params: page, limit).

GET /api/customers/{id} - Fetch a single record from PostgreSQL.