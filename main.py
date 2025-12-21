import streamlit as st
import joblib
import numpy as np

model= joblib.load('Random_search.pkl')
st.title("Souvik ML House Price Prediction")
st.markdown('-----')

bedroom=st.number_input("Number of Bedroom",min_value=0,value=0)
bathroom=st.number_input("Number of Bathroom",min_value=0,value=0)
living_area =st.number_input("Enter the living area size",min_value=0,value=2000)
condition_of_house=st.number_input("Condition of house (rate out of 10)",min_value=0,value=3)
number_of_school=st.number_input("School min value",min_value=0,value=0)

st.markdown("---")

x=[[bedroom,bathroom,living_area,condition_of_house,number_of_school]]

prediction=st.button("Predict")
if condition_of_house<=10:
    if prediction:
        X_array=np.array(x)
        price=int(model.predict(X_array).item())
        st.write(f"House price in ₹ ={price}")

    else:
        st.write("Please click on the predict button")
else:
    st.write("Please enter valid input for Condition of House")

st.markdown('-----')







