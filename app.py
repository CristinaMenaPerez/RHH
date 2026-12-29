import streamlit as st

st.title("Datos de la empresa")
razon_social = st.text_input("Razón social")
rut_empresa = st.text_input("RUT empresa")
tasa_mutual = st.number_input("Tasa mutual (%)", value=0.93)

if st.button("Guardar empresa"):
    st.success("Empresa guardada: " + razon_social)
