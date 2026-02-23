import os
import re
import pandas as pd


def detect_doc_type(file_name):
    ext = os.path.splitext(file_name)[1].lower()

    if ext in {".jpg", ".jpeg", ".png"} and re.search(r"\(pod_\d+\)", file_name):
        return "CONSIGNMENT_NOTE"
    if ext == ".pdf" and re.search(r"\(dif_\d+", file_name):
        return "DIF"
    if ext == ".pdf" and re.search(r"\(po_\d+", file_name):
        return "PO"
    if ext == ".pdf" and re.search(r"invoice_\d+", file_name):
        return "INVOICE"
    if ext in {".jpg", ".jpeg", ".png"}:
        return "CONSIGNMENT_NOTE"

    return "UNKNOWN"


def save_to_excel(data, file_path):

    header = data.get("header", {})
    items = data.get("items", [])

    rows = []

    for item in items:
        row = {**header, **item}
        rows.append(row)

    df = pd.DataFrame(rows)

    output_file = file_path + ".xlsx"
    df.to_excel(output_file, index=False)

    print("Saved Excel:", output_file)