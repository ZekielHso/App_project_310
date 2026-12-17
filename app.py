import pandas as pd
import plotly.express as px  # type: ignore
import streamlit as st

car_data = pd.read_csv('vehicles_us.csv')

st.header('Análisis de datos de vehículos en venta')

hist_button = st.button('Construir histograma')

if hist_button:
    st.write(
        'Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    fig = px.Figure(data=[px.Histogram(x=car_data['odmeter'])])
    fig.update_layaout(title_text='Distribución del Odómetro')

    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:

    st.write('Creación de un gráfico de dispersión para el conjunto de datos de anuncios de venta de coches')

    fig_scatter = px.scatter(car_data, x='odometer', y='price')

    st.plotly_chart(fig_scatter, use_container_width=True)
