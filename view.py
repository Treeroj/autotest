import csv

def display_results(results):
    for r in results:
        print(f"[{r.timestamp}] {r.term} → {r.first_result} ({r.status})")

def save_to_csv(results, filename="results.csv"):
    with open(filename, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["term", "first_result", "url", "timestamp", "status", "execution_time"])
        for r in results:
            writer.writerow([r.term, r.first_result, r.url, r.timestamp, r.status, r.execution_time])
