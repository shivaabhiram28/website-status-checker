
import json
import os
from datetime import UTC, datetime, timedelta
from html import escape

HISTORY_FILE = "results/history.json"
OUTPUT_FILE = "site/index.html"


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def build_status_page():
    history = load_history()

    now = datetime.now(UTC)
    last_24_hours = now - timedelta(hours=24)

    websites = {}

    for result in history:
        website = result["site"]
        check_time = datetime.fromisoformat(result["time"])

        websites.setdefault(website, []).append(
            (check_time, result)
        )

    rows = []

    for website, checks in websites.items():
        checks.sort(key=lambda item: item[0])

        latest_time, latest_result = checks[-1]

        recent_checks = [
            result
            for check_time, result in checks
            if check_time >= last_24_hours
        ]

        if recent_checks:
            uptime = (
                sum(1 for result in recent_checks
                    if result["status"] == "UP")
                / len(recent_checks)
            ) * 100
        else:
            uptime = 0

        status = latest_result["status"]
        status_class = "up" if status == "UP" else "down"

        rows.append(f"""
        <tr>
            <td>{escape(website)}</td>
            <td><span class="status {status_class}">
                {escape(status)}
            </span></td>
            <td>{latest_time.strftime("%Y-%m-%d %H:%M:%S UTC")}</td>
            <td>{uptime:.2f}%</td>
        </tr>
        """)

    table_rows = "\n".join(rows)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Website Status Dashboard</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #f4f6f8;
            margin: 0;
            padding: 30px;
            color: #222;
        }}
        .container {{
            max-width: 1000px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 2px 10px #ddd;
        }}
        h1 {{
            text-align: center;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 25px;
        }}
        th, td {{
            padding: 14px;
            border-bottom: 1px solid #ddd;
            text-align: left;
        }}
        th {{
            background: #eef1f5;
        }}
        .status {{
            padding: 6px 12px;
            border-radius: 6px;
            color: white;
            font-weight: bold;
        }}
        .up {{
            background: #198754;
        }}
        .down {{
            background: #dc3545;
        }}
        .updated {{
            color: #666;
            text-align: center;
            margin-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Website Status Dashboard</h1>
        <p>Live monitoring of website availability.</p>
        <table>
            <tr>
                <th>Website</th>
                <th>Status</th>
                <th>Last Checked</th>
                <th>24-Hour Uptime</th>
            </tr>
            {table_rows}
        </table>
        <p class="updated">Page generated: {now.strftime("%Y-%m-%d %H:%M:%S UTC")}</p>
    </div>
</body>
</html>
"""

    os.makedirs("site", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(html)

    print(f"Status page generated: {OUTPUT_FILE}")


if __name__ == "__main__":
    build_status_page()
