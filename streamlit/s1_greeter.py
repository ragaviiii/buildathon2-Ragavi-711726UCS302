import streamlit as st

st.title("👋 Greeter")

greetings = {"English": "Hello", "Tamil": "Vanakkam", "Hindi": "Namaste","Telugu":"Namaskaram"}

name = st.text_input("Your name")
language = st.selectbox("Language", list(greetings.keys()))

if st.button("Greet me"):
    if name:
        st.success(f"{greetings[language]}, {name}! 🙏")
    else:
        st.warning("Please type your name first.")

