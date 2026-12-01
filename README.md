# ◈ NEXUS — Online Gaming Log Analysis

<p align="center">

**A Big Data project combining Apache Sqoop, Hadoop HDFS, MySQL, and Streamlit to explore and analyse online gaming activity logs.**

</p>

<p align="center">

[Live Dashboard](https://online-gaming-log-analysis.streamlit.app/) · [GitHub Repository](https://github.com/amarkumar-32/online-gaming-log-analysis) · [Amogh's Fork](https://github.com/amoghpoonakar/online-gaming-log-analysis)

</p>

---

## 👥 Project Contributors

NEXUS was developed collaboratively, with significant contributions from both contributors.

| Contributor | Contributions | GitHub |
|---|---|---|
| **Amogh Poonakar** | Major development and implementation contributions | [@amoghpoonakar](https://github.com/amoghpoonakar) |
| **Amar Kumar** | Project development, integration, documentation, deployment, and project maintenance | [@amarkumar-32](https://github.com/amarkumar-32) |

Special thanks to **Amogh Poonakar** for his substantial contribution to bringing this project to life.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Project Objectives](#-project-objectives)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Dataset](#-dataset)
- [Big Data Processing Workflow](#-big-data-processing-workflow)
- [Dashboard](#-dashboard)
- [Run the Project Locally](#-run-the-project-locally)
- [Environment Configuration](#-environment-configuration)
- [Cloud Deployment](#-cloud-deployment)
- [Project Structure](#-project-structure)
- [Results and Validation](#-results-and-validation)
- [Troubleshooting](#-troubleshooting)
- [Future Enhancements](#-future-enhancements)
- [Contributors](#-contributors)

---

## 🎮 Overview

Online gaming platforms generate large volumes of activity logs containing information about players, matches, game modes, scores, session activity, and other gameplay events.

Analysing these logs can help identify player behaviour, understand gaming trends, compare game modes, and discover useful patterns in gaming activity.

**NEXUS — Online Gaming Log Analysis** is a project designed to demonstrate a Big Data ingestion workflow alongside an interactive data analytics dashboard.

The project combines:

- **MySQL** for storing structured gaming log data.
- **Apache Sqoop** for transferring relational data into Hadoop.
- **Hadoop HDFS** for distributed storage.
- **Python and Streamlit** for interactive data exploration and visualisation.
- **Plotly** for interactive charts and analytics.

The project also includes a flexible dashboard that can work with uploaded CSV/Excel datasets or a configured database connection.

## 🎯 Project Objectives

1. Understand how gaming activity data can be stored and analysed.
2. Demonstrate relational database integration with a Big Data ecosystem.
3. Use Apache Sqoop to import structured data into Hadoop HDFS.
4. Explore how distributed storage fits into a data processing workflow.
5. Build an interactive dashboard for analysing datasets.
6. Present meaningful statistics and visual insights through an accessible interface.

## ✨ Key Features

### Big Data Pipeline

- Relational data storage using MySQL.
- Data ingestion using Apache Sqoop.
- Hadoop HDFS integration.
- Structured gaming log import and validation.
- A containerised Hadoop and Sqoop environment.

### Interactive Analytics Dashboard

- Upload CSV and Excel files.
- Connect to a configured MySQL-compatible database.
- Automatic detection of numeric, categorical, and date columns.
- Interactive filters for exploring datasets.
- Dynamic KPI cards.
- Interactive Plotly visualisations.
- Column-level data profiling.
- Searchable data table.
- CSV export.
- Data-quality checks for missing and other problematic values.

### Application Experience

- Dark, modern NEXUS interface.
- Interactive analytics layout.
- Configurable database connection.
- Local execution and cloud deployment support.

## 🏗️ System Architecture

The project has two related components: the Big Data ingestion pipeline and the interactive analytics dashboard.

### 1. Big Data ingestion pipeline

```text
       MySQL Database
              |
              |
        Apache Sqoop
              |
              |
         Hadoop HDFS
              |
              |
       Distributed Storage
```

### 2. Interactive analytics dashboard

```text
       CSV / Excel Files
              |
              |
       MySQL / TiDB Cloud
              |
              |
       Python + Pandas
              |
              |
        Streamlit App
              |
              |
      Plotly Visualisations
              |
              |
       NEXUS Dashboard
```

The dashboard is a separate analytics interface. It does not directly query HDFS; the Sqoop/Hadoop workflow demonstrates the Big Data ingestion and storage component.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and data processing |
| Streamlit | Interactive dashboard |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Plotly | Interactive visualisations |
| MySQL | Relational database |
| TiDB Cloud | Cloud database deployment |
| Apache Sqoop 1.4.7 | Relational database to Hadoop data transfer |
| Hadoop 2.7.7 | Distributed storage ecosystem |
| HDFS | Distributed file storage |
| Docker | Containerisation |
| Git and GitHub | Version control and collaboration |
| Streamlit Community Cloud | Dashboard hosting |

## 📊 Dataset

The project uses sample online gaming log data containing records of gaming activity.

The sample dataset includes **10,000 gaming log records** used for the ingestion and validation workflow.

The dashboard is not restricted to this sample dataset. Users can upload their own CSV or Excel files or connect a compatible database.

Example data fields may include:

| Field | Description |
|---|---|
| Player ID | Unique player identifier |
| Game Mode | Gaming mode |
| Session ID | Gaming session identifier |
| Score | Player score |
| Duration | Session duration |
| Timestamp | Date and time of activity |

*The exact columns depend on the dataset being analysed.*

## ⚙️ Big Data Processing Workflow

### Step 1 — Data Storage

Gaming log records are stored in a relational database.

### Step 2 — Data Import Using Apache Sqoop

Apache Sqoop is used to transfer structured data from MySQL into Hadoop HDFS.

Sqoop provides a bridge between relational databases and the Hadoop ecosystem.

### Step 3 — Distributed Storage

The imported data is stored in HDFS, demonstrating the use of Hadoop's distributed storage system.

### Step 4 — Validation

The imported data is checked to verify that the expected records have reached HDFS.

The project workflow validated the import of 10,000 gaming log records.

## 📈 Dashboard

The NEXUS dashboard provides an interactive environment for exploring gaming data and other structured datasets.

**Live application:** [Open NEXUS Dashboard](https://online-gaming-log-analysis.streamlit.app/)

### Dashboard capabilities

- Dataset upload and database connectivity.
- Automatic column detection.
- Key performance indicators.
- Dynamic charts and visualisations.
- Data filtering and exploration.
- Column profiling.
- Searchable records.
- CSV export.
- Data-quality analysis.

The dashboard is designed to be reusable with different datasets rather than being limited to one fixed gaming-log schema.

## 🚀 Run the Project Locally

### Prerequisites

Recommended:

- Git
- Docker Desktop
- Python 3.10–3.12 if running without Docker

For the optional Hadoop/Sqoop environment, Docker is also used to build the required image.

### 1. Clone the repository

```bash
git clone https://github.com/amarkumar-32/online-gaming-log-analysis.git
```

### 2. Navigate into the project

```bash
cd online-gaming-log-analysis
```

### 3. Run using Docker

Create your local environment file:

```bash
cp .env.example .env
```

Edit `.env` and configure a strong database password.

Build and start the application:

```bash
docker compose up -d --build
```

Open the dashboard:

```text
http://localhost:8501
```

The local MySQL database is exposed on host port `3307`.

To stop the containers:

```bash
docker compose down
```

### 4. Run without Docker

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the dashboard:

```bash
streamlit run app.py
```

The dashboard can be used in file-upload mode without a database.

## 🔐 Environment Configuration

Database connection settings can be configured through environment variables.

| Variable | Description |
|---|---|
| `MYSQL_HOST` | Database host |
| `MYSQL_PORT` | Database port |
| `MYSQL_USER` | Database username |
| `MYSQL_PASSWORD` | Database password |
| `MYSQL_DATABASE` | Database name |

For local Docker execution, the project uses the values configured in `.env` and `docker-compose.yml`.

**Security recommendations:**

- Never commit `.env` files.
- Never publish database passwords or access tokens.
- Use `.env.example` as a template, without real credentials.
- Use Streamlit Secrets for cloud deployment.
- Restrict database network access to trusted sources.

## ☁️ Cloud Deployment

The NEXUS dashboard is deployed using Streamlit Community Cloud.

**Live URL:** [https://online-gaming-log-analysis.streamlit.app/](https://online-gaming-log-analysis.streamlit.app/)

The deployed application uses a cloud database connection rather than relying on a locally running MySQL instance.

### Deployment overview

1. Push the project to GitHub.
2. Connect the repository to Streamlit Community Cloud.
3. Select `app.py` as the application entry point.
4. Configure the database credentials through Streamlit Secrets.
5. Deploy and verify the application.

Never place database credentials directly inside the source code or README.

## 📁 Project Structure

```text
online-gaming-log-analysis/
│
├── hadoop-sqoop/
│   └── Hadoop and Sqoop environment
│
├── results/
│   └── Analysis outputs
│
├── scripts/
│   └── Data loading and utility scripts
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── app.py
├── gaming_logs.csv
├── requirements.txt
└── README.md
```

## ✅ Results and Validation

The project demonstrates the following:

- Successful ingestion of 10,000 gaming log records through the Sqoop/HDFS workflow.
- Validation of imported records in HDFS.
- Database connectivity for dashboard-based analytics.
- Interactive visualisation and filtering of structured datasets.
- Local execution through Docker and Python environments.
- Cloud deployment of the Streamlit dashboard.

## 🧰 Troubleshooting

### Dashboard does not start

Check that dependencies are installed:

```bash
pip install -r requirements.txt
```

Then run:

```bash
streamlit run app.py
```

### Database connection fails

Check:

- Whether the database server is running.
- Whether the host and port are correct.
- Whether the database credentials are valid.
- Whether the cloud database allows connections from the deployment environment.

### Docker containers are not running

Check container status:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs app
```

### Port already in use

Check whether another process is using port `8501` or `3307`. If necessary, change the host-side port mapping in `docker-compose.yml`.

### Sqoop import fails

Check:

- Whether MySQL is reachable from the Hadoop environment.
- Whether the JDBC driver is available.
- Whether Hadoop services are running.
- Whether the database and table names are correct.
- Whether the database user has the required permissions.

## 🔮 Future Enhancements

Potential improvements include:

- Automated gaming log ingestion.
- Scheduled data imports.
- More advanced player behaviour analytics.
- Time-series analysis of gaming activity.
- Player segmentation and clustering.
- Predictive analytics for gaming trends.
- Improved data-quality reporting.
- Integration with additional Big Data processing tools.

## 🤝 Contributors

This project is maintained collaboratively.

- **Amar Kumar** — [GitHub Profile](https://github.com/amarkumar-32)
- **Amogh Poonakar** — [GitHub Profile](https://github.com/amoghpoonakar)

Amogh's fork of the repository is available here:

[https://github.com/amoghpoonakar/online-gaming-log-analysis](https://github.com/amoghpoonakar/online-gaming-log-analysis)

Contributions, suggestions, and improvements are welcome.

---

<p align="center">

**NEXUS — Turning Gaming Logs into Meaningful Insights.**

Built with Python, Streamlit, MySQL, Apache Sqoop, and Hadoop.

</p>
