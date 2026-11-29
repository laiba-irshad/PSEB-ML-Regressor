import streamlit as st
import pickle


st.header("PSEB ML Regressor")


with open("model.pkl", "rb") as file:
    model = pickle.load(file)


yoe = st.number_input(label="Enter Years of Experience",min_value=0.0, max_value=11.0, value=2.0, step=0.5)

if st.button("Predict"):
    prediction = model.predict([[yoe]])
    st.success(prediction[0])