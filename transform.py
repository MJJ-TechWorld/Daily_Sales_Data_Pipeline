from datetime import datetime

def clean_text(value):
    if value is None:
        return ""
    else:
        value = str(value).strip()
        return value

def parse_date(text):
    date_format =  ["%Y-%m-%d", "%d/%m/%Y", "%d -%m-%Y"]
    for format in date_format:
        try:
            parsed = datetime.strptime(text,format)
            return parsed.strftime("%Y -%m -%d")
        except ValueError:
            continue
    return None

def parse_quantity(text):
    if text.isdigit():
        value = int(text)
        if value > 0:
            return value
    return None

def parse_price(text):
    try:
        value = float(text)
    except ValueError:
        return None
    if value > 0:
        return value
    return None

def clean_row(row):
    reasons = []
    id = clean_text(row.get("order_id")).upper()
    store = clean_text(row.get("store"))
    date  = clean_text(row.get("date"))
    price = clean_text(row.get("price"))
    quantity = clean_text(row.get("qty"))
    product = clean_text(row.get("product")).title()
    
    if not id:
        reasons.append("Missing Order Id")
    if date is None:
        reasons.append("Invalid Date Format")
    if price is None:
        reasons.append("Invalid Price")
    if not product:
        reasons.append("Missing Product")
    if quantity is None:
        reasons.append("Invalid Quantity")

    if reasons:
        return None, reasons
    else:
        clean = {
            "order_id" : id,
            "store" : store,
            "date" : date,
            "product" : product,
            "qty" : quantity,
            "price" : price,
            "amount" : round(quantity * price, 2)
        }
        return clean, []

def make_bad_rows(row, reason):
        return {
            "order_id" : clean_text(row.get("order_id")),
            "store" : row.get("store"),
            "date" : clean_text(row.get("date")),
            "product" : clean_text(row.get("product")),
            "qty" : clean_text(row.get("qty")),
            "price" : clean_text(row.get("price")),
            "reason" : reason,
        }

def transform(raw_rows):
    good_rows = []
    bad_rows = []
    seen_ids = set()

    for row in raw_rows:
        clean, reasons = clean_row(row)

        if reasons:
            bad_rows.append(make_bad_rows(row, "; ".join(reasons)))
            continue

        if clean["order_id"] in seen_ids:
            bad_rows.append(make_bad_rows(row, "Duplicate order_id in this run"))
            continue

        seen_ids.add(clean["order_id"])
        good_rows.append(clean)

    return good_rows, bad_rows