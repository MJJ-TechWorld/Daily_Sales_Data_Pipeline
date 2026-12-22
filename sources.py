OUTPUT_FILE = "datapipe_output.xlsx"
API_TIMEOUT_SECONDS = 5

SOURCES = [
    {"store": "Pune", "type": "csv", "path": "data/pune.csv"},
    {"store": "Nagpue", "type": "csv", "path": "data/pune.csv"},
    {"store": "Mumbai", "type": "api", "path": "https://pythongurukool.com/api/datapipe/mumbai/sales"},
    {"store": "Nashik", "type": "api", "path": "https://pythongurukool.com/api/datapipe/nagpur/sales"},
]

SALES_COLUMNS = ["order_id", "store", "date", "product", "qty", "price", "amount"]
REJECTED_COLUMNS = ["order_id", "store", "date", "product", "qty", "price", "reason"]
HISTORY_COLUMNS = ["run_time", "status", "rows_read", "loaded", "rejected", "skipped"]
