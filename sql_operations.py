"""
EV Market Performance & Insights - Storing data in a database and SQL operations.

Steps done by this script:
1. Reads the EV dataset CSV placed in the same folder.
2. Stores the data in a SQL database (SQLite file: ev_project.db).
3. Runs 8 SQL queries and prints/saves the results (sql_results.txt).
"""

import csv
import glob
import re
import sqlite3
import sys

# ---------- 1. Find and read the CSV ----------
csv_files = glob.glob("*.csv")
if not csv_files:
    print("ERROR: No CSV file found. Put the EV dataset CSV in this same folder and run again.")
    sys.exit(1)

csv_path = csv_files[0]
print(f"Reading data from: {csv_path}")

with open(csv_path, newline="", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    header = next(reader)
    rows = list(reader)


def clean(name):
    return re.sub(r"[^0-9a-zA-Z]+", "_", name.strip()).strip("_").lower()


columns = [clean(h) for h in header]


def is_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False


# A column is numeric if every non-empty value is a number
col_types = []
for i in range(len(columns)):
    values = [r[i] for r in rows if i < len(r) and r[i] != ""]
    col_types.append("REAL" if values and all(is_number(v) for v in values) else "TEXT")

# ---------- 2. Store the data in the database ----------
conn = sqlite3.connect("ev_project.db")
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS ev_market_train")
col_defs = ", ".join(f'"{c}" {t}' for c, t in zip(columns, col_types))
cur.execute(f"CREATE TABLE ev_market_train ({col_defs})")

placeholders = ", ".join("?" for _ in columns)
clean_rows = []
for r in rows:
    r = r + [""] * (len(columns) - len(r))
    clean_rows.append([(float(v) if t == "REAL" and v != "" else (v if v != "" else None))
                       for v, t in zip(r, col_types)])
cur.executemany(f"INSERT INTO ev_market_train VALUES ({placeholders})", clean_rows)
conn.commit()
print(f"Stored {len(clean_rows)} rows in table ev_market_train (database file: ev_project.db)\n")

# ---------- 3. SQL queries ----------
queries = {
    "1. Total rows": "SELECT COUNT(*) AS total_rows FROM ev_market_train",
    "2. Sales by category": """
        SELECT category, SUM(annual_sales_units) AS total_sales
        FROM ev_market_train GROUP BY category ORDER BY total_sales DESC""",
    "3. Top 10 manufacturers": """
        SELECT manufacturer, SUM(annual_sales_units) AS total_sales
        FROM ev_market_train GROUP BY manufacturer ORDER BY total_sales DESC LIMIT 10""",
    "4. Battery type share": """
        SELECT battery_type, SUM(annual_sales_units) AS total_sales
        FROM ev_market_train GROUP BY battery_type ORDER BY total_sales DESC""",
    "5. Sales by manufacturing country": """
        SELECT manufacturing_country, SUM(annual_sales_units) AS total_sales
        FROM ev_market_train GROUP BY manufacturing_country ORDER BY total_sales DESC""",
    "6. Average range and rating by category": """
        SELECT category, ROUND(AVG(range_km), 1) AS avg_range_km,
               ROUND(AVG(customer_rating), 2) AS avg_rating
        FROM ev_market_train GROUP BY category ORDER BY avg_range_km DESC""",
    "7. Sales by market region": """
        SELECT market_region, SUM(annual_sales_units) AS total_sales
        FROM ev_market_train GROUP BY market_region ORDER BY total_sales DESC""",
    "8. Range per kWh by category": """
        SELECT category, ROUND(AVG(range_km) / AVG(battery_capacity_kwh), 2) AS range_per_kwh
        FROM ev_market_train GROUP BY category ORDER BY range_per_kwh DESC""",
}

output = []
for title, sql in queries.items():
    output.append(f"=== {title} ===")
    output.append("SQL: " + " ".join(sql.split()))
    try:
        cur.execute(sql)
        names = [d[0] for d in cur.description]
        output.append(" | ".join(names))
        for row in cur.fetchall():
            output.append(" | ".join(str(x) for x in row))
    except sqlite3.Error as e:
        output.append(f"Query failed: {e}")
        output.append("Available columns: " + ", ".join(columns))
    output.append("")

text = "\n".join(output)
print(text)
with open("sql_results.txt", "w", encoding="utf-8") as f:
    f.write(text)
print("Results also saved in sql_results.txt")
conn.close()
