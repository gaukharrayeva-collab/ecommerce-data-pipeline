
# E-commerce Data Pipeline

## Project Overview

An automated end-to-end ETL pipeline for processing
e-commerce sales data using Python, PostgreSQL,
Docker and Apache Airflow.

## Technologies

- Python
- Pandas
- PostgreSQL
- SQL
- SQLAlchemy
- Docker
- Docker Compose
- Apache Airflow

## Pipeline Workflow

1. Extract raw sales data from CSV.
2. Clean and transform data using Pandas.
3. Calculate total sales prices.
4. Perform six data quality checks.
5. Load processed data into PostgreSQL.
6. Analyze sales using SQL queries.
7. Automate the workflow with Apache Airflow.

## Data Quality Checks

- Non-empty dataset
- No missing values
- No duplicate orders
- Valid quantities
- Valid prices
- Correct total prices

## Project Results

- Total orders: 8
- Total revenue: 1,681,000 KZT
- Average order value: 210,125 KZT
- Cities analyzed: 4

## Architecture

Raw CSV -> Python ETL -> Data Quality
-> PostgreSQL -> SQL Analytics

Apache Airflow orchestrates the ETL workflow.

## Project Purpose

This educational project demonstrates practical
Data Engineering skills, including ETL development,
data validation, database integration,
containerization and workflow orchestration.
