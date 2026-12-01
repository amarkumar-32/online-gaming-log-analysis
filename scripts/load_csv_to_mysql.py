"""Load CSV or Excel files into the MySQL database used by the NEXUS dashboard.

Examples
--------
    # every .csv / .xlsx / .xls file in the dataset folder
    python scripts/load_csv_to_mysql.py dataset/

    # one file, with an explicit table name, replacing an existing table
    python scripts/load_csv_to_mysql.py dataset/match_logs.csv --table match_logs --replace

Each file becomes one table. Excel files load their first sheet only.
Connection settings come from the same MYSQL_* environment variables as app.py.
"""

import argparse
import os
import re
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

SUPPORTED = {".csv", ".xlsx", ".xls"}


def make_engine():
    url = URL.create(
        "mysql+pymysql",
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3307")),
        username=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE", "gaming_db"),
    )
    return create_engine(url, pool_pre_ping=True)


def table_name_for(path: Path) -> str:
    name = re.sub(r"[^0-9A-Za-z_]+", "_", path.stem).strip("_").lower()
    return name or "dataset"


def read_file(path: Path) -> pd.DataFrame:
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    return pd.read_excel(path)  # first sheet


def collect_files(target: Path):
    if target.is_dir():
        files = sorted(p for p in target.iterdir() if p.suffix.lower() in SUPPORTED)
    elif target.is_file():
        files = [target]
    else:
        raise FileNotFoundError(f"No such file or folder: {target}")
    if not files:
        raise FileNotFoundError(f"No CSV or Excel files found in {target}")
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", type=Path, help="A data file or a folder of data files")
    parser.add_argument("--table", help="Table name (only valid with a single file)")
    parser.add_argument("--replace", action="store_true", help="Overwrite tables that already exist")
    args = parser.parse_args(argv)

    try:
        files = collect_files(args.target)
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.table and len(files) != 1:
        print("error: --table can only be used with a single file", file=sys.stderr)
        return 2

    engine = make_engine()
    try:
        with engine.connect():
            pass
    except Exception as exc:
        print(f"error: cannot connect to MySQL: {exc}", file=sys.stderr)
        return 1

    if_exists = "replace" if args.replace else "fail"
    failures = 0
    for path in files:
        table = args.table or table_name_for(path)
        try:
            df = read_file(path)
            df.to_sql(table, engine, if_exists=if_exists, index=False, chunksize=5000)
            print(f"loaded {len(df):>9,} rows from {path.name} -> table `{table}`")
        except ValueError as exc:  # raised by to_sql when the table exists and if_exists="fail"
            failures += 1
            print(f"skipped {path.name}: {exc} (use --replace to overwrite)", file=sys.stderr)
        except Exception as exc:
            failures += 1
            print(f"failed {path.name}: {exc}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
