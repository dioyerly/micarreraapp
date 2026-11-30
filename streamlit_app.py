"""Mapa de mi carrera — versión para Streamlit.

Muestra la app (un solo HTML) a pantalla completa. Todo se procesa en el
navegador de cada estudiante: los archivos no se suben al servidor.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Mapa de mi carrera",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Quita el menú, el encabezado y los márgenes de Streamlit para que la app ocupe toda la pantalla.
st.markdown(
    """
    <style>
      #MainMenu, header[data-testid="stHeader"], footer, [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"] {display: none !important;}
      html, body, .stApp {background: #0E1430;}
      .block-container, [data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
      [data-testid="stVerticalBlock"] {gap: 0 !important;}
      iframe {display: block; width: 100% !important; height: 100vh !important; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).with_name("mapa-de-mi-carrera.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=True)
