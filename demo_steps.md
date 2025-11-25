Demo Steps (recommended for 5-10 minute video)
1. Start backend: `bash run_backend.sh`
2. Start Streamlit: `bash run_streamlit.sh`
3. In Streamlit, upload `checkout.html` and files under `support_docs/` or just upload the folder files.
4. Click 'Build Knowledge Base' — show "ingest_result".
5. In Agent, request: "Generate all positive and negative test cases for the discount code feature."
6. Show the produced test cases.
7. Input a test case id (e.g., TC-001) and click 'Generate Selenium Script'.
8. Copy the generated script, run it locally with Selenium and ChromeDriver.
