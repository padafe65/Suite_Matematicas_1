import base64
import streamlit as st
from utils.cargador_archivos import leer_archivo_subido
from modulos.eje_variacional import (
    g8_algebra_basica,
    g8_polinomios_operaciones,
    g8_polinomios_mult_div,
    g8_productos_notables,
    g8_cocientes_notables,
)
from modulos.eje_aritmetico import g8_polinomios_aritmeticos

st.set_page_config(page_title="Suite Matemáticas (5.º a 11.º)", layout="wide")

st.sidebar.title("📐 Suite Matemáticas")
grado = st.sidebar.selectbox(
    "1. Seleccione el grado:",
    ["5.º", "6.º", "7.º", "8.º", "9.º", "10.º", "11.º"],
    index=3  # Arranca en 8.º
)

eje = st.sidebar.selectbox(
    "2. Seleccione el eje matemático:",
    [
        "Variacional / Algebraico",
        "Numérico / Aritmético",
        "Espacial / Geométrico",
        "Aleatorio / Estadístico"
    ]
)

st.sidebar.divider()
archivo = st.sidebar.file_uploader(
    "📎 Subir guía o banco (.pdf, .xlsx, .csv, .json)",
    type=["pdf", "xlsx", "xls", "csv", "json"]
)

# Guardar o limpiar el archivo en session_state
if archivo is not None:
    nombre = archivo.name
    if nombre.lower().endswith(".pdf"):
        st.session_state["pdf_nombre"] = nombre
        st.session_state["pdf_bytes"] = archivo.getvalue()
        st.sidebar.success(f"PDF listo: {nombre}")
        with st.expander(f"📄 Ver guía cargada: {nombre} (clic para abrir/cerrar)", expanded=False):
            b64 = base64.b64encode(st.session_state["pdf_bytes"]).decode("utf-8")
            st.markdown(
                f'<iframe src="data:application/pdf;base64,{b64}" '
                f'width="100%" height="580" style="border:1px solid #cbd5e1; border-radius:8px;"></iframe>',
                unsafe_allow_html=True,
            )
    else:
        resultado = leer_archivo_subido(archivo)
        with st.expander(f"📄 Archivo cargado: {resultado['nombre']}", expanded=False):
            if resultado["tipo"] == "tabla":
                st.dataframe(resultado["contenido"], use_container_width=True)
            elif resultado["tipo"] == "json":
                st.json(resultado["contenido"])
            else:
                st.warning("Formato de archivo no soportado.")
else:
    st.session_state.pop("pdf_bytes", None)
    st.session_state.pop("pdf_nombre", None)

# Enrutamiento por (grado, eje)
if eje == "Variacional / Algebraico":
    if grado == "8.º":
        tema = st.sidebar.selectbox(
            "3. Tema de 8.º:",
            [
                "1. Álgebra Básica (Términos y Geometría)",
                "2. Suma y Resta de Polinomios (Baldor)",
                "3. Multiplicación y División de Polinomios (Baldor)",
                "4. Productos Notables (Demostración Geométrica)",
                "5. Cocientes Notables (Baldor)"
            ]
        )
        if tema.startswith("1."):
            g8_algebra_basica.render()
        elif tema.startswith("2."):
            g8_polinomios_operaciones.render()
        elif tema.startswith("3."):
            g8_polinomios_mult_div.render()
        elif tema.startswith("4."):
            g8_productos_notables.render()
        else:
            g8_cocientes_notables.render()
    elif grado == "9.º":
        st.title("Eje Variacional · Grado 9.º")
        st.info("Aquí cargaremos los módulos de 9.º (Sistemas 2×2, Función lineal/cuadrática, etc.).")
    else:
        st.title(f"Eje Variacional · Grado {grado}")
        st.info("Aún no hay módulos cargados para este grado.")

elif eje == "Numérico / Aritmético":
    if grado == "8.º":
        g8_polinomios_aritmeticos.render()
    else:
        st.title(f"Eje Numérico / Aritmético · Grado {grado}")
        st.info("Aún no hay módulos cargados para este grado.")

else:
    st.title(f"Eje: {eje} · Grado {grado}")
    st.info("Este eje está listo en la arquitectura. Lo iremos llenando módulo por módulo.")