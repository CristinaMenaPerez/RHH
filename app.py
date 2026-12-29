import streamlit as st

st.title("Datos de la empresa")
razon_social = st.text_input("Razón social")
rut_empresa = st.text_input("RUT empresa")
correo = st.text_input("Correo")
direccion = st.text_input("Dirección")
comuna = st.text_input("Comuna")
representante = st.text_input("Representante legal")
rut_representante = st.text_input("RUT representante")
mutual = st.selectbox("Mutual", ["ACHS", "Mutual de Seguridad", "IST", "ISL"])
tasa_mutual = st.number_input("Tasa mutual (%)", value=0.93)

if st.button("Guardar empresa"):
    st.success("Empresa guardada: " + razon_social)
