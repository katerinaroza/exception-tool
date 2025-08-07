import streamlit as st
import pandas as pd
import numpy as np
import io

st.set_page_config(page_title="Exception Review Tool", layout="wide")
st.title("Exception Review Tool")
st.caption("Review flagged records by exception type and record decisions.")

# File upload
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    exception_flags = [col for col in df.columns if col.startswith("Flag_")]
    decision_options = ["", "Pass", "Flag", "Needs Review"]
    
    # Add decision columns for each exception type if not already present
    for flag in exception_flags:
        decision_col = flag.replace("Flag_", "Decision_")
        if decision_col not in df.columns:
            df[decision_col] = ""

    st.subheader("Summary")
    summary_data = {
        "Exception Type": [],
        "Flagged Records": [],
        "Percentage": []
    }
    total = len(df)
    for flag in exception_flags:
        count = df[flag].sum()
        summary_data["Exception Type"].append(flag.replace("Flag_", ""))
        summary_data["Flagged Records"].append(int(count))
        summary_data["Percentage"].append(f"{(count/total)*100:.1f}%")
    st.dataframe(pd.DataFrame(summary_data))

    st.subheader("Filter Options")
    col1, col2 = st.columns(2)
    with col1:
        selected_entity = st.selectbox("Filter by Entity", ["All"] + sorted(df["Entity"].unique().tolist()))
    with col2:
        selected_reviewer = st.selectbox("Filter by Reviewer", ["All"] + sorted(df["Reviewer"].unique().tolist()))

    if selected_entity != "All":
        df = df[df["Entity"] == selected_entity]
    if selected_reviewer != "All":
        df = df[df["Reviewer"] == selected_reviewer]

    st.markdown("---")
    for flag in exception_flags:
        st.markdown(f"### {flag.replace('Flag_', '')} Exceptions")
        filtered = df[df[flag]]
        decision_col = flag.replace("Flag_", "Decision_")

        for i in filtered.index:
            record_id = filtered.at[i, "Record ID"]
            entity = filtered.at[i, "Entity"]
            pdf = filtered.at[i, "PDF_Link"]
            current_decision = filtered.at[i, decision_col]

            st.write(f"**Record {record_id} – {entity}**")
            st.markdown(f"[View Document]({pdf})")
            df.at[i, decision_col] = st.selectbox(f"Decision for Record {record_id}", decision_options, index=decision_options.index(current_decision), key=f"{flag}_{i}")

        st.markdown("---")

    # Download reviewed data
    def to_excel_bytes(df):
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name="Reviewed Data")
            pd.DataFrame(summary_data).to_excel(writer, index=False, sheet_name="Summary")
            for flag in exception_flags:
                sub = df[df[flag]]
                sub.to_excel(writer, index=False, sheet_name=flag.replace("Flag_", ""))
        return output.getvalue()

    st.download_button(
        label="Download Reviewed File",
        data=to_excel_bytes(df),
        file_name="exception_review_output.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
else:
    st.info("Upload a CSV to begin reviewing exceptions.")