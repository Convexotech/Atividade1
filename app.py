import streamlit as st



st.title('CALCULADORA DE IMC')
peso = st.number_input('peso: ', value=0.0)
altura  = st.number_input('altura: ')

if st.button('CALCULAR'):
    imc = round(peso/ altura ** 2,1)
    if imc <= 18:
        st.error('EM DESNUTRIÇÃO')
    elif imc > 18  and imc < 24.99:
        st.info('PESO NORMAL')
    elif imc >= 30 and imc <=34.99:
        st.warning('OBESIDADE ...')     


