import numpy as np
import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

st.title("WebApp Using Streamlit")
st.title("Case Study on Diamond dataset")
data=sns.load_dataset("diamonds")
st.write("Shape of Dataset",data.shape)
menu=st.sidebar.radio("Menu",["home","Prediction Price"])

if menu=="home":
    st.header("Tabular Data of a Diamond")
    if st.checkbox("Tabular Data"):
        st.table(data.head(100))

    st.header("Statistical Summary of a  dataframe") 
    if st.checkbox("Statistics"):
        st.table(data.describe())  

    st.title("Graphs")
    graph=st.selectbox("Different Types of Graphs",["Scatter Plot","Bar Graph"])
    if graph=="Scatter Plot":
        fig,ax=plt.subplots(figsize=(10,5))
        sns.scatterplot(data=data,x="carat",y="price",hue="cut")
        st.pyplot(fig)

    if graph=="Bar Graph":
        fig,ax=plt.subplots(figsize=(6,5))
        sns.barplot(data=data,x="carat",y="price",hue="cut")
        st.pyplot(fig)


     
