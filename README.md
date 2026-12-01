# NEXUS · Online Gaming Log Analysis

A Streamlit dashboard for exploring gaming match logs. It reads a MySQL table or any
CSV / Excel file you upload, detects numeric, categorical and date columns, and offers
filters, charts, a column profile, a searchable grid with CSV export, and a data-quality scan.

## What you need to install

**Recommended: Docker only.** Install one of these and nothing else:

- Windows or macOS: [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- Linux: Docker Engine with the Compose plugin

Python, MySQL and the libraries are all inside the containers. You do not need Hadoop or Sqoop
for the dashboard.

**Without Docker:** Python 3.10 to 3.12 (3.12 is what this project was tested with) and pip.
You only need a MySQL 8 server if you want the database option. Upload mode works without one.

**Do not use the `.venv` folder from the original zip.** It contains macOS-only binaries built
for Python 3.9, so it will not run on Windows, Linux or inside Docker. Delete it and install
from `requirements.txt` as shown below.

## Run with Docker (recommended)

```bash
cp .env.example .env          # then edit MYSQL_ROOT_PASSWORD
docker compose up -d --build  # starts MySQL and the dashboard
```

Open http://localhost:8501. The MySQL server is available on host port **3307**.

Stop everything with `docker compose down`. Add `-v` to also delete the database volume.

## Run locally without Docker

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Without a database, choose **Upload CSV / Excel** in the sidebar. To use the MySQL option, start a
MySQL 8 server and set the connection variables below before running.

## Loading data into MySQL

The `dataset/` folder is empty in this project, and the original database volume was not
included in the zip. Put your files in `dataset/` and load them:

```bash
# with Docker
docker compose exec app python scripts/load_csv_to_mysql.py /app/dataset

# without Docker
python scripts/load_csv_to_mysql.py dataset/
```

Each file becomes a table named after the file (`Match Logs 2026.csv` becomes
`match_logs_2026`). Excel files load their first sheet. Existing tables are not overwritten
unless you add `--replace`.

## Configuration

The dashboard and the loader read these environment variables:

| Variable         | Default (local)  | Docker value           |
|------------------|------------------|------------------------|
| `MYSQL_HOST`     | `127.0.0.1`      | `mysql` (set by compose) |
| `MYSQL_PORT`     | `3307`           | `3306` (set by compose)  |
| `MYSQL_USER`     | `root`           | `root`                   |
| `MYSQL_PASSWORD` | Not set (required) | from `.env` |
| `MYSQL_DATABASE` | `gaming_db`      | `gaming_db`              |

Set a strong MYSQL_ROOT_PASSWORD in your private .env file. Never commit .env or publish database credentials.

## Project layout

```
app.py                      Streamlit dashboard
scripts/load_csv_to_mysql.py  CSV/Excel -> MySQL loader
requirements.txt            Pinned Python dependencies (tested)
Dockerfile                  Dashboard image
docker-compose.yml          MySQL + dashboard
.env.example                Template for the MySQL password
dataset/                    Put CSV/Excel files here (empty in this project)
results/                    Saved results (game_mode_summary.csv)
hadoop-sqoop/               Optional Hadoop 2.7.7 + Sqoop 1.4.7 toolbox (see below)
```

## Optional: Hadoop and Sqoop toolbox

`hadoop-sqoop/` builds an image with Hadoop 2.7.7 and Sqoop 1.4.7 for importing MySQL
tables into HDFS. The dashboard does not use it.

```bash
docker build -t hadoop-sqoop hadoop-sqoop/
```

This image contains the tools only. It does not start HDFS. You must format and start the
NameNode and DataNode yourself before running Sqoop imports. Build time depends on
downloads from archive.apache.org and Maven Central.

## Troubleshooting

- **"MySQL connection failed" in the sidebar.** The database is not running, or the password
  does not match. Run `docker compose ps` and check that `gaming-mysql` is healthy. Expand
  "Error details" for the exact message. Upload mode still works.
- **"Connected, but the database has no tables yet."** Load data with the loader script above.
- **Port 3307 or 8501 already in use.** Change the left-hand port in `docker-compose.yml`.
- **Excel upload fails.** The `openpyxl` (xlsx) and `xlrd` (xls) packages are required; both
  are in `requirements.txt`.

## What was fixed in this version

- The Column Profile tab crashed with `NameError: name 'TEXT' is not defined`.
- Typing characters such as `(` or `[` in the data-grid search raised a regex error. Search
  is now a plain-text match.
- Rows with blank values were silently removed by any category filter. There is now a
  `(missing)` option; by default all rows are shown.
- An empty database caused a misleading "connection failed" message. It now says the
  database has no tables and how to load data.
- Database credentials and the `127.0.0.1` host were hard-coded, so the app could not reach
  MySQL from inside Docker. They are now environment variables.
- Deprecated `use_container_width` arguments were removed; the current Streamlit default is used.
- Table reads use pandas' table reader instead of hand-built SQL.
- Pinned dependencies were added, including `openpyxl` and `xlrd`, which the original
  environment lacked, so Excel uploads failed.
- The Hadoop `core-site.xml` and `hdfs-site.xml` files were empty, which is invalid XML.
  They are now valid and copied into the image.
- Docker files were added for the dashboard and the stack, and macOS metadata files were removed.
