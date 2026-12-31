
import json
import os
import sys
import time
from datetime import UTC, datetime

import requests

# Environment variables with defaults
TIMEOUT = float(os.getenv("TIMEOUT", "5"))
SITES_FILE = os.getenv("SITES_FILE", "sites.txt")
RESULTS_FILE = os.getenv("RESULTS_FILE", "results/history.json")


def check_site(url):
    """Check one website and return its result as a dictionary."""
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=TIMEOUT)
        response_time = (time.perf_counter() - start_time) * 1000

        status = "DOWN" if response.status_code >= 400 else "UP"

        return {
            "site": url,
            "status": status,
            "status_code": response.status_code,
            "response_time_ms": round(response_time, 2)
        }

    except requests.exceptions.RequestException:
        response_time = (time.perf_counter() - start_time) * 1000

        return {
            "site": url,
            "status": "DOWN",
            "status_code": "N/A",
            "response_time_ms": round(response_time, 2)
        }


def load_sites(file_path=SITES_FILE):
    """Read website URLs, skipping blank lines."""
    with open(file_path, "r") as file:
        return [line.strip() for line in file if line.strip()]


def save_history(new_results, file_path=RESULTS_FILE):
    """Append new results to the history JSON file."""
    os.makedirs(os.path.dirname(file_path) or ".", exist_ok=True)

    history = []

    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            print("Warning: History file is corrupted. Starting fresh.")
            history = []

    history.extend(new_results)

    with open(file_path, "w") as file:
        json.dump(history, file, indent=4)


def main():
    if not os.path.exists(SITES_FILE):
        print(f"Error: {SITES_FILE} not found.")
        sys.exit(1)

    websites = load_sites()

    if not websites:
        print("No websites found in sites.txt.")
        sys.exit(1)

    print("\n========== WEBSITE STATUS CHECKER ==========\n")
    print(f"{'WEBSITE':<55} {'STATUS':<10} {'CODE':<10} {'TIME (ms)'}")
    print("-" * 95)

    new_results = []
    check_time = datetime.now(UTC).isoformat()

    for website in websites:
        result = check_site(website)
        result["time"] = check_time
        new_results.append(result)

        print(
            f"{result['site']:<55} "
            f"{result['status']:<10} "
            f"{result['status_code']!s:<10} "
            f"{result['response_time_ms']:.2f}"
        )

    # Save history BEFORE returning a failure exit code.
    save_history(new_results)

    print("\nHistory saved to:", RESULTS_FILE)

    if any(result["status"] == "DOWN" for result in new_results):
        print("Some websites are DOWN!")
        sys.exit(1)

    print("All websites are UP!")
    sys.exit(0)


if __name__ == "__main__":
    main()
