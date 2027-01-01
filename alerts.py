
import json
import os

import requests

HISTORY_FILE = "results/history.json"
STATE_FILE = "results/last_status.json"
WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK")


def load_json(file_path, default):
    if not os.path.exists(file_path):
        return default

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def get_current_results():
    history = load_json(HISTORY_FILE, [])

    if not history:
        return {}

    # Get the newest check batch using its timestamp.
    latest_time = max(item["time"] for item in history)

    return {
        item["site"]: item["status"]
        for item in history
        if item["time"] == latest_time
    }


def check_alerts():
    if not WEBHOOK_URL:
        print("Discord webhook not configured. Skipping alerts.")
        return

    current_statuses = get_current_results()

    if not current_statuses:
        print("No monitoring results found.")
        return

    previous_statuses = load_json(STATE_FILE, None)

    # First run: save a baseline without sending alerts.
    if previous_statuses is None:
        save_statuses(current_statuses)
        print("Initial statuses saved. No alerts sent.")
        return

    changes = []

    for website, current_status in current_statuses.items():
        previous_status = previous_statuses.get(website)

        if previous_status and previous_status != current_status:
            changes.append(
                f"**{website}** changed from "
                f"**{previous_status}** to **{current_status}**"
            )

    if changes:
        message = "🚨 **Website Status Change**\n" + "\n".join(changes)

        response = requests.post(
            WEBHOOK_URL,
            json={"content": message},
            timeout=10
        )
        response.raise_for_status()

        print("Discord alert sent successfully.")
    else:
        print("No status changes. No alert needed.")

    save_statuses(current_statuses)


def save_statuses(statuses):
    os.makedirs("results", exist_ok=True)

    with open(STATE_FILE, "w", encoding="utf-8") as file:
        json.dump(statuses, file, indent=4)


if __name__ == "__main__":
    check_alerts()
