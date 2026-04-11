import csv
import requests


with open("Task 2 - Intern.csv", newline="", encoding="utf-8-sig") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        url = row["urls"]

        try:
            response = requests.head(url, timeout=10)
            print(f"({response.status_code}) {url}")
        except requests.RequestException as e:
            print(f"({e.__class__.__name__}) {url}")