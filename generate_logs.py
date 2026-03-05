import csv
import random
from datetime import datetime, timedelta

OUTPUT_FILE = "dataset/web_logs.csv"
NUM_ROWS = 5000

urls = [
    "/home",
    "/products",
    "/login",
    "/cart",
    "/checkout",
    "/search",
    "/about",
    "/contact"
]

status_codes = [200, 200, 200, 200, 200, 404, 500]

start_time = datetime(2026, 3, 1, 10, 0, 0)

def random_ip():
    return f"192.168.1.{random.randint(1,254)}"

def random_size(status):
    if status == 200:
        return random.randint(2000, 6000)
    elif status == 404:
        return random.randint(100, 400)
    else:
        return random.randint(100, 300)

with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["timestamp","ip","url","status","response_size"])

    current_time = start_time

    for _ in range(NUM_ROWS):

        url = random.choice(urls)
        status = random.choice(status_codes)
        size = random_size(status)

        writer.writerow([
            current_time.isoformat(),
            random_ip(),
            url,
            status,
            size
        ])

        current_time += timedelta(seconds=1)

print(f"Generated {NUM_ROWS} rows in {OUTPUT_FILE}")