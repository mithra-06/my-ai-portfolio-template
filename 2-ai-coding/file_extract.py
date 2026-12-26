
import os
import json
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Invoice Information Extractor",
    page_icon="📄",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
INVOICE_DIR = BASE_DIR / "sample_invoices"
LOG_FILE = BASE_DIR / "log.md"

MODEL_NAME = "openai/gpt-oss-120b"


# =====================================================
# 2. LOAD API KEY
# =====================================================

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error(
        "Groq API key not found. "
        "Please configure GROQ_API_KEY in Streamlit Secrets "
        "or your local .env file."
    )
    st.stop()

client = Groq(api_key=api_key)


# =====================================================
# 3. PAGE TITLE AND DESCRIPTION
# =====================================================

st.title("📄 AI Invoice Information Extractor")

st.write(
    "Extract important information from invoice documents "
    "using Artificial Intelligence."
)

st.caption(
    "This application uses Groq AI to process invoice text "
    "and generate structured information."
)

st.divider()


# =====================================================
# 4. REQUIRED EXTRACTION FIELDS
# =====================================================

FIELDS = [
    "company_name",
    "customer_name",
    "invoice_number",
    "invoice_date",
    "billing_description",
    "quantity",
    "unit_price",
    "subtotal",
    "tax",
    "total_amount",
    "amount_paid",
    "balance_due",
    "payment_status",
    "payment_due_date"
]


# =====================================================
# 5. AI INVOICE EXTRACTION
# =====================================================

def extract_invoice_details(invoice_text):

    prompt = f"""
You are an AI Invoice Information Extraction Assistant.

Read the invoice content carefully and extract the
following information.

Return ONLY a valid JSON object.

Required fields:
{FIELDS}

Rules:
1. Extract information only from the given invoice.
2. Never invent missing information.
3. If a field is unavailable, return "Not provided".
4. Preserve the original currency and amount format.
5. Preserve the payment status stated in the invoice.
6. Do not calculate or assume missing values.
7. Return valid JSON without Markdown formatting.

INVOICE CONTENT:
{invoice_text}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You extract invoice information accurately. "
                    "Return only valid JSON."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1
    )

    result = response.choices[0].message.content

    if not result:
        raise ValueError("The AI returned an empty response.")

    # Remove Markdown JSON code fences if present.
    result = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        result.strip(),
        flags=re.IGNORECASE
    )

    extracted_data = json.loads(result)

    if not isinstance(extracted_data, dict):
        raise ValueError("The AI response is not a JSON object.")

    # Ensure every required field exists.
    final_data = {}

    for field in FIELDS:
        value = extracted_data.get(field, "Not provided")

        if value is None or str(value).strip() == "":
            value = "Not provided"

        final_data[field] = str(value)

    return final_data


# =====================================================
# 6. READ SAMPLE INVOICE FILES
# =====================================================

def read_sample_invoices():

    invoices = []

    if not INVOICE_DIR.exists():
        st.error("The sample_invoices folder was not found.")
        return invoices

    invoice_files = sorted(INVOICE_DIR.glob("*.txt"))

    for file_path in invoice_files:

        try:
            invoice_text = file_path.read_text(
                encoding="utf-8"
            )

            if invoice_text.strip():
                invoices.append({
                    "file_name": file_path.name,
                    "content": invoice_text
                })

        except OSError as error:
            st.warning(
                f"Could not read {file_path.name}: {error}"
            )

    return invoices


# =====================================================
# 7. UPDATE MARKDOWN LOG FILE
# =====================================================

def update_log(results):

    log_content = """# AI Invoice Information Extractor – Log

## Project Details
- Project Name: AI Invoice Information Extractor
- AI Model: Groq
- Framework: Streamlit
- Programming Language: Python

## Invoice Extraction Results

| File Name | Company Name | Customer Name | Invoice Number | Total Amount | Payment Status |
|---|---|---|---|---|---|
"""

    for result in results:

        log_content += (
            f"| {result['File Name']} "
            f"| {result['company_name']} "
            f"| {result['customer_name']} "
            f"| {result['invoice_number']} "
            f"| {result['total_amount']} "
            f"| {result['payment_status']} |\n"
        )

    log_content += f"""
## Testing Status
- Invoice files processed successfully: {len(results)}
- Extraction completed successfully.
"""

    LOG_FILE.write_text(
        log_content,
        encoding="utf-8"
    )


# =====================================================
# 8. DISPLAY SAMPLE INVOICES
# =====================================================

invoices = read_sample_invoices()

st.subheader("Sample Invoice Documents")

if invoices:

    st.success(
        f"{len(invoices)} invoice files found successfully."
    )

    for invoice in invoices:

        with st.expander(invoice["file_name"]):

            st.text(invoice["content"])

else:
    st.warning(
        "No invoice files found. "
        "Add .txt files to the sample_invoices folder."
    )


# =====================================================
# 9. EXTRACT INVOICE INFORMATION
# =====================================================

st.divider()

st.subheader("Invoice Information Extraction")

if st.button(
    "Extract Invoice Information",
    type="primary",
    disabled=not invoices
):

    # BUG FIX:
    # Clear previous results before starting a new extraction attempt.
    st.session_state.pop("invoice_results", None)

    results = []
    errors = []

    progress_bar = st.progress(0)

    status_text = st.empty()

    for index, invoice in enumerate(invoices):

        file_name = invoice["file_name"]

        status_text.info(
            f"Processing {file_name}..."
        )

        try:

            extracted_data = extract_invoice_details(
                invoice["content"]
            )

            extracted_data["File Name"] = file_name

            results.append(extracted_data)

        except Exception as error:

            errors.append({
                "file_name": file_name,
                "error": str(error)
            })

        progress_bar.progress(
            (index + 1) / len(invoices)
        )

    status_text.empty()

    if results:

        st.session_state["invoice_results"] = results

        try:
            update_log(results)

            st.success(
                f"Successfully extracted "
                f"{len(results)} invoice(s)."
            )

            st.info("Extraction results saved to log.md.")

        except OSError as error:

            st.error(
                f"Could not update log.md: {error}"
            )

    if errors:

        st.warning(
            f"{len(errors)} invoice(s) could not be processed."
        )

        for error in errors:

            st.error(
                f"{error['file_name']}: {error['error']}"
            )


# =====================================================
# 10. DISPLAY EXTRACTION RESULTS
# =====================================================

if "invoice_results" in st.session_state:

    results = st.session_state["invoice_results"]

    st.divider()

    st.subheader("Extracted Invoice Information")

    dataframe = pd.DataFrame(results)

    display_columns = [
        "File Name",
        "company_name",
        "customer_name",
        "invoice_number",
        "invoice_date",
        "billing_description",
        "quantity",
        "unit_price",
        "subtotal",
        "tax",
        "total_amount",
        "amount_paid",
        "balance_due",
        "payment_status",
        "payment_due_date"
    ]

    dataframe = dataframe[display_columns]

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True
    )

    # =================================================
    # 11. DISPLAY INDIVIDUAL INVOICE DETAILS
    # =================================================

    st.subheader("Detailed Invoice Results")

    for result in results:

        with st.expander(
            f"Details: {result['File Name']}"
        ):

            for field in FIELDS:

                st.write(
                    f"**{field.replace('_', ' ').title()}:** "
                    f"{result[field]}"
                )

    # =================================================
    # 12. DOWNLOAD CSV
    # =================================================

    st.divider()

    st.subheader("Download Results")

    csv_data = dataframe.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Download Invoice Results as CSV",
        data=csv_data,
        file_name="invoice_extraction_results.csv",
        mime="text/csv"
    )


# =====================================================
# 13. FOOTER
# =====================================================

st.divider()

st.caption(
    "AI Invoice Information Extractor | "
    "Powered by Python, Groq AI, Pandas and Streamlit"
)

st.caption(
    "Note: AI-extracted information should be checked "
    "against the original invoice before use."
)
