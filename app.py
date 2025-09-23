import pickle
import pandas as pd
import streamlit as st
st.title('heart Disease predictor')


pip =pickle.load(open('pipe.pkl','rb'))
# with col1:
Sex = st.radio('sex',['M','F'],horizontal=True)
# with col2:
Age= st.slider('Age',0,100)
col1,col2,col3 =st.columns(3)
with col1:
    RestingBP =st.number_input('Resting blood Sugar',0,200)
with col2:
    Cholesterol	=st.number_input('Colesterol',0,650)
with col3:
    MaxHR = st.number_input('MaxHR',0,250)


col1,col2 = st.columns(2)

with col1:
    fastingBs= st.radio('Fasting Blood Sugar > 120 ',[True,False],horizontal=True)
    FastingBS = int(fastingBs)

    # if (fastingBs == True):
    #     FastingBS=1
    # else:
    #     FastingBS=0
with col2:
    ChestPainType =st.radio('chest pain type',['ATA', 'NAP', 'ASY', 'TA'],horizontal=True)
Oldpeak =st.number_input('oldpeak',0.0,4.0)

col1,col2 = (st.columns(2))
with col1:
    ExerciseAngina=st.radio('Exercise Angina',['Y','N'],horizontal=True)

with col2:
    ST_Slope = st.radio('ST_Slope',['Up', 'Flat', 'Down'],horizontal=True)
RestingECG = st.radio('RestingECG',['Normal', 'ST', 'LVH'],horizontal=True)


data = pd.DataFrame({'Age':Age,'Sex':Sex,'ChestPainType':ChestPainType,'RestingBP':RestingBP,'Cholesterol':Cholesterol,'FastingBS':FastingBS,'RestingECG':RestingECG,'MaxHR':MaxHR,'ExerciseAngina':ExerciseAngina,'Oldpeak':Oldpeak,'ST_Slope':ST_Slope},index=[0])
if st.button('predict'):
    Result= pip.predict(data)
    if (Result == 0):
        st.text('No Risk')
        # Result= 'No Risk'
    else:
        st.text('Risk')
    # st.text(Result)
    # st.table(data)
