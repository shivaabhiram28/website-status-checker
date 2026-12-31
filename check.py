
import requests
import time
import sys
import os
import json
from datetime import datetime, timezone

# Environment variables with defaults
TIMEOUT = float(os.getenv("TIMEOUT", "5"))
SITES_FILE = os.getenv("SITES_FILE", "sites.txt")
RESULTS_FILE = os.getenv("RESULTS_FILE", "results/history.json")


def check_website(url):
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=TIMEOUT)
        response_time = (time.perf_counter() - start_time) * 1000

        if response.status_code >= 400:
            return "DOWN", response.status_code, response_time

        return "UP", response.status_code, response_time

    except requests.exceptions.RequestException:
        response_time = (time.perf_counter() - start_time) * 1000
        return "DOWN", "N/A", response_time


def save_history(new_results):
    os.makedirs(os.path.dirname(RESULTS_FILE) or ".", exist_ok=True)

    history = []

    # Load existing history safely
    if os.path.exists(RESULTS_FILE):
        try:
            with open(RESULTS_FILE, "r") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            print("Warning: History file is missing or corrupted. Starting fresh.")
            history = []

    history.extend(new_results)

    with open(RESULTS_FILE, "w") as file:
        json.dump(history, file, indent=4)


def main():
    if not os.path.exists(SITES_FILE):
        print(f"Error: {SITES_FILE} not found.")
        sys.exit(1)

    with open(SITES_FILE, "r") as file:
        websites = [
            line.strip()
            for line in file
            if line.strip()
        ]

    if not websites:
        print("No websites found in sites.txt.")
        sys.exit(1)

    print("\n========== WEBSITE STATUS CHECKER ==========\n")
    print(f"{'WEBSITE':<55} {'STATUS':<10} {'CODE':<10} {'TIME (ms)'}")
    print("-" * 95)

    any_down = False
    new_results = []
    check_time = datetime.now(timezone.utc).isoformat()

    for website in websites:
        status, code, response_time = check_website(website)

        print(
            f"{website:<55} {status:<10} "
            f"{code!s:<10} {response_time:.2f}"
        )

        if status == "DOWN":
            any_down = True

        new_results.append({
            "time": check_time,
            "site": website,
            "status": status,
            "status_code": code,
            "response_time_ms": round(response_time, 2)
        })

    save_history(new_results)

    print("\nHistory saved to:", RESULTS_FILE)

    if any_down:
        print("Some websites are DOWN!")
        sys.exit(1)

    print("All websites are UP!")
    sys.exit(0)


if __name__ == "__main__":
    main()
