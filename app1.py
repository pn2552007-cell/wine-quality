

import streamlit as st

st.title("Wine Quality")
st.header("Feature Information About Wine Quality")
st.subheader("Wine")

st.text("We are using Streamlit")

name = st.text_input("Enter your name")

st.write("Welcome to Wine Quality Prediction!")


st.info("This application predicts wine quality.")

st.success("good prediction.")
st.warning("bad prediction.")
st.metric("average",250)
st.metric("sum",250)


st.number_input("enter age")
st.slider("hours")
st.selectbox("gender",["male","female"])
st.radio("gender",["male,female"])
st.text_area("dhdhdhdh")


col1,col2,col3,col4 = st.columns(4)
tab1,tab2,tab3,tab4 = st.columns(4)

with tab1:
    st.write