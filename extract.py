import csv
import requests

def read_csv_source(source):
    rows = []
    with open(source["path"], newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            row["store"] = source["store"]
            rows.append(row)
    return rows

pune_source = {"path":"data/pune.csv", "store":"Pune"}
rows = read_csv_source(pune_source)
print(len(rows))
print(rows)

def fetch_api_source(source):
    response=requests.get("https://pythongurukool.com/api/datapipe/mumbai/sales", timeout="API_TIMEOUT_SECONDS")
    rows = response.json()["orders"]
    for row in rows:
        row["store"]=source["store"]
    return rows

def extract_all(sources):
    pass
    all_rows=[]
    failed_sources=[]
    for source in sources:
        try:
            if source["type"] == "csv":
                rows = read_csv_source(source)
            else:
                rows = fetch_api_source(source)

            all_rows.extend(rows)
            print(f"{source['store']}: {len(rows)} rows read")
        
        except FileNotFoundError:
            failed_sources.append(source["store"])
            print(f"{source['store']}: Failed")

    return all_rows, failed_sources