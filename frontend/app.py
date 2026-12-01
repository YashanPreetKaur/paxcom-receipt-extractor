
import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Receipt Extractor",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 AI-Powered Receipt Extractor")
st.write("Upload a receipt image or PDF to extract its details automatically.")

st.divider()

# Receipt upload section
st.subheader("Upload Receipt")

uploaded_file = st.file_uploader(
    "Choose a receipt",
    type=["png", "jpg", "jpeg", "pdf"]
)

if uploaded_file is not None:
    if st.button("Extract Receipt Details"):
        with st.spinner("Processing your receipt..."):
            try:
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type
                    )
                }

                response = requests.post(
                    f"{API_URL}/upload",
                    files=files,
                    timeout=120
                )

                response.raise_for_status()
                result = response.json()

                st.success("Receipt processed successfully!")

                st.subheader("Extracted Information")
                st.json(result["extracted_data"])

                st.subheader("Original OCR Text")
                st.text(result["raw_text"])

            except requests.exceptions.RequestException as e:
                st.error(f"API Error: {e}")

st.divider()

# Previously uploaded receipts
st.subheader("📋 Receipt History")

if st.button("Refresh Receipt History"):
    st.rerun()

try:
    response = requests.get(f"{API_URL}/receipts", timeout=10)
    response.raise_for_status()

    receipts = response.json()

    if receipts:
        df = pd.DataFrame(receipts)

        display_columns = [
            "id",
            "filename",
            "merchant_name",
            "date",
            "total_amount",
            "created_at"
        ]

        st.dataframe(
            df[display_columns],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No receipts uploaded yet.")

except requests.exceptions.RequestException:
    st.warning("Backend API is not running. Start the backend to view receipts.")
