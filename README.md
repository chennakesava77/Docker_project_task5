# Docker_project_task5
Project Overview

This project demonstrates the setup and management of a PostgreSQL database in a DevOps-friendly environment. The project includes:

Dockerized PostgreSQL for easy deployment

Python integration for CRUD operations

Automated backup and restore scripts

Environment variable configuration for security and flexibility

This project is ideal for learning database management, containerization, and DevOps automation.

🗂️ Project Structure
postgresql-devops/
│
├── scripts/
│   ├── init_db.sql          # Initial schema and table creation
│   ├── backup.sh            # Script to backup database
│   └── restore.sh           # Script to restore database from backup
│
├── app/
│   ├── app.py               # Python app demonstrating CRUD operations
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md

🧩 Features
Feature	Description
Database Setup	Create schemas, tables, and initial data with SQL scripts
CRUD Operations	Python app demonstrates Create, Read, Update, Delete
Dockerized PostgreSQL	Easy deployment and environment setup
Backup & Restore	Shell scripts for automation
Environment Variables	Secure and configurable DB credentials
🛠️ Prerequisites

Docker

Docker Compose

Python 3.10+

psql CLI (optional, for direct DB access)

🔧 Setup & Run

Clone the repository

git clone <repository_url>
cd postgresql-devops


Start PostgreSQL container

docker-compose up -d


Verify PostgreSQL container is running

docker ps


Connect to PostgreSQL

docker exec -it postgres-dev psql -U user -d mydb


Run Python CRUD app

cd app
pip install -r requirements.txt
python app.py

🔎 Example SQL Operations

Create Table

CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(50),
    salary NUMERIC
);


Insert Data

INSERT INTO employees (name, department, salary)
VALUES ('Alice', 'HR', 50000);


Query Data

SELECT * FROM employees;

⚙️ Docker Compose Configuration

docker-compose.yml

version: '3.9'
services:
  postgres-dev:
    image: postgres:15
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: mydb
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:

💾 Backup & Restore

Backup Database

./scripts/backup.sh


Restore Database

./scripts/restore.sh

🧠 Key Learnings
Area	Skills Learned
Database Management	Creating tables, relationships, queries
Python Integration	CRUD operations via Python app
DevOps Practices	Dockerized DB, persistent volumes, environment variables
Automation	Backup and restore using shell scripts
Container Management	Managing containers and networking in Docker Compose
💡 Optional Enhancements

Add user roles and permissions

Implement database migrations with Alembic

Integrate PostgreSQL with microservices architecture

Automate scheduled backups using cron inside Docker
