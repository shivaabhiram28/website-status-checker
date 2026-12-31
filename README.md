[![Website Checker Tests](https://github.com/shivaabhiram28/website-status-checker/actions/workflows/test.yml/badge.svg)](https://github.com/shivaabhiram28/website-status-checker/actions/workflows/test.yml)



# Website Status Checker

A Python-based command-line application that checks the availability of multiple websites and measures their HTTP response time.

The application reads website URLs from `sites.txt`, sends HTTP GET requests, and displays each website's status, HTTP status code, and response time in milliseconds.

## Features

- Checks multiple websites automatically.
- Reads URLs from an external `sites.txt` file.
- Measures response time in milliseconds.
- Displays HTTP status codes.
- Identifies websites as UP or DOWN.
- Handles connection errors, invalid URLs, and request timeouts.
- Uses a 5-second request timeout.
- Returns an appropriate exit code for automation.

## Technologies Used

- Python 3
- Requests
- Git
- GitHub

## Project Structure

```text
website-status-checker/
├── check.py
├── sites.txt
├── requirements.txt
├── README.md
└── screenshots/
    └── output.png
```

## Prerequisites

- Python 3 installed
- Git installed
- Internet connection

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/shivaabhiram28/website-status-checker.git
```

### 2. Navigate to the project directory

```bash
cd website-status-checker
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Configuration

Add one website URL per line in `sites.txt`. For example:

```text
https://www.google.com
https://www.github.com
https://www.python.org
https://www.wikipedia.org
https://www.openai.com
https://fake-website-example-12345.com
```

You can add or remove URLs without changing `check.py`.

## Usage

Run the checker from the project directory:

```bash
python check.py
```

For each URL, the application displays the website, its UP/DOWN status, HTTP status code (or `ERROR` for request failures), and response time in milliseconds.

## Status Classification

| Condition | Result |
|---|---|
| HTTP status code below 400 | UP |
| HTTP status code 400 or higher | DOWN |
| Request exception, such as a connection failure or timeout | DOWN |

## Exit Codes

| Exit code | Meaning |
|---|---|
| `0` | All websites are UP |
| `1` | At least one website is DOWN, or the input file cannot be read / contains no URLs |

Check the exit code in Windows PowerShell:

```powershell
$LASTEXITCODE
```

Check it in Windows Command Prompt:

```cmd
echo %errorlevel%
```

## Application Output

The screenshot below shows an actual run of the application. Website status and response times can vary between runs.

![alt text](<Screenshot (125).png>)

## Error Handling

Each website request is handled independently, so a failed request does not stop the remaining checks. Requests use a five-second timeout.

## Author

**Shiva Abhiram**

GitHub: [shivaabhiram28](https://github.com/shivaabhiram28)

---

Developed as part of a Python internship project.





## Week 2: Docker Support and Result History

The Website Status Checker now supports Docker
and persistent JSON result history.

### Features

- Runs inside a Docker container.
- Saves every website check in history.json.
- Preserves previous check results.
- Supports environment variables.
- Handles missing or corrupted history files.

### Build Docker Image

```bash
docker build -t uptimewatch .
```

### Run Docker Container

```bash
docker run --rm -v ./results:/app/results uptimewatch
```

### Change Timeout

```bash
docker run --rm -e TIMEOUT=2 -v ./results:/app/results uptimewatch
```

### Results

All results are saved in:

`results/history.json`

Each record contains:

- Time
- Website
- Status
- HTTP status code
- Response time in milliseconds

### Technologies Used

- Python
- Requests
- Docker
- JSON
- Git and GitHub