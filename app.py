import streamlit as st

st.title("My first project")
st.write("Това е моето първо Streamlit приложение 👋")

name = st.text_input("Въведи име:")

if st.button("Поздрави ме"):
    if name.strip() == "":
        st.warning("Моля, въведи име!")
    else:
        st.success(f"Здравей, {name}! Радвам се да те видя 😊")
