from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components


EJEMPLOS_GRADUADOS = {
    "Nivel 1 (Básico) · De la suma repetida al coeficiente": {
        "enunciado": r"Expresar de forma simplificada: $x + x + x + x + x$",
        "contexto": "Puente directo desde la aritmética: así como $3 + 3 + 3 + 3 + 3 = 5 \cdot 3$, con una variable funciona igual.",
        "pasos": [
            r"Contamos cuántas veces se repite el mismo término $x$: **5 veces**.",
            r"Escribimos el conteo como el **coeficiente** que multiplica a la parte literal: $5 \cdot x$.",
            r"Por convención algebraica omitimos el punto de multiplicación: **$\mathbf{5x}$**."
        ]
    },
    "Nivel 2 (Básico-Medio) · Términos semejantes con signos (+) y (−)": {
        "enunciado": r"Reducir: $7a - 3a + 2a$",
        "contexto": "Todos los términos tienen la misma parte literal ($a$), por lo tanto son semejantes.",
        "pasos": [
            r"Agrupamos solo los coeficientes respetando su signo: $(7 - 3 + 2)a$.",
            r"Operamos: $7 - 3 = 4$, y luego $4 + 2 = 6$.",
            r"Resultado: **$\mathbf{6a}$**."
        ]
    },
    "Nivel 3 (Medio) · Varias letras mezcladas": {
        "enunciado": r"Simplificar: $3x - 5y + 2x + 8y$",
        "contexto": "No podemos mezclar $x$ con $y$ porque representan magnitudes diferentes.",
        "pasos": [
            r"Agrupamos términos semejantes por letra: $(3x + 2x) + (-5y + 8y)$.",
            r"Reducimos los de $x$: $3 + 2 = 5 \rightarrow 5x$.",
            r"Reducimos los de $y$: $-5 + 8 = +3 \rightarrow +3y$.",
            r"Resultado: **$\mathbf{5x + 3y}$**."
        ]
    },
    "Nivel 4 (Medio-Alto) · Suma vs. multiplicación de potencias": {
        "enunciado": r"Comparar $x^3 + x^3 + x^3$ con $x^3 \cdot x^3 \cdot x^3$",
        "contexto": "Uno de los errores más comunes en 8.º grado es confundir sumar potencias con multiplicarlas.",
        "pasos": [
            r"**En la suma:** los términos son semejantes, así que se **cuenta** cuántas veces aparece $x^3$: $x^3 + x^3 + x^3 = \mathbf{3x^3}$ (el exponente NO cambia).",
            r"**En la multiplicación:** tienen la misma base $x$, así que se **deja la base y se suman los exponentes**: $x^3 \cdot x^3 \cdot x^3 = x^{3+3+3} = \mathbf{x^9}$."
        ]
    },
    "Nivel 5 (Vida real · Volumen) · Dos cajas idénticas": {
        "enunciado": r"Una caja tiene largo $x$, ancho $y$ y alto $y$ (cara cuadrada de lado $y$). ¿Cuál es el volumen total de 2 cajas iguales?",
        "contexto": r"Aplicación geométrica y de almacenamiento: cada caja tiene volumen $V = \text{largo} \cdot \text{ancho} \cdot \text{alto}$.",
        "pasos": [
            r"Calculamos el volumen de **una** caja: $V_1 = x \cdot y \cdot y = x \cdot y^{1+1} = xy^2$.",
            r"Sumamos el volumen de **dos** cajas iguales (son términos semejantes): $V_{\text{total}} = xy^2 + xy^2$.",
            r"Reducimos: **$\mathbf{2xy^2}$**."
        ]
    },
    "Nivel 6 (Vida real · Embalaje) · Área total de una caja $x \\times y \\times y$": {
        "enunciado": r"Se desea forrar con cartón la caja anterior (largo $x$ y caras laterales cuadradas de lado $y$). Hallar la expresión del área superficial total.",
        "contexto": "Una caja rectangular tiene 6 caras: 2 cuadradas en los extremos y 4 rectangulares alrededor.",
        "pasos": [
            r"**2 caras cuadradas** de lado $y$: cada una tiene área $y \cdot y = y^2$. En total: $y^2 + y^2 = 2y^2$.",
            r"**4 caras rectangulares** de largo $x$ y alto $y$: cada una tiene área $xy$. En total: $xy + xy + xy + xy = 4xy$.",
            r"Sumamos ambas partes: **$A_{\text{total}} = \mathbf{2y^2 + 4xy}$** (se deja indicado porque $y^2$ y $xy$ **no** son semejantes)."
        ]
    },
    "Nivel 7 (Reto) · Paréntesis y cambio de signos": {
        "enunciado": r"Simplificar: $5x - (2x - 3y) + 4y$",
        "contexto": "Un signo menos delante de un paréntesis cambia el signo de **todos** los términos que están adentro.",
        "pasos": [
            r"Eliminamos el paréntesis cambiando los signos internos: $5x - 2x + 3y + 4y$.",
            r"Agrupamos términos semejantes: $(5x - 2x) + (3y + 4y)$.",
            r"Reducimos: **$\mathbf{3x + 7y}$**."
        ]
    }
}


def render():
    st.title("Eje Variacional · 8.º Grado · Álgebra Básica")
    st.caption("Fundamentos clásicos (estilo Baldor), propiedades de la potenciación y modelación geométrica")

    tab_teoria, tab_ejemplo, tab_practica = st.tabs([
        "📖 1. Fundamento Teórico",
        "✏️ 2. Ejemplo Resuelto Paso a Paso",
        "🧪 3. ¡Manos a la Obra!"
    ])

    with tab_teoria:
        st.subheader("1. De la Aritmética al Álgebra")
        st.markdown(r"""
        En aritmética, sumar varias veces el mismo número se abrevia con una **multiplicación**:
        $$3 + 3 + 3 + 3 + 3 = 5 \cdot 3 = 15$$
        En álgebra usamos la misma idea con cantidades desconocidas (**variables**) o con objetos geométricos idénticos:
        * **Segmentos:** $x + x + x + x + x = \mathbf{5x}$
        * **Cajas de volumen $xy^2$** (largo $x$, cara cuadrada $y \times y$): $xy^2 + xy^2 = \mathbf{2xy^2}$
        """)

        st.subheader("2. Término algebraico y sus partes")
        st.markdown(r"""
        Un **término algebraico** es una expresión que consta de uno o varios símbolos **no separados entre sí por los signos $+$ o $-$**. Por ejemplo: $a$, $-5x^2$, $2xy^2$, $\frac{4a}{3x}$.

        Todo término tiene **4 elementos** (ejemplo: **$-5x^2y$**):
        1. **Signo:** positivo ($+$) o negativo ($-$). En $-5x^2y$ el signo es **$-$**.
        2. **Coeficiente:** el número que multiplica a las letras. En $-5x^2y$ el coeficiente es **$-5$** *(si no hay número escrito, el coeficiente es $1$)*.
        3. **Parte literal (variable):** las letras con sus respectivos exponentes. En $-5x^2y$ es **$x^2y$**.
        4. **Grado:**
           * **Grado absoluto:** suma de los exponentes de todas sus letras. En $-5x^2y$, $2 + 1 = \mathbf{3}$.
           * **Grado relativo (respecto a una letra):** el exponente de esa letra. Respecto a $x$ es **2**; respecto a $y$ es **1**.
        """)

        st.subheader("3. Clasificación de las expresiones algebraicas")
        st.markdown(r"""
        * **Monomio:** 1 solo término (ej. $3x^2$, $-7xy^2$).
        * **Polinomio:** expresión algebraica con **más de un término**. Los más comunes tienen nombre propio:
          * **Binomio:** 2 términos (ej. $2y^2 + 4xy$).
          * **Trinomio:** 3 términos (ej. $x^2 - 5x + 6$).
        * **Polinomio homogéneo:** todos sus términos tienen el **mismo grado absoluto**. Ej: $x^3 + 2x^2y - 5y^3$ (todos son de grado **3**).
        * **Polinomio heterogéneo:** sus términos tienen **distinto grado absoluto**. Ej: $x^3 + 2x^2 - x + 4$ (grados 3, 2, 1 y 0).
        """)

        st.subheader("4. Términos semejantes")
        st.markdown(r"""
        Dos o más términos son **semejantes** cuando tienen **exactamente la misma parte literal** (las mismas letras afectadas de los mismos exponentes), sin importar el signo ni el coeficiente.
        * ✅ **Semejantes:** $2x$ y $-7x$; $\; xy^2$ y $4xy^2$.
        * ❌ **No semejantes:** $2y^2$ y $4xy$ (aunque ambos tengan la letra $y$, sus exponentes y letras no coinciden).
        """)

        st.subheader("5. Propiedades fundamentales de la potenciación")
        st.markdown(r"""
        | Propiedad | Regla general | Ejemplo |
        | :--- | :--- | :--- |
        | **Producto de potencias de igual base** | $a^m \cdot a^n = a^{m+n}$ | $x^3 \cdot x^3 \cdot x^3 = x^{3+3+3} = x^9$ |
        | **Cociente de potencias de igual base** | $\dfrac{a^m}{a^n} = a^{m-n}$ ($a \neq 0$) | $\dfrac{x^5}{x^2} = x^{5-2} = x^3$ |
        | **Potencia de una potencia** | $(a^m)^n = a^{m \cdot n}$ | $(x^2)^3 = x^{2 \cdot 3} = x^6$ |
        | **Potencia de un producto** | $(a \cdot b)^n = a^n \cdot b^n$ | $(xy)^2 = x^2 y^2$ |
        | **Exponente cero** | $a^0 = 1$ ($a \neq 0$) | $x^0 = 1$ |
        | **Exponente negativo** | $a^{-n} = \dfrac{1}{a^n}$ ($a \neq 0$) | $x^{-2} = \dfrac{1}{x^2}$ |
        """)

    with tab_ejemplo:
        st.subheader("Banco de ejemplos graduados (del básico al reto)")
        seleccion = st.selectbox(
            "Seleccione el ejemplo que desea proyectar o estudiar:",
            list(EJEMPLOS_GRADUADOS.keys())
        )
        ej = EJEMPLOS_GRADUADOS[seleccion]

        st.info(ej["contexto"])
        st.markdown(f"### Enunciado\n{ej['enunciado']}")
        st.markdown("### Desarrollo paso a paso")
        for idx, paso in enumerate(ej["pasos"], start=1):
            st.markdown(f"**Paso {idx}.** {paso}")

    with tab_practica:
        st.subheader("Visualizador geométrico interactivo")
        html_path = Path("visualizadores/fichas_algebraicas.html")
        if html_path.exists():
            components.html(html_path.read_text(encoding="utf-8"), height=680)
        else:
            st.warning("No se encontró el archivo visualizadores/fichas_algebraicas.html")