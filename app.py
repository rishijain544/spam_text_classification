# pip install -U streamlit
# pip install -U plotly
import streamlit as st
import pickle

model= pickle.load(open('model.pkl','rb'))
st.title('predicting if message is spam or not')

message= st.text_input('Enter a message')

submit=st.button('predict')
if submit:
    prediction= model.predict([message])
    if prediction[0]=='spam':
        st.warning('This message is spam')
    else:
        st.success('This message is Legit(HAM)')
        
st.balloons()