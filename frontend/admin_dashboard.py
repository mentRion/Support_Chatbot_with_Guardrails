import os
import requests
import streamlit as st

API_URL = os.getenv("GUARDAI_API_URL", "http://127.0.0.1:8000")
st.set_page_config(page_title="GuardAI Admin", page_icon="📊", layout="wide")
st.title("GuardAI — Admin Dashboard")
st.caption("Development dashboard. Secure the admin API before production.")

try:
    analytics = requests.get(f"{API_URL}/api/admin/analytics", timeout=10)
    analytics.raise_for_status()
    data = analytics.json()
    a, b, c, d = st.columns(4)
    a.metric("Conversations", data["total_conversations"])
    b.metric("Answered", data["answered_conversations"])
    c.metric("Human handoffs", data["human_handoffs"])
    d.metric("Guardrail blocks", data["guardrail_blocks"])
    st.metric("Handoff rate", f'{data["handoff_rate_percent"]}%')
    st.metric("Average response time", f'{data["average_response_ms"]} ms')

    st.subheader("Handoff queue")
    response = requests.get(f"{API_URL}/api/admin/handoffs", timeout=10)
    response.raise_for_status()
    items = response.json().get("items", [])
    if items:
        st.dataframe(items, use_container_width=True)
    else:
        st.info("No handoffs recorded yet.")
except requests.RequestException:
    st.error("Could not reach the GuardAI API. Start FastAPI and try again.")
