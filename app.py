import streamlit as st
import pandas as pd
import numpy as np

st.title("Mi Primera App en Streamlit")

st.sidebar.header("Panel de Control")
opcion = st.sidebar.selectbox(
    "Selecciona una sección:",
    ["Inicio", "Datos", "Gráficos", "Interactivo"]
)

if opcion == "Inicio":
    st.header("¡Bienvenido!")
    st.write("Esta es una aplicación simple hecha con Streamlit.")
    nombre = st.text_input("¿Cómo te llamas?")
    if nombre:
        st.success(f"¡Hola {nombre}!")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Usuarios", "1,234", "+12%")
    with col2:
        st.metric("Visitas", "5,678", "+8%")
    with col3:
        st.metric("Rating", "4.8", "+0.2")

elif opcion == "Datos":
    st.header("Visualización de Datos")
    df = pd.DataFrame({
        'Producto': ['A', 'B', 'C', 'D', 'E'],
        'Ventas': np.random.randint(100, 500, 5),
        'Precio': np.random.uniform(10, 100, 5).round(2)
    })
    st.dataframe(df, use_container_width=True)
    st.write(df.describe())

elif opcion == "Gráficos":
    st.header("Gráficos")
    chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['A', 'B', 'C'])
    st.line_chart(chart_data)
    st.area_chart(chart_data)

elif opcion == "Interactivo":
    st.header("Elementos Interactivos")
    edad = st.slider("¿Cuántos años tienes?", 0, 100, 25)
    st.write(f"Tienes {edad} años")
    if st.button("¡Presiona aquí!"):
        st.balloons()

st.divider()
st.caption("Creado con Streamlit")
