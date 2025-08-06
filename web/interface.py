import streamlit as st
from app.analyzer import classify_and_summarize

st.title("📄 SmartDocAI Analyzer")
st.write("Upload a document and let AI classify and summarize it.")

uploaded_file = st.file_uploader("Upload your text or PDF document", type=["txt", "pdf"])

if uploaded_file:
    summary, category = classify_and_summarize(uploaded_file)
    st.subheader("📌 Category:")
    st.write(category)
    st.subheader("📝 Summary:")
    st.write(summary)
