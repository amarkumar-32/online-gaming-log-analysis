# ◈ NEXUS — Online Gaming Log Analysis

## 👥 Project Contributors

This project was developed collaboratively, with significant contributions from **Amogh Poonakar**.

- **Amogh Poonakar** — Major development and implementation contributions.
  - GitHub: [@amoghpoonakar](https://github.com/amoghpoonakar)
- **Amar Kumar** — Project development, integration, documentation, deployment, and project maintenance.

Both contributors contributed to bringing this project to completion.



### A Universal Data Intelligence & Big Data Analytics Platform

**Explore. Analyze. Visualize. Understand.**

NEXUS is an interactive analytics platform that turns gaming logs and other structured datasets into useful insights. It combines Python, Streamlit, MySQL-compatible databases, Apache Hadoop, and Apache Sqoop in a practical data engineering and analytics project.

**Live Demo:** https://online-gaming-log-analysis.streamlit.app/  
**Source Code:** https://github.com/amarkumar-32/online-gaming-log-analysis

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Sample Dataset](#sample-dataset)
- [Run NEXUS Locally](#run-nexus-locally)
  - [Using Python](#option-1-run-using-python)
  - [Using Docker](#option-2-run-using-docker)
- [Use Your Own Dataset](#use-your-own-dataset)
- [Database Configuration](#database-configuration)
- [Cloud Deployment](#cloud-deployment)
- [Hadoop and Sqoop Workflow](#hadoop-and-sqoop-workflow)
- [Repository Structure](#repository-structure)
- [Troubleshooting](#troubleshooting)
- [Security Notes](#security-notes)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## Project Overview

Online gaming platforms produce gameplay data such as player activity, match statistics, scores, kills, deaths, game modes, and event timestamps. As these datasets grow, manually exploring them becomes difficult.

NEXUS demonstrates a workflow for storing, importing, exploring, and visualizing structured data.

The project has two related but distinct parts:

1. **Big Data ingestion:** MySQL data can be imported into Hadoop Distributed File System (HDFS) using Apache Sqoop.
2. **Interactive analytics:** The Streamlit application can explore uploaded CSV/Excel files or data stored in a MySQL-compatible database.

The dashboard is designed to be reusable with structured datasets beyond gaming logs.

## Features

### Universal dataset input

- Upload CSV files.
- Upload Excel files (`.xlsx`; `.xls` may require the appropriate optional dependency).
- Connect to a MySQL-compatible database.
- Automatically identify numeric, categorical, and date-like columns.

### Interactive visualizations

Create charts with Plotly:

| Chart | Typical use |
|---|---|
| Bar | Compare categories |
| Line | Explore trends |
| Area | View changes over time |
| Scatter | Examine relationships |
| Histogram | Inspect distributions |
| Box | Explore spread and outliers |
| Pie | Compare proportions |
| Heatmap | Explore numeric correlations |

Available charts depend on the selected columns and their data types.

### Data exploration and profiling

- Inspect rows in a data grid.
- Apply filters to supported columns.
- View column types and unique-value counts.
- Inspect missing values and summary statistics.
- Review data-quality information.
- Export the displayed/filtered data as CSV.

### Database connectivity

The application supports local MySQL and compatible hosted databases such as TiDB Cloud. Remote database connections use TLS verification.

### NEXUS interface

The dashboard uses a dark, cyber-inspired visual style with cyan highlights and contrasting accent colours.

## Architecture

NEXUS contains two workflows. The Hadoop/Sqoop workflow is not automatically launched by the Streamlit dashboard.

### 1. Big Data ingestion workflow

```text
MySQL Database
      |
      v
 Apache Sqoop
      |
      v
 Hadoop HDFS
      |
      v
Export / Data Access
      |
      v
Analytics Dataset
```

### 2. Dashboard workflow

```text
CSV / Excel Upload       MySQL-compatible Database
         |                         |
         +------------+------------+
                      |
                      v
                Data Loading
                      |
                      v
                Python / Pandas
                      |
                      v
             Profiling and Filtering
                      |
                      v
              Plotly Visualizations
                      |
                      v
              Streamlit Dashboard
```

**Scope note:** The current Streamlit application reads uploaded files or database tables. It does not directly submit Hadoop jobs or query HDFS. The Hadoop/Sqoop component demonstrates a separate database-to-HDFS ingestion workflow.

## Technology Stack

| Technology | Role |
|---|---|
| Python | Application development |
| Streamlit | Interactive web application |
| Pandas | Data loading and manipulation |
| NumPy | Numerical operations |
| Plotly | Interactive charts |
| SQLAlchemy | Database connection management |
| PyMySQL | MySQL protocol driver |
| MySQL | Relational database |
| TiDB Cloud | Hosted MySQL-compatible database |
| Apache Hadoop / HDFS | Distributed storage |
| Apache Sqoop | Relational database-to-Hadoop import |
| Docker | Containerization |
| Git and GitHub | Version control |
| Streamlit Community Cloud | Application hosting |

## Sample Dataset

The repository includes `gaming_logs.csv`, containing approximately 10,000 sample gaming-log records.

| Column | Description |
|---|---|
| `log_id` | Unique log identifier |
| `player_id` | Player identifier |
| `game_name` | Game name |
| `event_type` | Gameplay event type |
| `kills` | Number of kills |
| `deaths` | Number of deaths |
| `score` | Player score |
| `match_duration` | Match duration |
| `game_mode` | Game mode, such as SOLO, DUO, or SQUAD |
| `event_date` | Event date/time |

Example questions to explore:

- Which game mode has the most records?
- What is the average score?
- How are kills and deaths distributed?
- Which event types occur most often?
- How does activity change over time?
- Is match duration related to score?

The included data is for demonstration and experimentation, not a representation of real player behaviour.

---

## Run NEXUS Locally

You can run the dashboard with Python. Use Docker if you also want to run the containerized database setup included in the repository.

### Prerequisites

For the Python setup:

- Git
- Python version supported by the dependencies in `requirements.txt`
- pip

For the Docker setup:

- Git
- Docker Desktop or Docker Engine
- Docker Compose

### Option 1: Run using Python

#### 1. Clone the repository

```bash
git clone https://github.com/amarkumar-32/online-gaming-log-analysis.git
cd online-gaming-log-analysis
```

#### 2. Create and activate a virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

#### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

#### 4. Start the dashboard

```bash
streamlit run app.py
```

Open the local URL printed in the terminal. It is usually:

http://localhost:8501

You can use the CSV/Excel upload option without configuring a database.

### Option 2: Run using Docker

The repository includes a Docker Compose setup for the application and MySQL database. Review `docker-compose.yml` before running it so you understand the services, ports, and persistent volumes it creates.

#### 1. Clone the repository

```bash
git clone https://github.com/amarkumar-32/online-gaming-log-analysis.git
cd online-gaming-log-analysis
```

#### 2. Create your private environment file

```bash
cp .env.example .env
```

Edit `.env` and set a strong password:

```dotenv
MYSQL_ROOT_PASSWORD=replace_with_a_strong_private_password
```

Do not commit or share `.env`.

#### 3. Build and start the services

```bash
docker compose up -d --build
```

#### 4. Open the dashboard

http://localhost:8501

#### 5. Inspect or stop the services

```bash
docker compose ps
docker compose logs
docker compose down
```

To remove the Compose volumes as well:

```bash
docker compose down -v
```

**Warning:** `docker compose down -v` deletes the persistent database volume and its data. Use it only when you intentionally want to remove that data.

---

## Use Your Own Dataset

### Method 1: Upload a file

1. Open NEXUS.
2. Select **Upload CSV / Excel** in the sidebar.
3. Choose a CSV or supported Excel file.
4. Explore the detected columns.
5. Apply available filters.
6. Choose columns for a visualization.
7. Export the displayed data as CSV if needed.

For best results, use a file with a header row and consistent column types. Very large files may require more memory than the hosting environment provides.

### Method 2: Connect a database

Configure the database connection with the environment variables or Streamlit secrets described below. Select the database source in the dashboard and choose an available table.

### Method 3: Load files into MySQL

The repository includes `scripts/load_csv_to_mysql.py` for loading supported files into MySQL. Check the script's command-line help before using it:

```bash
python scripts/load_csv_to_mysql.py --help
```

For a local Python environment, a typical invocation is:

```bash
python scripts/load_csv_to_mysql.py path/to/your_dataset_folder
```

If using Docker, the file must be available inside the container. The exact service name and mount path depend on `docker-compose.yml`; check those values before running a container command.

The loader's overwrite behaviour and supported file formats are determined by the script. Back up important tables before replacing data.

---

## Database Configuration

The application reads these settings:

| Setting | Purpose |
|---|---|
| `MYSQL_HOST` | Database hostname |
| `MYSQL_PORT` | Database port |
| `MYSQL_USER` | Database username |
| `MYSQL_PASSWORD` | Database password |
| `MYSQL_DATABASE` | Database name |

For a local MySQL setup, the host and port depend on your installation and Docker port mapping. For example, a local Docker mapping may expose MySQL on `127.0.0.1:3307`.

### Local Streamlit secrets

You can create `.streamlit/secrets.toml` for local Streamlit development:

```toml
MYSQL_HOST = "127.0.0.1"
MYSQL_PORT = "3307"
MYSQL_USER = "root"
MYSQL_PASSWORD = "your_private_password"
MYSQL_DATABASE = "gaming_db"
```

Change these values to match your database. Keep this file private and do not commit it.

### TiDB Cloud

NEXUS can connect to TiDB Cloud through its MySQL-compatible endpoint.

1. Create a TiDB cluster and database.
2. Import your data into a table.
3. Copy the connection hostname, port, and full username from the TiDB connection panel.
4. Configure the credentials in Streamlit secrets.
5. Configure TiDB's authorized network rules to permit the deployed app to connect.

Example Streamlit secrets:

```toml
MYSQL_HOST = "your_tidb_host"
MYSQL_PORT = "4000"
MYSQL_USER = "your_full_tidb_username"
MYSQL_PASSWORD = "your_tidb_password"
MYSQL_DATABASE = "gaming_db"
```

Use the values provided by your own TiDB cluster. Do not copy example credentials literally.

The application configures verified TLS for non-local database hosts. Do not disable certificate or hostname verification to work around a connection error.

**Network security:** Avoid allowing all public IP addresses when a narrower network rule is possible. Follow your database provider's current guidance for configuring access from your hosting environment.

---

## Cloud Deployment

The project is deployed on Streamlit Community Cloud:

**Live application:** https://online-gaming-log-analysis.streamlit.app/

To deploy your own copy:

1. Fork the GitHub repository.
2. Sign in to Streamlit Community Cloud.
3. Create a new app and select your fork.
4. Set `app.py` as the application entry point.
5. Deploy.
6. If using a remote database, add the required `MYSQL_*` values under the app's Secrets settings.
7. Configure the database network access rules and verify that the app can connect.

A cloud-hosted app cannot connect to `127.0.0.1` on your personal computer. Use a hosted database for cloud database access. File upload works independently of database configuration.

---

## Hadoop and Sqoop Workflow

The repository includes a Hadoop/Sqoop Docker build context used to demonstrate importing relational database data into HDFS.

The development environment used Hadoop 2.7.7 and Sqoop 1.4.7. These are legacy versions; use an isolated environment and consult the relevant project documentation when adapting the setup.

### Build the image

From the repository root:

```bash
docker build -t gaming-hadoop-sqoop:1.0 ./hadoop-sqoop
```

The image provides the Hadoop and Sqoop tools. Building the image does not, by itself, start HDFS. NameNode and DataNode services must be configured and started separately.

### Sqoop import example

The following is a template, not a copy of the exact command used in the original development environment. Run it from an environment that can reach the MySQL server and has the MySQL JDBC driver available.

```bash
sqoop import \
  --connect "jdbc:mysql://MYSQL_HOST:3306/gaming_db" \
  --username MYSQL_USER \
  -P \
  --table gaming_logs \
  --target-dir /gaming_logs \
  --num-mappers 1
```

The `-P` option prompts for the database password rather than placing it directly in the command.

For a successful import, ensure:

- MySQL is reachable from the Sqoop container.
- The database user has permission to read the table.
- The MySQL JDBC driver is available to Sqoop.
- HDFS is running and writable.
- The target HDFS directory does not already exist, or is handled appropriately.

### Verify the HDFS output

```bash
hdfs dfs -ls /gaming_logs
```

For a one-mapper import that creates `part-m-00000`, count its records with:

```bash
hdfs dfs -cat /gaming_logs/part-m-00000 | wc -l
```

The project's development workflow successfully imported 10,000 gaming records into HDFS.

**Important:** The Sqoop/HDFS workflow is a separate data-ingestion demonstration. It is not automatically triggered by the Streamlit dashboard.

---

## Repository Structure

The main project files are:

```text
online-gaming-log-analysis/
├── app.py
├── gaming_logs.csv
├── scripts/
│   └── load_csv_to_mysql.py
├── hadoop-sqoop/
│   └── Dockerfile
├── results/
│   └── game_mode_summary.csv
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

The `hadoop-sqoop/` directory also contains the Hadoop/Sqoop configuration and supporting files used by the container build. Private local files such as `.env` and `.streamlit/secrets.toml` should remain untracked.

---

## Troubleshooting

### MySQL connection fails

- Confirm that the database server or Docker container is running.
- Check the hostname and port.
- Verify the database name and username.
- Confirm the password is correct.
- Check database logs and authorized network rules.

For Docker Compose:

```bash
docker compose ps
docker compose logs
```

### Streamlit port is already in use

Start the app on another port:

```bash
streamlit run app.py --server.port 8502
```

### Excel upload fails

Check that the relevant Excel-reading dependency is installed. Depending on the file format, this may include:

```bash
pip install openpyxl xlrd
```

### TiDB Cloud connection fails

Check the host, port, full username, password, database name, authorized network rules, and TLS configuration. Use the connection details supplied by the TiDB console.

### `sqoop` or `hdfs` command is not found

Run the command inside the configured Hadoop/Sqoop environment and confirm that the binaries are on `PATH`.

### HDFS is in safe mode

Check the NameNode state:

```bash
hdfs dfsadmin -safemode get
```

Only if the NameNode and DataNodes are healthy and you intend to enable writes, leave safe mode:

```bash
hdfs dfsadmin -safemode leave
```

---

## Security Notes

- Never commit `.env` or `.streamlit/secrets.toml`.
- Never hardcode passwords in source code.
- Use strong, unique database credentials.
- Use verified TLS for remote database connections.
- Restrict database network access to trusted sources.
- Avoid using database root credentials in production.
- Rotate credentials immediately if they are exposed.
- Review Docker port mappings before exposing services to a network.

The `.env.example` file should contain placeholders only.

## Roadmap

Possible future enhancements:

- Apache Spark integration for distributed processing.
- Direct HDFS data exploration from the dashboard.
- Real-time event ingestion with Apache Kafka.
- Advanced log anomaly detection.
- Additional data-quality checks.
- Scheduled ETL pipelines.
- User authentication and role-based access.
- Automated report generation.
- Additional database integrations.
- Performance improvements for larger datasets.

## Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Make and test your changes.
4. Commit your work:

   ```bash
   git add .
   git commit -m "Add: describe your changes"
   ```

5. Push your branch:

   ```bash
   git push origin feature/your-feature-name
   ```

6. Open a Pull Request with a clear description of the changes.

For major changes, open an issue first to discuss the proposal.

## License

This project is licensed under the **MIT License**. See the [`LICENSE`](LICENSE) file for the full license text.

## Author

**Amar Kumar**

- GitHub: https://github.com/amarkumar-32
- Project repository: https://github.com/amarkumar-32/online-gaming-log-analysis
- Live application: https://online-gaming-log-analysis.streamlit.app/

---

**NEXUS — Turning Data Into Intelligence.**
