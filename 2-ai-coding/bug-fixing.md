# Bug Fixing: AI Invoice Information Extractor

## 1. Project Name
AI Invoice Information Extractor

## 2. Issue Identified
During deployment of the application on Streamlit Cloud, the application displayed the following error:

```text
Groq API key not found.
Please configure GROQ_API_KEY in Streamlit Secrets or your local .env file.
```

The application could not access the Groq API key required to communicate with the AI model.

## 3. Reason for the Issue
The API key was available in the local environment but was not configured correctly in the Streamlit Cloud deployment environment.

## 4. Original Code
```python
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error(
        "Groq API key not found. "
        "Please configure GROQ_API_KEY in Streamlit Secrets "
        "or your local .env file."
    )
    st.stop()

client = Groq(api_key=api_key)
```

## 5. Change Made
Updated the API key handling to support both local environment variables and Streamlit Cloud Secrets.

## 6. Corrected Code
```python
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
```

## 7. Testing
1. Added the Groq API key to Streamlit Cloud Secrets.
2. Restarted/refreshed the deployed application.
3. Opened the application successfully.
4. Tested invoice information extraction.

## 8. Result
**Improved – Issue resolved.**

The application successfully accessed the Groq API key and was able to run after the configuration was corrected.

## 9. Honest Conclusion
This issue helped me understand the difference between local environment variables and cloud deployment secrets. I learned how to configure API keys securely for a deployed Streamlit application.

## 10. Additional Logic Bug Identified

**Issue:** Previous invoice extraction results could remain stored in Streamlit session state when a new extraction attempt started.

**Reason:** The previous results were not cleared before the new extraction process began.

**Fix applied in `file_extract.py`:**

```python
st.session_state.pop("invoice_results", None)
```

This line clears the previous results before starting a new extraction attempt.

## 11. Automated Testing

**Test file:** `test_bug_fix.py`

**Testing tool:** pytest

**Test command:**

```bash
python3 -m pytest -v test_bug_fix.py
```

**Result: PASSED**

- Tests collected: 1
- Tests passed: 1
- Tests failed: 0

The test verified that previously stored invoice results were removed by the clearing operation.

**Note:** This was a unit test of the clearing operation, not a complete test of a failed extraction inside the Streamlit application.
