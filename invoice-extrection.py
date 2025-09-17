import streamlit as st
from dotenv import load_dotenv
import os
import instructor as ins  # ✅ fixed alias

def main():
    load_dotenv()

    st.set_page_config(page_title="Invoice Extraction Bot")
    st.title("Invoice Extraction Bot")
    st.subheader("I can help you in extracting invoice data")




    # Upload the Invoices PDF files
    pdf = st.file_uploader(
        "Upload invoices here, only PDF files allowed",
        type=["pdf"],
        accept_multiple_files=True
    )

    submit = st.button("Extract Data")

    if submit:
        with st.spinner("Wait for it..."):
            # TODO: processing logic goes here
            st.write()
            st.success("Hope I was able to save your time and effort in extracting invoice data")

if __name__ == "__main__":
    main()
 