import streamlit as st

st.title("Marshalling prototype")
name = st.text_input("Port name")
file = st.file_uploader("Upload a photo/document")

if st.button("Submit"):
    st.success(f"Saved: {name} | file: {file.name if file else 'none'}")

