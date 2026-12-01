# ◈ NEXUS — Online Gaming Log Analysis

<p align="center">
  <strong>A Big Data ingestion project and interactive analytics dashboard for exploring online gaming activity logs.</strong>
</p>

<p align="center">
  <a href="https://online-gaming-log-analysis.streamlit.app/">Live Dashboard</a> ·
  <a href="https://github.com/amarkumar-32/online-gaming-log-analysis">GitHub Repository</a> ·
  <a href="https://github.com/amoghpoonakar/online-gaming-log-analysis">Amogh's Fork</a>
</p>

---

## 👥 Project Contributors

This project was developed collaboratively, with **significant contributions from Amogh Poonakar**, who was responsible for a major part of the development and implementation.

| Contributor | Contribution | GitHub |
|---|---|---|
| **Amogh Poonakar** | Major development and implementation contributions | [@amoghpoonakar](https://github.com/amoghpoonakar) |
| **Amar Kumar** | Project development, integration, documentation, deployment, and repository maintenance | [@amarkumar-32](https://github.com/amarkumar-32) |

The project is maintained in this repository, and Amogh also has a fork on his GitHub profile.

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Project Objectives](#-project-objectives)
- [Features](#-features)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Dataset](#-dataset)
- [Big Data Workflow](#-big-data-workflow)
- [NEXUS Analytics Dashboard](#-nexus-analytics-dashboard)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Clone the Repository](#1-clone-the-repository)
  - [Run with Docker](#2-run-with-docker)
  - [Run with Python](#3-run-with-python)
- [Database Configuration](#-database-configuration)
- [Cloud Deployment](#-cloud-deployment)
- [Project Structure](#-project-structure)
- [Validation and Results](#-validation-and-results)
- [Troubleshooting](#-troubleshooting)
- [Security Notes](#-security-notes)
- [Future Improvements](#-future-improvements)
- [Acknowledgements](#-acknowledgements)

---

## 🎮 Overview

Online gaming platforms generate activity logs containing information about players, sessions, matches, scores, game modes, and timestamps. Analysing this information can help reveal usage patterns, compare gaming activity, and understand how players interact with a platform.

**NEXUS — Online Gaming Log Analysis** brings together two related project components:

1. A **Big Data ingestion workflow** that demonstrates transferring structured relational data into Hadoop Distributed File System (HDFS) using Apache Sqoop.
2. An **interactive analytics dashboard** built with Python and Streamlit for exploring datasets, generating visualisations, inspecting data quality, and exporting filtered records.

The project uses a sample gaming-log dataset and also supports analysing other compatible CSV and Excel datasets through the dashboard.

## 🎯 Project Objectives

- Demonstrate the movement of structured data from a relational database into the Hadoop ecosystem.
- Use Apache Sqoop for database-to-HDFS data ingestion.
- Explore HDFS as a distributed storage layer.
- Build an interactive dashboard for data exploration and visual analytics.
- Provide reusable data-upload and database-connection options.
- Present key metrics and data-quality information in an accessible interface.

## ✨ Features

### Big Data workflow

- MySQL-compatible relational data source.
- Apache Sqoop-based data import workflow.
- Hadoop HDFS storage.
- Containerised Hadoop/Sqoop environment.
- Record-count validation after ingestion.

### Interactive dashboard

- CSV and Excel file upload.
- Database connectivity for compatible MySQL/TiDB deployments.
- Automatic detection of numeric, categorical, and date/time columns.
- KPI cards and summary statistics.
- Interactive charts powered by Plotly.
- Dataset filtering and exploration.
- Column profiling and data-quality checks.
- Searchable data table.
- CSV export of data.

### Interface

- NEXUS-themed dark dashboard.
- Cyan highlights with contrasting accent colours.
- Interactive layout designed for data exploration.

## 🏗️ System Architecture

The Big Data ingestion workflow and the dashboard are separate components of the project. They complement each other but the Streamlit dashboard does **not** directly query HDFS.

### 1. Big Data ingestion

```text
      MySQL Database
             |
             v
        Apache Sqoop
             |
             v
          Hadoop
             |
             v
          HDFS
   (Distributed Storage)
```

### 2. Dashboard analytics

```text
   CSV / Excel Upload
           |
           |
   MySQL-compatible DB
     (MySQL / TiDB)
           |
           v
      Python + Pandas
           |
           v
       Streamlit
           |
           v
   Plotly Visualisations
           |
           v
     NEXUS Dashboard
```

The dashboard can analyse uploaded files independently of a database connection. When database mode is used, it connects to the configured database and reads the available data for analysis.

## 🧰 Technology Stack

| Technology | Role |
|---|---|
| Python | Application logic and data processing |
| Streamlit | Interactive web dashboard |
| Pandas | Data loading, cleaning, and analysis |
| NumPy | Numerical operations |
| Plotly | Interactive data visualisations |
| MySQL | Relational database |
| TiDB Cloud | Cloud-hosted MySQL-compatible database |
| Apache Sqoop 1.4.7 | Relational database to Hadoop data transfer |
| Hadoop 2.7.7 | Big Data framework |
| HDFS | Distributed file storage |
| Docker | Containerisation |
| Git and GitHub | Version control and collaboration |
| Streamlit Community Cloud | Dashboard hosting |

## 📊 Dataset

The repository includes a sample gaming-log dataset in `gaming_logs.csv`.

The Big Data workflow was tested with **10,000 gaming log records**. The dashboard is not restricted to this sample: it can also load other CSV and Excel datasets, subject to the file format and available columns.

The exact fields depend on the dataset. Typical gaming-log attributes may include:

| Example field | Description |
|---|---|
| Player ID | Identifier for a player |
| Session ID | Identifier for a gaming session |
| Game Mode | Mode or category of gameplay |
| Score | Score recorded for a session or match |
| Duration | Length of a session |
| Timestamp | Date and time associated with an event |

These are illustrative field descriptions; the actual dataset schema is determined by the supplied file or database table.

## 🔄 Big Data Workflow

### Step 1 — Store structured gaming logs

Gaming activity records are stored in a relational database such as MySQL.

### Step 2 — Import data using Apache Sqoop

Apache Sqoop is used to connect to the relational database and import structured records into Hadoop.

### Step 3 — Store the imported data in HDFS

The imported records are stored in HDFS, demonstrating the Hadoop distributed-storage component of the workflow.

### Step 4 — Validate the import

The HDFS output is checked to confirm that the expected records were imported. The project workflow was validated against 10,000 gaming-log records.

> **Note:** The Sqoop/HDFS workflow is a Big Data ingestion and storage demonstration. The Streamlit dashboard is a separate analytics component and does not automatically read data from HDFS.

## 📈 NEXUS Analytics Dashboard

The dashboard is designed to make structured data easier to inspect and explore.

**Live application:** [https://online-gaming-log-analysis.streamlit.app/](https://online-gaming-log-analysis.streamlit.app/)

Dashboard capabilities include:

- Loading a CSV or Excel file.
- Connecting to a configured database.
- Viewing dataset dimensions and summary metrics.
- Identifying numeric, categorical, and date/time columns.
- Filtering records and exploring selected columns.
- Generating interactive visualisations.
- Reviewing column profiles and data-quality information.
- Searching records and exporting filtered data as CSV.

The dashboard is intended to be reusable with different datasets rather than being limited to one fixed gaming-log schema.

## 🚀 Getting Started

### Prerequisites

For the Docker-based dashboard setup:

- Git
- Docker Desktop on macOS or Windows, or Docker Engine with the Compose plugin on Linux

For running the dashboard directly with Python:

- Python 3.10–3.12
- pip

A running MySQL-compatible database is only required if you want to use database mode. File-upload mode can be used without a database.

The Hadoop/Sqoop component has its own environment under `hadoop-sqoop/`.

### 1. Clone the Repository

```bash
git clone https://github.com/amarkumar-32/online-gaming-log-analysis.git
cd online-gaming-log-analysis
```

### 2. Run with Docker

Create a private environment file from the example:

```bash
cp .env.example .env
```

Open `.env` and set a strong value for `MYSQL_ROOT_PASSWORD`. Do not commit this file.

Build and start the services:

```bash
docker compose up -d --build
```

Open the dashboard in your browser:

```text
http://localhost:8501
```

The local MySQL service is exposed on host port `3307`. Inside the Docker network, the application uses the MySQL service name and its container port.

Check the running containers:

```bash
docker compose ps
```

View service logs:

```bash
docker compose logs
```

Stop the services:

```bash
docker compose down
```

To remove the Docker volumes as well (this deletes persisted local database data):

```bash
docker compose down -v
```

### 3. Run with Python

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Start the dashboard:

```bash
streamlit run app.py
```

Streamlit will display a local URL, normally:

```text
http://localhost:8501
```

If you are using file-upload mode, you can upload a CSV or Excel file from the dashboard without configuring a database.

## 🗄️ Database Configuration

The dashboard supports a configured MySQL-compatible database connection. The local Docker setup uses MySQL, while the deployed application can use TiDB Cloud.

The connection settings are supplied through environment variables or Streamlit Secrets, depending on the environment.

| Setting | Purpose |
|---|---|
| `MYSQL_HOST` | Database hostname |
| `MYSQL_PORT` | Database port |
| `MYSQL_USER` | Database username |
| `MYSQL_PASSWORD` | Database password |
| `MYSQL_DATABASE` | Database name |

For the local Docker setup, use the values and service names defined by the repository's `.env.example` and `docker-compose.yml`.

For a cloud database, use the connection details supplied by the database provider. Ensure the database allows connections from the deployment environment and that TLS/SSL requirements are followed.

**Do not paste real credentials into this README, source code, screenshots, or public Git commits.**

## ☁️ Cloud Deployment

The NEXUS dashboard is deployed using Streamlit Community Cloud.

**Live URL:** [https://online-gaming-log-analysis.streamlit.app/](https://online-gaming-log-analysis.streamlit.app/)

The deployed dashboard uses a cloud database connection rather than depending on a MySQL server running on a personal computer.

General deployment process:

1. Push the application code to GitHub.
2. Connect the repository to Streamlit Community Cloud.
3. Select `app.py` as the application entry point.
4. Add the required database connection settings using the app's Secrets configuration.
5. Deploy the application and verify file-upload and database functionality.

Keep all credentials in the platform's Secrets configuration. Do not store them in the repository.

## 🗂️ Project Structure

```text
online-gaming-log-analysis/
│
├── hadoop-sqoop/       # Hadoop and Sqoop environment
├── results/            # Analysis outputs
├── scripts/            # Project utility scripts
│
├── app.py              # Streamlit dashboard
├── gaming_logs.csv     # Sample gaming-log dataset
├── requirements.txt    # Python dependencies
│
├── Dockerfile          # Dashboard container configuration
├── docker-compose.yml  # Local service orchestration
├── .env.example        # Example environment configuration
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## ✅ Validation and Results

The project work demonstrates:

- A sample gaming-log dataset containing 10,000 records.
- Import of the gaming-log records into HDFS using the Sqoop/Hadoop workflow.
- Validation of the imported record count.
- A Streamlit dashboard capable of loading uploaded datasets.
- Database connectivity for local and cloud database configurations.
- Interactive filtering, profiling, visualisation, and CSV export.

The Big Data workflow and dashboard are validated as separate components; the dashboard is not presented as an HDFS query interface.

## 🧯 Troubleshooting

### Dashboard does not start

Confirm that the virtual environment is active and dependencies are installed:

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Docker services are not running

Check service status:

```bash
docker compose ps
```

Inspect logs:

```bash
docker compose logs
```

### Database connection fails

Check the following:

- The database server is running.
- The hostname and port are correct for the environment.
- The username, password, and database name are correct.
- The database accepts connections from the machine or cloud service running the app.
- Any required TLS/SSL settings are configured.

### Port is already in use

If port `8501` or `3307` is already occupied, stop the other service or adjust the host-side port mapping in `docker-compose.yml`.

### Excel upload fails

Check that the required Excel-reading dependencies are installed from `requirements.txt`. If the problem continues, inspect the Streamlit terminal output for the specific missing package or file-format error.

### Sqoop import fails

Check that:

- The MySQL service is reachable from the Hadoop/Sqoop environment.
- The JDBC driver is available to Sqoop.
- The database, table, and credentials are correct.
- Hadoop services, including HDFS, have been configured and started.
- The database user has permission to read the source table.

## 🔐 Security Notes

- Never commit `.env` or other files containing secrets.
- Keep `.streamlit/secrets.toml` out of Git.
- Use `.env.example` only for placeholder configuration.
- Use strong, unique database passwords.
- Rotate any credential that has ever been exposed in a public repository.
- Restrict cloud database network access to trusted sources wherever possible.
- Avoid publishing connection strings, access tokens, or private infrastructure details.

## 🔮 Future Improvements

Possible extensions include:

- Scheduled ingestion of new gaming logs.
- Automated data validation and monitoring.
- More advanced player behaviour analysis.
- Time-series analysis of gaming activity.
- Player segmentation and clustering.
- Predictive analytics for player engagement and gaming trends.
- Integration with additional Big Data processing tools.
- A dashboard view for comparing multiple datasets over time.

## 🤝 Acknowledgements

Special thanks to **Amogh Poonakar** for his major development and implementation contributions.

- **Amar Kumar:** [GitHub Profile](https://github.com/amarkumar-32)
- **Amogh Poonakar:** [GitHub Profile](https://github.com/amoghpoonakar)
- **Amogh's project fork:** [online-gaming-log-analysis](https://github.com/amoghpoonakar/online-gaming-log-analysis)

---

<p align="center">
  <strong>NEXUS — Turning Gaming Logs into Meaningful Insights.</strong>
  <br>
  Built collaboratively with Python, Streamlit, MySQL, Apache Sqoop, and Hadoop.
</p>
