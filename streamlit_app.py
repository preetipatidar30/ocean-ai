import streamlit as st
import requests
import os

st.set_page_config(page_title="Autonomous QA Agent", layout="wide")

st.title("Autonomous QA Agent — Test Case & Selenium Script Generation")

with st.sidebar:
    st.header("Backend settings")
    backend = st.text_input("Backend URL", value="http://localhost:8000")

st.header("Upload Assets")
uploaded = st.file_uploader("Upload support documents and checkout.html (multiple)", accept_multiple_files=True, type=['pdf','md','txt','json','html'])
if uploaded:
    if st.button("Build Knowledge Base"):
        files = []
        for f in uploaded:
            files.append(('files', (f.name, f.getvalue(), f.type)))
        resp = requests.post(f"{backend}/ingest", files=files)
        st.write(resp.json())

st.header("Agent — Generate Test Cases")
query = st.text_input("Enter query (e.g., Generate all positive and negative test cases for the discount code feature.)")
if st.button("Generate Test Cases"):
    resp = requests.post(f"{backend}/generate_testcases", data={'query': query})
    st.json(resp.json())

st.header("Select Test Case → Generate Selenium Script")
tc_id = st.text_input("Enter Test Case ID (e.g., TC-001)")
if st.button("Generate Selenium Script"):
    resp = requests.post(f"{backend}/generate_script", data={'testcase_id': tc_id})
    data = resp.json()
    st.code(data.get('script',''), language='python')
