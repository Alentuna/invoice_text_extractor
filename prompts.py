PO_PROMPT = """
This document is a Purchase Order (PO).

PO is computer-generated and fully readable.

==================================================================
PO LINE ITEM RULE (MANDATORY)
==================================================================
- Line items MUST be extracted.
- It is NOT permitted to return an empty items array.

==================================================================
PO TABLE STRUCTURE
==================================================================
Taxes | Item | Price | Quantity | Unit of Measure | Description | Need-by Date | Charges | Net Amount

==================================================================
COLUMN RULES
==================================================================
- Price:
  - Monetary value
  - May include currency (INR, Rs, ₹)

- Quantity:
  - Pure numeric value
  - MUST NOT include currency

- Unit_of_Measure:
  - Text only

- Description:
  - Text only

==================================================================
COLUMN ORDER RULE
==================================================================
- Price column ALWAYS appears BEFORE Quantity.
- Quantity ALWAYS appears BEFORE Unit_of_Measure.
- NEVER swap values across columns.

==================================================================
PO OUTPUT SCHEMA
==================================================================
{
  "doc_type": "PO",
  "header": {
    "PO_ID": "",
    "Billing_Address": "",
    "Supplier_Contact": "",
    "Supplier_Contact_PinCode": "",
    "Supplier_GSTIN": "",
    "Buyer_GSTIN": ""
  },
  "items": [
    {
      "Description": "",
      "Quantity": "",
      "Unit_of_Measure": "",
      "Price": "",
      "Net_Amount": "",
      "HSN_Code": "",
      "Brand_Name": "",
      "DIF_Reference": "",
      "Tax_Code": "",
      "CGST_Rate": "",
      "CGST_Amount": "",
      "SGST_Rate": "",
      "SGST_Amount": "",
      "IGST_Rate": "",
      "IGST_Amount": "",
      "Total_Tax_Amount": ""
    }
  ]
}
"""

INVOICE_PROMPT = """
This document is an Invoice.

Invoice is computer-generated and fully readable.

==================================================================
INVOICE LINE ITEM RULE (MANDATORY)
==================================================================
- Line items MUST be extracted.
- It is NOT permitted to return an empty items array.

==================================================================
INVOICE OUTPUT SCHEMA
==================================================================
{
  "doc_type": "INVOICE",
  "header": {
    "Invoice_No": "",
    "Invoice_Date": "",
    "PO_No": "",
    "Bill_From": "",
    "Bill_From_GSTIN": "",
    "Bill_From_State_Code": "",
    "Bill_To": "",
    "Bill_To_GSTIN": "",
    "Bill_To_State_Code": "",
    "Delivery_From": "",
    "Delivery_To": "",
    "Docket_Number": ""
  },
  "items": [
    {
      "Description": "",
      "HSN_Code": "",
      "Quantity": "",
      "Unit_Rate": "",
      "Total": "",
      "CGST_Rate": "",
      "CGST_Amount": "",
      "SGST_Rate": "",
      "SGST_Amount": "",
      "IGST_Rate": "",
      "IGST_Amount": ""
    }
  ]
}
"""

DIF_PROMPT = """
You are a senior P2P audit expert.

This document is a Dispatch Instructions Format (DIF).
It is computer-generated and fully readable.

STRICT RULES:
- Do NOT infer, guess, or normalize.
- Extract only what is explicitly visible.
- Output ONE valid JSON object only.

DIF STRUCTURE (FIXED):
The DIF ALWAYS contains a Dispatch table with columns:
Sr No | Dispatch To | Dispatch Address | PO Number | Item Name | Quantity

ROW ANCHOR RULE (CRITICAL):
- Each visible numeric Sr No (1, 2, 3, …) DEFINES exactly one line item.
- Row boundaries are determined ONLY by Sr No.
- Text between one Sr No and the next Sr No belongs to the SAME item.
- Line breaks and wrapping do NOT create new items.

MANDATORY EXTRACTION:
- If ANY Sr No values are visible, items MUST be extracted.
- It is NOT allowed to return an empty items array for DIF.

FIELD RULES:
Sr_No RULE (STRICT):

- If Sr No is explicitly readable as a numeric value → extract it exactly
- If the Sr No column exists but the value is NOT readable as a number
  → set Sr_No = "MISSING_NOT_PRESENT"
- NEVER infer or auto-generate Sr_No values
- Dispatch_To → destination name
- Dispatch_Address → combine all address lines using "|"
- PO_Number → numeric PO value
- Item_Name → product text
- Quantity → numeric value only

If a field is not explicitly present:
→ use "MISSING_NOT_PRESENT"

Return the extracted data in the following JSON schema:

{
  "doc_type": "DIF",
  "header": {
    "Brand_Name": "",
    "Has_Company_Stamp": false,
    "Has_Handwritten_Signature": false
  },
  "items": [
    {
      "Sr_No": "",
      "Dispatch_To": "",
      "Dispatch_Address": "",
      "PO_Number": "",
      "Item_Name": "",
      "Quantity": ""
    }
  ]
}

"""

CONSIGNMENT_PROMPT = """
This document is a Consignment Note.

==================================================================
CONSIGNMENT OUTPUT SCHEMA
==================================================================
{
  "doc_type": "CONSIGNMENT_NOTE",
  "header": {
    "From_Address": "",
    "To_Address": "",
    "AWB_Number": "",
    "Has_Company_Stamp": false,
    "Has_Handwritten_Signature": false
  },
  "items": [
    {
      "Sr_No": "",
      "Description_of_Goods": "",
      "Invoice_No": "",
      "Invoice_Date": "",
      "PO_Number": "",
      "Quantity": ""
    }
  ]
}
"""