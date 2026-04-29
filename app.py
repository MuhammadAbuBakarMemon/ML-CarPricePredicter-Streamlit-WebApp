import streamlit as st
import pickle 

## To load model and label encoder 

# rb = Run Binary 



reg=pickle.load(open("car_model.pkl", "rb"))
le=pickle.load(open("label_encoder.pkl", "rb"))

st.title("Car Price Prediction Muhammad Abu Bakar Memon's Web Application")


car_model = st.selectbox("Select Car Model", le.classes_)

mileage = st.number_input("Enter mileage (in miles)", min_value=0)

age = st.slider("Car Age(year)", 0, 8)

encoded_model = le.transform([car_model])[0]

if st.button("Prediction Price"):
    input_data=[[encoded_model, mileage, age]]
    predicted_price=reg.predict(input_data)
    st.success(f"Estimated Selling Price: {predicted_price[0]}")