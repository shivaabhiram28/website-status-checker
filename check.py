
import requests
import time
import sys


def check_website(url):
    try:
        start_time = time.perf_counter()

        response = requests.get(url, timeout=5)

        end_time = time.perf_counter()
        response_time = (end_time - start_time) * 1000

        status_code = response.status_code

        if status_code >= 400:
            return "DOWN", status_code, response_time

        return "UP", status_code, response_time

    except requests.exceptions.RequestException:
        return "DOWN", "N/A", 0


def main():
    with open("sites.txt", "r") as file:
        websites = [
            line.strip()
            for line in file
            if line.strip()
        ]

    print("\n========== WEBSITE STATUS CHECKER ==========\n")

    print(f"{'WEBSITE':<55} {'STATUS':<10} {'CODE':<10} {'TIME (ms)'}")
    print("-" * 95)

    any_down = False

    for website in websites:
        status, code, response_time = check_website(website)

        print(
            f"{website:<55} "
            f"{status:<10} "
            f"{code:<10} "
            f"{response_time:.2f}"
        )

        if status == "DOWN":
            any_down = True

    print("\n============================================")

    if any_down:
        print("Some websites are DOWN!")
        sys.exit(1)
    else:
        print("All websites are UP!")
        sys.exit(0)


if __name__ == "__main__":
    main()
