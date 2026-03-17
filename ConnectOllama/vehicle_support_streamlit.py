import streamlit as st
from vehicle_support_assistant import build_prompt, ask_ollama, try_parse_json, SAMPLE_ISSUES

st.set_page_config(page_title="Vehicle Support Assistant", layout="wide")
st.title("Vehicle Support Assistant")

if 'history' not in st.session_state:
    st.session_state['history'] = []

with st.sidebar:
    st.header("Options")
    sample = st.selectbox("Pick a sample issue", ["(none)"] + SAMPLE_ISSUES)
    if st.button("Use sample") and sample != "(none)":
        st.session_state['issue_text'] = sample

st.subheader("Describe the vehicle issue")
issue = st.text_area("Issue", value=st.session_state.get('issue_text', ''), key='issue_text', height=140)

col_main, col_side = st.columns([3, 1])

with col_side:
    st.info("Using Ollama endpoint configured in the assistant script.")
    if st.button("Analyze"):
        user_issue = st.session_state.get('issue_text', '').strip()
        if not user_issue:
            st.warning("Please enter an issue or pick a sample.")
        else:
            prompt = build_prompt(user_issue)
            with st.spinner("Contacting model..."):
                try:
                    raw_output = ask_ollama(prompt)
                except Exception as e:
                    st.error(f"Error contacting model: {e}")
                    raw_output = None

            if raw_output:
                parsed = try_parse_json(raw_output)
                entry = {"issue": user_issue, "raw": raw_output, "json": parsed}
                st.session_state.history.insert(0, entry)

with col_main:
    st.subheader("Latest Analysis")
    if st.session_state.history:
        entry = st.session_state.history[0]
        st.write("**Issue:**", entry['issue'])
        if entry['json'] is not None:
            parsed = entry['json']
            st.write("**Issue Category:**", parsed.get('issue_category', 'N/A'))
            st.write("**Severity:**", parsed.get('severity', 'N/A'))

            st.write("**Possible Causes:**")
            for p in parsed.get('possible_causes', []):
                st.write("- ", p)

            st.write("**Immediate Actions:**")
            for p in parsed.get('immediate_actions', []):
                st.write("- ", p)

            st.write("**Visit Service Center When:**")
            for p in parsed.get('visit_service_center_when', []):
                st.write("- ", p)

            st.subheader("Customer Message")
            st.write(parsed.get('customer_message', ''))
        else:
            st.warning("Model returned non-JSON output. See raw output below.")
            st.code(entry['raw'])

        st.markdown("---")
        st.subheader("Raw Model Output (debug)")
        st.code(entry['raw'])
        st.subheader("Structured JSON")
        st.json(entry['json'])
    else:
        st.info("No analysis yet. Enter an issue and click Analyze.")

st.markdown("---")
st.subheader("History")
for i, h in enumerate(st.session_state.history):
    with st.expander(f"#{i+1}: {h['issue']}"):
        st.write("Raw:")
        st.code(h['raw'])
        st.write("Structured:")
        st.json(h['json'])

st.caption("Run this app with: `streamlit run ConnectOllama/vehicle_support_streamlit.py`")
