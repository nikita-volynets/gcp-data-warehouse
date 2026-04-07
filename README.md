# GCP Data Warehouse Project

## 🚀 Architecture
GitHub API → Python → BigQuery (raw) → dbt → BigQuery (analytics)

## 🧱 Stack
- BigQuery
- dbt (BigQuery adapter)
- Python (requests, pandas)
- GitHub API

## 📊 What I built
- Data ingestion from API into BigQuery
- Raw + Analytics layers
- dbt models (staging + marts)
- Data quality tests

## 📁 Structure
- raw → source data
- staging → cleaned data
- marts → business metrics

## 🧠 Example metric
- Number of GitHub issues per day