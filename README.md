# ◈ NEXUS — Online Gaming Log Analysis

### A Universal Data Intelligence & Big Data Analytics Platform

\<p align="center">
&#x20; \<strong>Explore. Analyze. Visualize. Understand.\</strong>
\</p>

\<p align="center">
&#x20; An interactive analytics platform that transforms raw gaming logs and structured datasets into meaningful insights using Python, Streamlit, MySQL, Apache Hadoop and Apache Sqoop.
\</p>

\<p align="center">
&#x20; \<a href="[https://online-gaming-log-analysis.streamlit.app/](https://online-gaming-log-analysis.streamlit.app/)">🚀 Live Demo\</a> •
&#x20; \<a href="[https://github.com/amarkumar-32/online-gaming-log-analysis](https://github.com/amarkumar-32/online-gaming-log-analysis)">📂 Source Code\</a> •
&#x20; \<a href="#-getting-started">Getting Started\</a> •
&#x20; \<a href="#-contributing">Contributing\</a>
\</p>

---

## 🚀 Live Application

**Try NEXUS here:**

[https://online-gaming-log-analysis.streamlit.app/](https://online-gaming-log-analysis.streamlit.app/)

NEXUS is designed to be more than a gaming analytics dashboard. It can also be used as a general-purpose data exploration tool for structured CSV, Excel and MySQL datasets.

No programming knowledge is required to explore a dataset through the dashboard.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Technology Stack](#-technology-stack)
- [Sample Dataset](#-sample-dataset)
- [Getting Started](#-getting-started)
- [Using Your Own Dataset](#-using-your-own-dataset)
- [Database Configuration](#-database-configuration)
- [Cloud Deployment](#-cloud-deployment)
- [Apache Hadoop and Sqoop](#-apache-hadoop-and-sqoop)
- [Project Structure](#-project-structure)
- [Troubleshooting](#-troubleshooting)
- [Security](#-security)
- [Future Improvements](#-future-improvements)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Project Overview

Online gaming platforms generate large amounts of gameplay data, including player activity, match statistics, scores, kills, deaths, game modes and timestamps.

Analyzing this information manually becomes difficult as datasets grow.

**NEXUS — Online Gaming Log Analysis** addresses this problem through a data engineering and analytics workflow.

The project demonstrates how data can be:

1. Stored in a relational database.
2. Imported into a distributed storage environment using Apache Sqoop.
3. Stored and managed through Hadoop Distributed File System (HDFS).
4. Explored through an interactive analytics dashboard.
5. Connected to a cloud-hosted database for public application access.

The dashboard also supports user-provided datasets, making it useful beyond the original gaming use case.

### Main objectives

- Demonstrate a practical Big Data ingestion workflow.
- Understand database-to-Hadoop data transfer.
- Explore and analyze structured datasets.
- Generate interactive visualizations without writing SQL or Python.
- Provide a reusable analytics interface.
- Deploy a database-connected analytics application to the cloud.

---

## ✨ Key Features

### 1. Universal Dataset Support

Upload your own structured datasets and explore them immediately.

Supported formats:

- CSV (`.csv`)
- Excel (`.xlsx`)
- Excel 97–2003 (`.xls`), where supported by the installed dependencies
- MySQL database tables

The application automatically identifies numeric, categorical and date-related columns.

### 2. Interactive Analytics Dashboard

Generate visualizations using different chart types:

| Visualization | Purpose                     |
| ------------- | --------------------------- |
| Bar Chart     | Compare categories          |
| Line Chart    | Analyze trends              |
| Area Chart    | Observe cumulative patterns |
| Scatter Plot  | Identify relationships      |
| Histogram     | Understand distributions    |
| Box Plot      | Analyze spread and outliers |
| Pie Chart     | Compare proportions         |
| Heatmap       | Explore correlations        |

Charts are interactive and powered by Plotly.

### 3. Automatic Column Profiling

Understand your dataset through automatically generated column information.

Includes:

- Data type identification
- Unique value counts
- Missing value analysis
- Numeric summaries
- Categorical summaries
- Date column identification

### 4. Dynamic Data Filtering

Explore datasets using automatically generated filters.

Filter supported columns by their available values and examine specific subsets of records.

### 5. Data Grid

- Browse records in an interactive table.
- Search through the dataset.
- Examine filtered results.
- Export data as CSV.

### 6. Data Quality Analysis

Identify common data quality issues, including:

- Missing values
- Duplicate records
- Column-level statistics
- Potential data inconsistencies

### 7. Database Connectivity

Connect the dashboard to:

- Local MySQL
- Dockerized MySQL
- TiDB Cloud using the MySQL-compatible connection interface

Database credentials are configured separately from the application source code.

### 8. Cyber-Inspired Interface

NEXUS uses a futuristic data intelligence interface featuring:

- Dark navy background
- Cyan holographic highlights
- Amber and violet accents
- Interactive dashboard components
- Responsive analytics layout

---

## 🏗️ System Architecture

The project contains two connected workflows: a Big Data ingestion demonstration and a flexible analytics application.

### Big Data ingestion workflow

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
              |
              |
      Export / Data Access
              |
              |
       Analytics Dataset
```

### Analytics application workflow

```text
     User Dataset / MySQL / TiDB
                 |
                 |
           Data Loading
                 |
                 |
       Python + Pandas
                 |
                 |
       Automatic Profiling
                 |
                 |
        Data Processing
                 |
                 |
       Plotly Visualizations
                 |
                 |
        Streamlit Dashboard
                 |
                 |
           User Insights
```

**Important:** The Hadoop/Sqoop workflow is a separate ingestion component. The Streamlit dashboard currently reads from MySQL-compatible databases or uploaded files; it does not directly execute Hadoop jobs or query HDFS.

---

## 🛠️ Technology Stack

| Technology                | Purpose                          |
| ------------------------- | -------------------------------- |
| Python                    | Application development          |
| Streamlit                 | Interactive dashboard            |
| Pandas                    | Data manipulation                |
| NumPy                     | Numerical operations             |
| Plotly                    | Interactive visualizations       |
| SQLAlchemy                | Database connectivity            |
| PyMySQL                   | MySQL-compatible database driver |
| MySQL 8                   | Relational database              |
| TiDB Cloud                | Hosted MySQL-compatible database |
| Apache Hadoop 2.7.7       | Distributed storage environment  |
| HDFS                      | Distributed file storage         |
| Apache Sqoop 1.4.7        | Database-to-Hadoop data transfer |
| Docker                    | Containerization                 |
| Git & GitHub              | Version control                  |
| Streamlit Community Cloud | Application deployment           |

---

## 📊 Sample Dataset

The repository includes a sample gaming dataset:

`gaming_logs.csv`

It contains approximately **10,000 gaming log records**.

### Dataset schema

| Column           | Description            |
| ---------------- | ---------------------- |
| `log_id`         | Unique log identifier  |
| `player_id`      | Player identifier      |
| `game_name`      | Name of the game       |
| `event_type`     | Type of gameplay event |
| `kills`          | Number of kills        |
| `deaths`         | Number of deaths       |
| `score`          | Player score           |
| `match_duration` | Match duration         |
| `game_mode`      | SOLO, DUO or SQUAD     |
| `event_date`     | Event timestamp        |

### Example analysis questions

- Which game mode has the highest number of records?
- What is the average player score?
- How are kills and deaths distributed?
- Which game events occur most frequently?
- How do gaming activities change over time?
- Are there relationships between match duration and score?

The included dataset is intended for demonstration and experimentation.

---

## 💻 Getting Started

There are two ways to run NEXUS locally.

### Option 1: Run using Docker (Recommended)

**Prerequisites**

- Docker Desktop (Windows/macOS) or Docker Engine with Docker Compose (Linux)
- Git

#### Step 1. Clone the repository

```bash
git clone https://github.com/amarkumar-32/online-gaming-log-analysis.git

cd online-gaming-log-analysis
```

#### Step 2. Create your environment file

```bash
cp .env.example .env
```

Open `.env` and set your own strong database password:

```dotenv
MYSQL_ROOT_PASSWORD=your_strong_private_password
```

Never upload this file to GitHub.

#### Step 3. Start the application

```bash
docker compose up -d --build
```

Docker Compose starts:

- MySQL database
- NEXUS Streamlit dashboard

#### Step 4. Open the dashboard

Visit:

[http://localhost:8501](http://localhost:8501)

#### Step 5. Stop the application

```bash
docker compose down
```

To also delete the persistent MySQL database volume:

```bash
docker compose down -v
```

**Warning:** The `-v` option deletes the database volume and its stored data.

---

### Option 2: Run directly using Python

**Prerequisites**

- Python 3.10–3.12 (Python 3.12 is used by the Docker image)
- pip

#### Step 1. Clone the repository

```bash
git clone https://github.com/amarkumar-32/online-gaming-log-analysis.git

cd online-gaming-log-analysis
```

#### Step 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS/Linux**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\activate
```

#### Step 3. Install dependencies

```bash
pip install -r requirements.txt
```

#### Step 4. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

[http://localhost:8501](http://localhost:8501)

You can immediately use the CSV/Excel upload option without configuring a database.

---

## 📁 Using Your Own Dataset

NEXUS is designed to work with different structured datasets.

### Method 1: Upload a file

1. Launch NEXUS.
2. Select **Upload CSV / Excel** in the sidebar.
3. Upload your dataset.
4. Explore the automatically detected columns.
5. Apply filters.
6. Generate visualizations.
7. Download filtered data as CSV.

### Method 2: Connect a MySQL database

Configure the database connection using environment variables or Streamlit secrets.

```toml
MYSQL_HOST = "127.0.0.1"
MYSQL_PORT = "3307"
MYSQL_USER = "root"
MYSQL_PASSWORD = "your_private_password"
MYSQL_DATABASE = "gaming_db"
```

These are example local settings. Replace them with your own database configuration.

### Method 3: Load CSV/Excel files into MySQL

Create a folder named `dataset` in the project root.

Place your CSV or Excel files inside it.

For Docker:

```bash
docker compose exec app python scripts/load_csv_to_mysql.py /app/dataset
```

Without Docker:

```bash
python scripts/load_csv_to_mysql.py dataset/
```

Each file is loaded as a table named after the file. For example:

`gaming_logs.csv` → `gaming_logs`

The loader does not overwrite existing tables by default. Use `--replace` when you intentionally want to replace a table.

---

## 🗄️ Database Configuration

The application reads the following environment variables:

| Variable         | Local default | Description       |
| ---------------- | ------------- | ----------------- |
| `MYSQL_HOST`     | `127.0.0.1`   | Database host     |
| `MYSQL_PORT`     | `3307`        | Database port     |
| `MYSQL_USER`     | `root`        | Database username |
| `MYSQL_PASSWORD` | Required      | Database password |
| `MYSQL_DATABASE` | `gaming_db`   | Database name     |

The Docker Compose configuration uses the internal MySQL service hostname and container port.

### TiDB Cloud integration

NEXUS can connect to a hosted TiDB Cloud database through its MySQL-compatible interface.

To configure your own cloud connection:

1. Create a TiDB Cloud Starter or other suitable cluster.
2. Create a database.
3. Import your dataset into the database.
4. Obtain the connection host, port, username and password.
5. Open your Streamlit Cloud application's settings.
6. Add the database credentials under Secrets.

Example:

```toml
MYSQL_HOST = "your_tidb_host"
MYSQL_PORT = "4000"
MYSQL_USER = "your_tidb_username"
MYSQL_PASSWORD = "your_tidb_password"
MYSQL_DATABASE = "gaming_db"
```

NEXUS enables verified TLS for non-local database connections.

**Network access:** Configure your database's authorized network rules to permit connections from your deployment environment. Avoid unrestricted public access whenever possible.

---

## ☁️ Cloud Deployment

The application is deployed using Streamlit Community Cloud.

**Live application:**

[https://online-gaming-log-analysis.streamlit.app/](https://online-gaming-log-analysis.streamlit.app/)

### Deploy your own instance

1. Fork this repository.
2. Sign in to Streamlit Community Cloud.
3. Create a new application.
4. Select your forked repository.
5. Set the entry point to `app.py`.
6. Deploy the application.
7. Configure database credentials in the application's Secrets settings if using a remote database.

For a cloud-hosted database, configure the database network access rules and TLS settings correctly.

**Note:** A local MySQL database running on your computer is not automatically accessible to a cloud deployment. Use a hosted database for cloud database connectivity. CSV/Excel upload can be used independently.

---

## 🐘 Apache Hadoop and Sqoop

This project also includes a Hadoop and Sqoop environment to demonstrate database-to-HDFS ingestion.

### Included components

- Hadoop 2.7.7
- Apache Sqoop 1.4.7
- HDFS configuration files
- Docker build configuration

### Build the Hadoop/Sqoop image

From the project root:

```bash
docker build -t hadoop-sqoop ./hadoop-sqoop
```

The image provides the Hadoop and Sqoop tools. It does not automatically start HDFS. The NameNode and DataNode must be configured and started separately.

### Typical Sqoop import workflow

The following is a reproducible command template. Replace the connection details and ensure the MySQL JDBC driver is available in the Sqoop environment.

```bash
sqoop import \
  --connect "jdbc:mysql://MYSQL_HOST:3306/gaming_db" \
  --username MYSQL_USER \
  -P \
  --table gaming_logs \
  --target-dir /gaming_logs \
  --num-mappers 1
```

The `-P` option prompts for the database password rather than exposing it in the command.

### Verify imported HDFS data

```bash
hdfs dfs -ls /gaming_logs
```

Check the number of imported records:

```bash
hdfs dfs -cat /gaming_logs/part-m-00000 | wc -l
```

The sample project workflow successfully imported 10,000 gaming records into HDFS.

**Important:** The command above is a template for reproducing the workflow, not a record of the exact original command used during development. Configure network access, JDBC drivers and HDFS services for your environment.

---

## 📂 Project Structure

```text
online-gaming-log-analysis/
│
├── app.py
│
├── gaming_logs.csv
│
├── scripts/
│   └── load_csv_to_mysql.py
│
├── hadoop-sqoop/
│   ├── Dockerfile
│   └── Hadoop/Sqoop configuration files
│
├── results/
│   └── game_mode_summary.csv
│
├── dataset/
│   └── Your CSV/Excel files
│
├── .streamlit/
│   └── secrets.toml          # Private; never commit
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

The `dataset/` directory is intended for user-provided files. Create it when needed.

---

## 🔧 Troubleshooting

### 1. MySQL connection failed

Check whether the database container is running:

```bash
docker compose ps
```

Check database logs:

```bash
docker compose logs mysql
```

Verify your database credentials in `.env`.

### 2. Port 8501 is already in use

Another application may already be using Streamlit's default port.

Run:

```bash
streamlit run app.py --server.port 8502
```

### 3. Port 3307 is already in use

Change the host-side port mapping in `docker-compose.yml`.

### 4. Excel upload fails

Ensure the required Excel dependencies are installed:

```bash
pip install openpyxl xlrd
```

### 5. TiDB Cloud connection fails

Verify:

- Hostname and port
- Username and password
- Database name
- Public endpoint status
- Authorized network rules
- TLS configuration

### 6. Hadoop or Sqoop command not found

Make sure you are executing the command inside the configured Hadoop/Sqoop environment and that the required binaries are available in your `PATH`.

### 7. HDFS is in safe mode

Check:

```bash
hdfs dfsadmin -safemode get
```

If the NameNode is healthy and you are ready to accept writes:

```bash
hdfs dfsadmin -safemode leave
```

---

## 🔐 Security

Please follow these practices when using or deploying NEXUS:

- Never commit `.env` files.
- Never commit `.streamlit/secrets.toml`.
- Never hardcode database passwords in Python files.
- Use strong, unique database credentials.
- Use verified TLS for remote database connections.
- Restrict database network access to trusted sources.
- Do not expose database root credentials in production.
- Rotate credentials immediately if they are accidentally published.

The `.env.example` file contains placeholders only and can safely be committed.

---

## 🚧 Future Improvements

Potential directions for extending NEXUS:

- Apache Spark integration for distributed processing.
- Direct HDFS data exploration.
- Real-time gaming event ingestion using Apache Kafka.
- Advanced log anomaly detection.
- More data-quality validation rules.
- Scheduled ETL workflows.
- User authentication and access control.
- Automated analytics report generation.
- Additional database integrations.
- Performance optimization for larger datasets.

---

## 🤝 Contributing

Contributions, ideas and bug reports are welcome!

To contribute:

1. Fork this repository.
2. Create a new branch.

```bash
git checkout -b feature/your-feature-name
```

3. Make your changes.
4. Test your changes locally.
5. Commit your work.

```bash
git add .
git commit -m "Add: describe your changes"
```

6. Push your branch.

```bash
git push origin feature/your-feature-name
```

7. Open a Pull Request describing your changes.

For major changes, open an issue first to discuss the proposed improvement.

---

## 📜 License

No open-source license has currently been specified for this repository.

If you intend to permit reuse, modification and redistribution, consider adding an MIT License file and updating this section accordingly.

---

## 👨‍💻 Author

**Amar Kumar**

GitHub: [https://github.com/amarkumar-32](https://github.com/amarkumar-32)

Project: [NEXUS — Online Gaming Log Analysis](https://github.com/amarkumar-32/online-gaming-log-analysis)

Live Demo: [https://online-gaming-log-analysis.streamlit.app/](https://online-gaming-log-analysis.streamlit.app/)

---

\<p align="center">   \<strong>◈ NEXUS — Turning Data Into Intelligence.\</strong> \</p>

\<p align="center">   Built with Python, Big Data Technologies and a passion for analytics. \</p>
