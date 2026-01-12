import streamlit as st
from models.text_classifier import predict_scam

st.set_page_config(page_title="Rental / PG Scam Detection")

st.title("🏠 Rental / PG Housing Scam Detection")

text = st.text_area("Enter Advertisement Text", height=200)

if st.button("Check"):
    if not text.strip():
        st.warning("Please enter advertisement text")
    else:
        st.success(predict_scam(text))
