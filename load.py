from openpyxl import Workbook, load_workbook
import os
SALES_COLUMNS = ["order_id", "store", "date", "product", "qty", "price", "amount"]
REJECTED_COLUMNS = ["order_id", "store", "date", "product", "qty", "price", "reason"]
HISTORY_COLUMNS = ["order_id", "good_rows", "bad_rows"]

def open_workbook(path):
    if os.path.exists(path):
        return load_workbook(path)

    workbook = Workbook()
    sales = workbook.active
    sales.title = "Sales"
    sales.append(SALES_COLUMNS)

    rejected = workbook.create_sheet("Rejected")
    rejected.append(REJECTED_COLUMNS)

    workbook.create_sheet("Summary")

    history = workbook.create_sheet("Run_History")
    history.append(HISTORY_COLUMNS)

    return workbook

def existing_order_ids(sheet):
    ids = set()
    for row in sheet.iter_rows(min_row=2, values_only=True):
        if row[0] is not None:
            ids.add(row[0])
    return ids

def rejected_key(values):
    value_tuple = ()
    for value in values:
        if value is None:
            value = ""
        else:
            value = str(value)
        value_tuple = value_tuple + (value,)
        return value_tuple

def existing_rejected_keys(sheet):
    keys = set()
    for row in sheet.iter_rows(min_row=2, values_only=True):
        keys.add(rejected_key(row))
    return keys

def add_sales_rows(sheet, rows):
    existing = existing_order_ids(sheet)
    loaded = 0
    skipped = 0

    for row in rows:
        if row["order_id"] in existing:
            skipped +=1
            continue

        values = []
        for column in SALES_COLUMNS:
            values.append(row[column])

        sheet.append(values)
        existing.add(row["order_id"])
        loaded += 1

    return loaded, skipped

def add_rejected_rows(sheet, rows):
    keys = existing_rejected_keys(sheet)

    for row in rows:
        values = []
        for column in REJECTED_COLUMNS:
            values.append(row[column])

        key = rejected_key(values)
        if key not in keys:
            sheet.append(values)
            keys.add(key)

def load(path, good_rows, bad_rows):
    workbook = open_workbook(path)
    loaded, skipped = add_sales_rows(workbook["Sales"], good_rows)
    add_rejected_rows(workbook["Rejected"], bad_rows)
    return workbook, loaded, skipped

def save_workbook(workbook, path):
    temp_path = path + ".tmp"
    workbook.save(temp_path)
    os.replace(temp_path,path)