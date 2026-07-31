import streamlit as st

st.title("My first streamlit app")

st.write("Welcome to my first Streamlit App")

name = st.text_input("Enter your name:")

st.success("Hello " + name + "! Welcome to the app.")


feeling = st.selectbox("How are you feeling today?", 
                       ["Happy", "Sad", "Angry", "Calm"])

if feeling == "Happy":
    st.balloons()
    st.write("Yayyyy!!!!")
elif feeling == "Calm":
    st.balloons()
    st.write("Good for you !")
else: 
    st.write("Hope you feel better soon!")