# 🎵 Music Reviews ETL Pipeline

This project is a complete ETL pipeline for processing Amazon Musical Instruments review data using **Apache Airflow**, **PostgreSQL**, and **dbt**. It loads raw CSV data, transforms it into structured layers, and provides aggregated insights.

---

## 📁 Project Structure

music_reviews_project/
├── dags/ # Airflow DAGs
├── data/ # Raw CSV data
├── dbt_project/ # dbt models and config
│ ├── models/
│ ├── dbt_project.yml
│ ├── profiles
├── Dockerfile # Custom Airflow image
├── docker-compose.yaml # Multi-service stack
├── .env # Environment variables (not committed)
├── .gitignore
└── README.md

---

## 🚀 Features

- Load raw CSV review data into a PostgreSQL `raw` schema
- Use dbt to transform data into:
  - **Staging layer**: cleaned and typed data
  - **Core layer**: normalized dimension tables (`products`, `reviewers`, `reviews`)
  - **Datamart layer**: aggregated product-level review stats
- Orchestrated with Apache Airflow
- Fully containerized with Docker

---

## 🧰 Tech Stack

- **Apache Airflow** – DAG orchestration
- **PostgreSQL** – Data warehouse
- **dbt (data build tool)** – SQL-based transformations
- **Docker + Docker Compose** – Easy local setup

---

## ⚙️ Setup Instructions
### 1. Clone the repository

```bash
git clone https://github.com/your-username/music_reviews_project.git
cd music_reviews_project
```

### 2. Create a .env file in the root directory

### 3. Add the dataset

Download the Musical Instruments reviews dataset from Amazon Review Data and place it as:

```bash
/data/Musical_Instruments_reviews.csv
```

### 4. Start the services

```bash
docker-compose up --build
```
