import streamlit as st
import requests
import pandas as pd

st.title("SPICE Netlist Analyzer")

uploaded_file = st.file_uploader("Upload a SPICE netlist (.cir or .spice)", type=['cir', 'spice'])

if uploaded_file is not None:
    files = {"file": uploaded_file.getvalue()}

    # Send to FastAPI backend
    response = requests.post("http://localhost:8000/analyze", files=files)

    if response.status_code == 200:
        data = response.json()

        st.subheader(f"Circuit: {data['title']}")

        # Display validation errors
        if data['validation_errors']:
            st.error("Validation Issues:")
            for err in data['validation_errors']:
                st.write(f"- {err}")
        else:
            st.success("Circuit validation passed!")

        # Display voltages
        if data['dc_voltages']:
            st.subheader("DC Analysis Results")
            df = pd.DataFrame(list(data['dc_voltages'].items()), columns=['Node', 'Voltage (V)'])
            st.table(df)

        # Display components
        st.subheader("Components")
        comp_df = pd.DataFrame(data['components'])
        st.table(comp_df)
    else:
        st.error("Error analyzing netlist.")
