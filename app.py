# app.py
import streamlit as st
from model import run_multi_agent_pipeline

st.set_page_config(page_title="AI Content Reviewer", page_icon="🚀")
st.title("AI Content Reviewer 🚀")

with st.form("review_form"):
    title = st.text_input("Project Title")
    script = st.text_area("Script Content")
    reference = st.text_input("Reference URL (optional)")
    tags = st.text_input("Tags (comma separated)")
    description = st.text_area("Description (optional)")

    submitted = st.form_submit_button("Run AI Review")

if submitted:
    data = {
        "title": title,
        "script": script,
        "reference": reference,
        "tags": tags,
        "description": description
    }
    with st.spinner("Running AI agents..."):
        results = run_multi_agent_pipeline(data)

    st.success("Review Complete!")
    
    st.subheader("Script Review")
    st.text(results["script_review"])

    st.subheader("💡 Title Suggestions")
    st.text(results["title_suggestion"])

    st.subheader("📝 Metadata Enhancement")
    st.text(results["metadata_enhancement"])

    st.subheader("Full Results (JSON)")
    st.json(results)
