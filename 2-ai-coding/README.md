# 2-ai-coding
# AI Invoice Information Extractor

## 1. Project Overview

The AI Invoice Information Extractor is a Python-based application that uses Artificial Intelligence to automatically extract important information from invoice documents.

The application reads invoice text files, processes their contents using the Groq AI API, and identifies important details such as company name, customer name, invoice number, invoice date, billing description, subtotal, tax, total amount, and payment status.

The extracted information is displayed in an interactive Streamlit web application. The results are also saved automatically in a Markdown log file and can be downloaded as a CSV file for further analysis.

APP LINK: https://invoiceextractions.streamlit.app/

## 2. Objectives

- Automate the extraction of information from invoice documents.
- Reduce manual effort in invoice data entry.
- Identify important invoice details accurately.
- Organize extracted information in a structured format.
- Maintain an automatic extraction log.
- Allow users to download extracted invoice information as a CSV file.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | AI-powered invoice information extraction |
| Streamlit | Interactive web application |
| Pandas | Data processing and tabular representation |
| JSON | Structured extraction results |
| Python-dotenv | Managing environment variables |
| Markdown | Maintaining extraction logs |

## 4. Project Structure

```text
AI-Invoice-Extractor/
│
├── file_extract.py
├── requirements.txt
├── .env
├── .gitignore
├── log.md
│
└── sample_invoices/
    ├── invoice_1.txt
    ├── invoice_2.txt
    ├── invoice_3.txt
    ├── invoice_4.txt
    └── invoice_5.txt
```

**Note:** The `.env` file stores the API key locally and should not be uploaded to GitHub.

## 5. Features

### 5.1 Invoice Text Processing
- Reads multiple invoice text files from the sample_invoices folder.
- Processes invoice content automatically.
- Supports batch processing of multiple sample invoices.

### 5.2 AI-Based Information Extraction

Uses the Groq API to identify the following details:

- Company Name
- Customer Name
- Invoice Number
- Invoice Date
- Billing Description
- Quantity
- Unit Price
- Subtotal
- Tax
- Total Amount
- Amount Paid
- Balance Due
- Payment Status
- Payment Due Date

### 5.3 Interactive Dashboard

The Streamlit application provides:
- A simple and interactive user interface.
- Display of sample invoice contents.
- An extraction button to process invoices.
- Structured results in a table.

### 5.4 Automatic Logging

The extracted results are automatically stored in `log.md`.

The log includes:
- Invoice file name
- Company name
- Customer name
- Invoice number
- Total amount
- Payment status

### 5.5 CSV Download

Users can download the extracted invoice information as a CSV file for future reference and analysis.

## 6. Sample Invoice Dataset

The project uses five fictional sample invoice text files for testing.

| File Name | Company Name | Invoice Number | Total Amount | Payment Status |
|---|---|---|---|---|
| invoice_1.txt | BrightTech Solutions Pvt. Ltd. | INV-1001 | ₹17,700 | Pending |
| invoice_2.txt | GreenLeaf Technologies | INV-1002 | ₹11,800 | Paid |
| invoice_3.txt | Apex Digital Services | INV-1003 | ₹7,080 | Overdue |
| invoice_4.txt | Nova Marketing Solutions | INV-1004 | ₹9,440 | Partially Paid |
| invoice_5.txt | BlueSky Enterprises | INV-1005 | ₹7,080 | Pending |

## 7. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd AI-Invoice-Extractor
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure the Groq API Key

Create a `.env` file in the project directory.

Add the following:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the example value with your actual Groq API key.

**Important:** Never upload your actual API key or `.env` file to GitHub.

### Step 7: Run the Application

```bash
streamlit run file_extract.py
```

The application will open in your web browser.

## 8. Application Workflow

1. The user opens the Streamlit application.
2. The application reads invoice text files from the sample_invoices folder.
3. The user clicks the Extract Invoice Information button.
4. Invoice content is sent to the Groq AI API.
5. The AI identifies and extracts the required invoice details.
6. The extracted information is converted into structured data.
7. Results are displayed in the Streamlit interface.
8. The extraction results are automatically saved in log.md.
9. Users can download the results as a CSV file.

## 9. Testing and Results

The application was tested using five fictional invoice files.

| Test Case | Expected Result | Status |
|---|---|---|
| Read invoice files | All five files should be read | PASS |
| Extract company details | Company names should be identified | PASS |
| Extract invoice numbers | Invoice numbers should be identified | PASS |
| Extract total amounts | Correct total amounts should be extracted | PASS |
| Identify payment status | Payment status should be identified | PASS |
| Update log file | Results should be saved in log.md | PASS |
| Download CSV | CSV file should download successfully | PASS |

## 10. Deployment

The application can be deployed using Streamlit Community Cloud.

Deployment requirements:

1. Upload the project source code to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Select `file_extract.py` as the main application file.
4. Add the `GROQ_API_KEY` in the Streamlit Secrets settings.
5. Deploy the application.

The API key must be stored securely using Streamlit Secrets and must not be committed to GitHub.
https://invoiceextractions.streamlit.app/

## 11. Future Enhancements

- Support for PDF invoice extraction.
- Support for image-based invoices using OCR.
- Addition of invoice search and filtering.
- Dashboard with total invoice value and payment summaries.
- Export extracted information to Excel.
- Improved validation of extracted invoice details.

## 12. Conclusion

The AI Invoice Information Extractor demonstrates how Artificial Intelligence can simplify invoice data processing. By combining Python, Groq AI, Pandas, and Streamlit, the project automates the extraction of important invoice details and presents them in a structured format.

The application reduces manual data entry, improves information organization, and provides convenient options for logging and downloading extracted results.

---

**Project Name:** AI Invoice Information Extractor

**Programming Language:** Python

**AI Integration:** Groq API

**Framework:** Streamlit
