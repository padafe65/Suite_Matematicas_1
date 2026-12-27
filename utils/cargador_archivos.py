import json
from io import BytesIO
from pathlib import Path
import pandas as pd
from pypdf import PdfReader


def cargar_banco_local(ruta_relativa: str) -> list[dict]:
    """Carga un banco JSON desde datos_ejemplo/."""
    ruta = Path("datos_ejemplo") / ruta_relativa
    if not ruta.exists():
        return []
    return json.loads(ruta.read_text(encoding="utf-8"))


def leer_archivo_subido(archivo_subido) -> dict:
    """
    Lee un archivo subido en Streamlit (.json, .xlsx, .csv o .pdf).
    Devuelve un dict con 'tipo', 'nombre' y 'contenido'.
    """
    nombre = archivo_subido.name
    ext = Path(nombre).suffix.lower()

    if ext == ".json":
        datos = json.loads(archivo_subido.read().decode("utf-8"))
        return {"tipo": "json", "nombre": nombre, "contenido": datos}

    if ext in (".xlsx", ".xls"):
        df = pd.read_excel(archivo_subido)
        return {"tipo": "tabla", "nombre": nombre, "contenido": df}

    if ext == ".csv":
        df = pd.read_csv(archivo_subido)
        return {"tipo": "tabla", "nombre": nombre, "contenido": df}

    if ext == ".pdf":
        lector = PdfReader(BytesIO(archivo_subido.read()))
        paginas = []
        for i, pag in enumerate(lector.pages, start=1):
            texto = (pag.extract_text() or "").strip()
            paginas.append({"pagina": i, "texto": texto})
        return {"tipo": "pdf", "nombre": nombre, "contenido": paginas}

    return {"tipo": "no_soportado", "nombre": nombre, "contenido": None}