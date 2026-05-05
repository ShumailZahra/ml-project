import streamlit as st
import joblib as jb
import numpy as np

st.title("My First ML Project")
st.set_page_config(
    page_title="Cardiotocography",
    page_icon="🧊", 
    layout="wide"  
)

model = jb.load('log_best_model.joblib')


val1 = st.number_input("Enter Feature 1 value", value=0.0)
val2 = st.number_input("Enter Feature 2 value", value=0.0)
val3 = st.number_input("Enter Feature 3 value", value=0.0)
val4 = st.number_input("Enter Feature 4 value", value=0.0)
val5 = st.number_input("Enter Feature 5 value", value=0.0)
val6 = st.number_input("Enter Feature 6 value", value=0.0)
val7 = st.number_input("Enter Feature 7 value", value=0.0)
val8 = st.number_input("Enter Feature 8 value", value=0.0)
val9 = st.number_input("Enter Feature 9 value", value=0.0)
val10 = st.number_input("Enter Feature 10 value", value=0.0)
val11 = st.number_input("Enter Feature 11 value", value=0.0)
val12 = st.number_input("Enter Feature 12 value", value=0.0)
val13 = st.number_input("Enter Feature 13 value", value=0.0)
val14 = st.number_input("Enter Feature 14 value", value=0.0)
val15 = st.number_input("Enter Feature 15 value", value=0.0)
val16 = st.number_input("Enter Feature 16 value", value=0.0)
val17 = st.number_input("Enter Feature 17 value", value=0.0)
val18 = st.number_input("Enter Feature 18 value", value=0.0)
if st.button("Predict"):
     input_data = np.array([[val1, val2, val3, val4, val5, val6, val7, val8, val9, val10, val11,val12, val13, val14, val15, val16, val17, val18]])
     prediction = model.predict(input_data)


     if prediction[0] == 1:
        st.success("Result: Normal Class (1)")
     else: 
        if prediction[0] == 2:
         st.success("Result: Suspect Class (2)")
        else:
         st.error("Result: Pathology Class (3)")  
                    
        