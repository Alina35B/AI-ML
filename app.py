import streamlit as st
st.title("Iris Flower Prediction")
sepal_length=st.number_input("Sepal Length")
sepal_width=st.number_input("Sepal Width")
petal_length=st.number_input("Petal Length")
petal_width=st.number_input("Petal Width")
if st.button("Predict"):
    if petal_length<2:
        st.success("Iris Setosa")
    elif petal_length<5:
        st.success("Iris Versicolor")
    else:
        st.success("Iris Virginica")