# Autonomous Business Intelligence Platform

An AI-powered Business Intelligence platform that transforms natural language business questions into validated SQL workflows, automated analytics, visualizations, and executive reports using a multi-agent architecture.

---

## Overview

The Autonomous Business Intelligence Platform enables users to ask business questions in plain English and automatically receive actionable insights from a PostgreSQL database.

Instead of manually writing SQL queries, analysts and business stakeholders can interact with the platform through a simple API interface. The system orchestrates multiple AI agents to generate SQL, validate queries, execute database operations, perform statistical analysis, generate visualizations, and produce executive-ready reports.

Example Query:

> "What are our top selling products?"

The platform automatically:

1. Understands the business question
2. Retrieves relevant business context
3. Generates SQL
4. Validates SQL safety
5. Executes the query
6. Performs statistical analysis
7. Generates visualizations
8. Produces executive summaries
9. Logs execution metrics

---

## Architecture

The platform uses a LangGraph-based multi-agent workflow consisting of seven specialized agents.

### Agent Pipeline

Router Agent

↓

RAG Agent

↓

SQL Agent

↓

SQL Validation Agent

↓

Database Agent

↓

Statistics Agent

↓

Visualization Agent

↓

Executive Report Agent

↓

Monitoring Agent

---

## Agent Responsibilities

### Router Agent

Determines the workflow entry point and routes user requests.

### RAG Agent

Retrieves business context and domain knowledge from the knowledge base to improve query generation accuracy.

### SQL Agent

Uses a Large Language Model (LLM) to convert natural language questions into PostgreSQL queries.

### SQL Validation Agent

Prevents unsafe database operations and validates generated SQL before execution.

### Database Agent

Executes validated SQL against PostgreSQL and returns results.

### Statistics Agent

Calculates descriptive statistics and summarizes query results.

### Visualization Agent

Automatically generates charts and visual representations of business metrics.

### Executive Report Agent

Produces executive-level summaries and reports from analytical outputs.

### Monitoring Agent

Logs workflow execution, performance metrics, and system activity.

---

## Technology Stack

### Languages

* Python

### AI & Agent Frameworks

* LangGraph
* Ollama
* Llama 3.2

### Backend

* FastAPI
* Swagger UI

### Database

* PostgreSQL
* SQLAlchemy

### Data Analysis

* Pandas
* NumPy

### Visualization

* Matplotlib

### Deployment

* Docker
* Docker Compose

---

## Key Features

### Natural Language Analytics

Convert business questions directly into SQL workflows.

Example:

"What is the total revenue?"

↓

Automatically generated SQL

↓

Database execution

↓

Business insight generation

### Retrieval-Augmented Generation (RAG)

Business rules and organizational context are incorporated into the query generation process.

### SQL Safety Validation

Prevents execution of potentially harmful SQL statements.

Blocked Operations:

* DROP
* DELETE
* UPDATE
* INSERT
* ALTER

### Automated Reporting

Generates executive-ready reports from analytical results.

### Automated Visualization

Creates charts for trend analysis and business monitoring.

### Containerized Deployment

The entire platform can be deployed through Docker with a single command.

---

## Project Structure

```text
autonomous-bi-agent/

├── app/
│   ├── multi_agent.py
│   ├── rag_engine.py
│   ├── sql_agent.py
│   ├── sql_validator.py
│   ├── query_engine.py
│   ├── statistics_agent.py
│   ├── visualization_agent.py
│   ├── executive_report_agent.py
│   ├── monitoring_agent.py
│   ├── db_setup.py
│   └── main.py
│
├── knowledge_base/
│   └── business_rules.txt
│
├── evaluation/
│   ├── benchmark_questions.json
│   ├── evaluator.py
│   └── results.json
│
├── charts/
├── reports/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## API Usage

### Start the Application

```bash
docker compose up --build
```

API becomes available at:

```text
http://localhost:8000/docs
```

---

### Example Request

POST /ask

```json
{
  "question": "How many orders do we have?"
}
```

---

### Example Response

```json
{
  "question": "How many orders do we have?",
  "sql": "SELECT COUNT(*) FROM orders;",
  "answer": "There is currently one order in the system.",
  "statistics": {
    "count": 1
  },
  "report_path": "reports/executive_report.txt"
}
```

---

## Evaluation Results

The platform was evaluated using a benchmark suite of business intelligence questions.

Evaluation Metrics:

* Benchmark Queries: 10
* Successful Executions: 10
* Execution Accuracy: 100%
* Average Response Latency: ~4.8 seconds

Benchmark Categories:

* Revenue Analysis
* Product Performance
* Order Analytics
* Customer Analytics
* Trend Analysis

---

## Sample Business Questions

* How many orders do we have?
* What is the total revenue?
* Show revenue trends.
* Which products generate the most revenue?
* How many orders were placed in 2024?
* What is the average quantity per order?
* Show top selling products.
* How many customers do we have?

---

## Future Improvements

* Multi-database support
* Role-based access control
* Real-time dashboard generation
* Scheduled report automation
* Cloud deployment on AWS/Azure
* Vector database integration
* Agent memory and long-term context
* Advanced business KPI monitoring
* Streaming analytics pipelines

---

## Author

Vibu Darshan

Michigan State University

Computational Data Science

GitHub: https://github.com/vdars03

LinkedIn: https://linkedin.com/in/vibu-darshan-50b478220
