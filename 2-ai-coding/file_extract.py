
import os
import json
from pathlib import Path

import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("AI Invoice Information Extractor")
st.write(
    "Extract invoice details from email text using Groq AI."
)

# ==========================================
# 2. LOAD API KEY
# ==========================================

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

client = Groq(api_key=API_KEY)

MODEL_NAME = "openai/gpt-oss-120b"


# ==========================================
# 3. INVOICE EXTRACTION FUNCTION
# ==========================================

def extract_invoice_details(invoice_text):

    prompt = f"""
You are an AI invoice information extraction assistant.

Extract information from the invoice email below.

Return ONLY valid JSON with these fields:

{{
    "company_name": "",
    "customer_name": "",
    "invoice_number": "",
    "invoice_date": "",
    "billing_description": "",
    "quantity": "",
    "unit_price": "",
    "subtotal": "",
    "tax": "",
    "total_amount": "",
    "amount_paid": "",
    "balance_due": "",
    "payment_status": "",
    "payment_due_date": ""
}}

RULES:
1. Extract only information present in the email.
2. Do not invent missing information.
3. If a field is unavailable, return "Not provided".
4. Preserve the payment status stated in the email.
5. Return the amount with its currency where available.
6. Do not include explanations outside JSON.

INVOICE EMAIL:
{invoice_text}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content.strip()

    # Remove JSON code fences if present
    if result.startswith("```"):
        result = result.replace("```json", "")
        result = result.replace("```", "").strip()

    return json.loads(result)


# ==========================================
# 4. READ SAMPLE INVOICE FILES
# ==========================================

def read_sample_invoices():

    invoice_folder = BASE_DIR / "sample_invoices"

    invoice_files = sorted(invoice_folder.glob("*.txt"))

    invoices = []

    for file_path in invoice_files:

        with open(file_path, "r", encoding="utf-8") as file:
            invoice_text = file.read()

        invoices.append({
            "file_name": file_path.name,
            "invoice_text": invoice_text
        })

    return invoices


# ==========================================
# 5. UPDATE LOG FILE
# ==========================================

def update_log(results):

    log_path = BASE_DIR / "log.md"

    table = [
        "| File Name | Company Name | Customer Name | Invoice Number | Total Amount | Payment Status |",
        "|---|---|---|---|---|---|"
    ]

    for item in results:

        table.append(
            f"| {item['File Name']} "
            f"| {item['Company Name']} "
            f"| {item['Customer Name']} "
            f"| {item['Invoice Number']} "
            f"| {item['Total Amount']} "
            f"| {item['Payment Status']} |"
        )

    log_content = """# AI Invoice Information Extractor – Log

## Project Details
- Project Name: AI Invoice Information Extractor
- AI Model: Groq
- Framework: Streamlit
- Programming Language: Python

## Invoice Extraction Results

""" + "\n".join(table) + """

## Testing Status
- Invoice files processed: """ + str(len(results)) + """
- Extraction completed successfully.
"""

    log_path.write_text(log_content, encoding="utf-8")


# ==========================================
# 6. STREAMLIT USER INTERFACE
# ==========================================

st.subheader("Invoice Files")

sample_invoices = read_sample_invoices()

if not sample_invoices:
    st.warning("No invoice files found in the sample_invoices folder.")
    st.stop()

st.write(f"Found {len(sample_invoices)} sample invoice files.")

for invoice in sample_invoices:
    with st.expander(invoice["file_name"]):
        st.text(invoice["invoice_text"])


# ==========================================
# 7. GENERATE EXTRACTION RESULTS
# ==========================================

if st.button("Extract Invoice Information", type="primary"):

    extracted_results = []

    progress = st.progress(0)
    status = st.empty()

    for index, invoice in enumerate(sample_invoices):

        status.write(
            f"Processing {invoice['file_name']}..."
        )

        try:

            details = extract_invoice_details(
                invoice["invoice_text"]
            )

            extracted_results.append({
                "File Name": invoice["file_name"],
                "Company Name": details.get("company_name", "Not provided"),
                "Customer Name": details.get("customer_name", "Not provided"),
                "Invoice Number": details.get("invoice_number", "Not provided"),
                "Invoice Date": details.get("invoice_date", "Not provided"),
                "Billing Description": details.get("billing_description", "Not provided"),
                "Quantity": details.get("quantity", "Not provided"),
                "Unit Price": details.get("unit_price", "Not provided"),
                "Subtotal": details.get("subtotal", "Not provided"),
                "Tax": details.get("tax", "Not provided"),
                "Total Amount": details.get("total_amount", "Not provided"),
                "Amount Paid": details.get("amount_paid", "Not provided"),
                "Balance Due": details.get("balance_due", "Not provided"),
                "Payment Status": details.get("payment_status", "Not provided"),
                "Payment Due Date": details.get("payment_due_date", "Not provided")
            })

        except json.JSONDecodeError:
            st.error(
                f"Invalid JSON received for {invoice['file_name']}."
            )

        except Exception as error:
            st.error(
                f"Could not process {invoice['file_name']}: {error}"
            )

        progress.progress((index + 1) / len(sample_invoices))

    status.empty()

    if extracted_results:

        results_df = pd.DataFrame(extracted_results)

        st.success(
            f"Successfully extracted {len(extracted_results)} invoice(s)."
        )

        st.subheader("Extracted Invoice Details")

        st.dataframe(
            results_df,
            use_container_width=True,
            hide_index=True
        )

        # Save results as CSV
        csv_data = results_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Invoice Results CSV",
            data=csv_data,
            file_name="invoice_extraction_results.csv",
            mime="text/csv"
        )

        # Update log file
        update_log(extracted_results)

        st.success("Extraction results saved to log.md.")

    else:
        st.error("No invoice details could be extracted.")
