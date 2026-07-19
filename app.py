import streamlit as st

st.title("Symbol to Letter Converter")

text = st.text_input("Type your text:")

if text:
    text = text.replace(".", "I")
    text = text.replace("+", "L")
    text = text.replace("-", "O")
    text = text.replace("*", "V")
    text = text.replace("!", "E")
    text = text.replace("?", "Y")
    text = text.replace("÷", "O")
    text = text.replace("×", "U")

    st.subheader("Output:")
    st.write(text)