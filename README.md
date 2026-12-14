# E-commerce Data Engineering Pipeline

## Project Overview

An automated end-to-end ETL pipeline for processing e-commerce sales data, performing data quality checks, and loading structured data into PostgreSQL.

The project demonstrates practical Data Engineering skills, including data processing, database management, containerization, and workflow orchestration.

## Technology Stack

- Python
- Pandas
- PostgreSQL
- SQL
- SQLAlchemy
- Docker
- Docker Compose
- Apache Airflow
- Git & GitHub

## Pipeline Architecture

```mermaid
flowchart TD
    A[Raw CSV Data] --> B[Python ETL]
    B --> C[Data Cleaning and Transformation]
    C --> D[Data Quality Tests]
    D --> E[PostgreSQL Database]
    E --> F[SQL Analytics]
    G[Apache Airflow] -.-> B
    G -.-> D
    G -.-> E
```

## Key Features

- Automated data extraction and transformation
- Missing value and duplicate removal
- Data quality validation
- PostgreSQL database integration
- SQL-based business analytics
- Docker containerization
- Apache Airflow workflow orchestration
- Environment-based database configuration

## Data Quality Checks

- Dataset is not empty
- No missing values
- No duplicate orders
- Valid quantities
- Valid prices
- Correct total price calculations

## Business Analytics Results

| Metric | Result |
|---|---:|
| Total orders | 8 |
| Total revenue | 1,681,000 KZT |
| Average order value | 210,125 KZT |
| Top-performing city | Almaty |
| Almaty revenue | 1,010,000 KZT |

## Project Structure

```text
ecommerce-data-pipeline/
├── dags/
├── data/
│   ├── raw/
│   └── processed/
├── sql/
├── src/
├── tests/
├── Dockerfile
├── Dockerfile.airflow
├── docker-compose.yml
├── requirements.txt
├── run_pipeline.py
└── README.md
```

## Project Status

Completed educational Data Engineering project using a sample e-commerce dataset.

## Author

Gaukhar Rayeva — Aspiring Data Engineer.