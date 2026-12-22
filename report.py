from datetime import datetime

SALES_COLUMNS = ["order_id", "store", "date", "product", "qty", "price", "amount"]
REJECTED_COLUMNS = ["order_id", "store", "date", "product", "qty", "price", "reason"]
HISTORY_COLUMNS = ["order_id", "good_rows", "bad_rows"]


def calculate_summary(sales_sheet):
    total_revenue = 0
    store_totals = {}
    product_totals = {}

    for row in sales_sheet.iter_rows(min_row=2, values_only=True):
        if row[0] is None:
            continue
        store = row[1]
        product = row[3]
        amount = row[6]

        total_revenue = total_revenue + amount
        store_totals[store] = store_totals.get(store, 0) + amount

    return total_revenue, store_totals, product_totals

def write_summary(workbook):
    sheet = workbook["Summary"]
    sheet.delete_rows(1, sheet.max_row)

    total_revenue, store_totals, product_totals = calculate_summary(workbook["Sales"])

    sheet.append(["Total revenue", total_revenue])
    sheet.append([])

    sheet.append(["Store", "Revenue"])
    stores = sorted(store_totals.items(), key=lambda item: item[1], reverse=True)
    for store, revenue in stores :
        sheet.append([store, revenue])
    sheet.append([])

    sheet.append(["Product","Revenue"])
    products = sorted(product_totals.items(), key= lambda item: item[1], reverse=True)
    for product, revenue in products:
        sheet.append([product, revenue])


def get_status(failed_sources):
    if len(failed_sources) == 0:
        return "SUCCESS"
    return "PARTIAL"

def add_run_history(workbook, stats):
    sheet = workbook["Run_History"]

    values_by_name = {
        "run_time" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status" : stats["status"],
        "rows_read" : stats["rows_read"],
        "loaded" : stats["loaded"],
        "rejected" : stats["rejected"],
        "skipped" : stats["skipped"],
        "failed_sources" : ", ".join(stats["failed_sources"]),
    }

    values = []
    for column in HISTORY_COLUMNS:
        values.append(values_by_name[column])

    sheet.append(values)


def print_run_report(stats):
    if len(stats["failed_sources"]) == 0:
        failed_text = "None"
    else:
        failed_text = ", ".join(stats["failed_sources"])

    print("=" * 52)
    print(" DATAPIPE RUN REPORT")
    print(f" {'Status':<15}: {stats['status']}")
    print(f" {'Rows read':<15}: {stats['rows_read']}")
    print(f" {'Loaded':<15}: {stats['loaded']}")
    print(f" {'Rejected':<15}: {stats['rejected']}")
    print(f" {'Skipped':<15}: {stats['skipped']}")
    print(f" {'Failed sources':<15}: {failed_text}")
    print("=" * 52)