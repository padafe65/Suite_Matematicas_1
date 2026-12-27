import streamlit as st
from utils.cargador_archivos import leer_archivo_subido
from modulos.eje_variacional import g8_algebra_basica, g8_polinomios_operaciones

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

if archivo is not None:
    resultado = leer_archivo_subido(archivo)
    with st.expander(f"📄 Archivo cargado: {resultado['nombre']}", expanded=True):
        if resultado["tipo"] == "tabla":
            st.dataframe(resultado["contenido"], use_container_width=True)
        elif resultado["tipo"] == "json":
            st.json(resultado["contenido"])
        elif resultado["tipo"] == "pdf":
            for pag in resultado["contenido"]:
                st.markdown(f"**Página {pag['pagina']}**")
                st.text(pag["texto"][:1500] + ("..." if len(pag["texto"]) > 1500 else ""))
        else:
            st.warning("Formato de archivo no soportado.")

# Enrutamiento por (grado, eje)
if eje == "Variacional / Algebraico":
    if grado == "8.º":
        tema = st.sidebar.selectbox(
            "3. Tema de 8.º:",
            [
                "1. Álgebra Básica (Términos y Geometría)",
                "2. Suma y Resta de Polinomios (Baldor / Symbolab)"
            ]
        )
        if tema.startswith("1."):
            g8_algebra_basica.render()
        else:
            g8_polinomios_operaciones.render()
    elif grado == "9.º":
        st.title("Eje Variacional · Grado 9.º")
        st.info("Aquí cargaremos los módulos de 9.º (Sistemas 2×2, Función lineal/cuadrática, etc.).")
    else:
        st.title(f"Eje Variacional · Grado {grado}")
        st.info("Aún no hay módulos cargados para este grado.")
else:
    st.title(f"Eje: {eje} · Grado {grado}")
    st.info("Este eje está listo en la arquitectura. Lo iremos llenando módulo por módulo.")