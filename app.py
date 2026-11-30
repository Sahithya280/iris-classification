import streamlit as st
import joblib
model=joblib.load('log_model.pkl')

st.title('streamlit application')
st.subheader("iris classification")
sp=st.number_input(label='enter sepal length')
sw=st.number_input(label='enter sepal width')
pl=st.number_input(label='enter petal length')
pw=st.number_input(label='enter petal width')
if st.button(label='predict'):
    reponse=model.predict([[sp,sw,pl,pw]])
    st.success(reponse[0])
