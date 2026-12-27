import json
import math
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)


def _leer_expr(texto: str):
    limpio = texto.strip().replace("[", "(").replace("]", ")")
    return parse_expr(limpio, transformations=TRANS)


def _pascal_row(n: int):
    return [math.comb(n, k) for k in range(n + 1)]


def _latex_binomio(n: int, signo: str = "+"):
    terminos = []
    for k in range(n + 1):
        coef = math.comb(n, k)
        pa = n - k
        pb = k
        part_coef = "" if coef == 1 and (pa > 0 or pb > 0) else str(coef)
        part_a = "" if pa == 0 else ("a" if pa == 1 else f"a^{pa}")
        part_b = "" if pb == 0 else ("b" if pb == 1 else f"b^{pb}")
        term = f"{part_coef}{part_a}{part_b}"
        if k == 0:
            terminos.append(term)
        else:
            op = "-" if (signo == "-" and k % 2 == 1) else "+"
            terminos.append(f"{op} {term}")
    return " ".join(terminos)


def render():
    st.title("Eje Variacional · 8.º · Productos Notables")
    st.caption("Identidades algebraicas estilo Baldor + Triángulo de Pascal + Teorema del Binomio + Demostración geométrica")

    if "pn_caso" not in st.session_state:
        st.session_state["pn_caso"] = "cuadrado_suma"

    tab_teoria, tab_ejemplos, tab_calc, tab_geo = st.tabs([
        "📖 1. Fundamento Teórico",
        "✏️ 2. Ejemplos Resueltos",
        "🧮 3. Expansor Paso a Paso",
        "📐 4. Demostración Geométrica (HTML)"
    ])

    with tab_teoria:
        st.subheader("Principales Productos Notables (Álgebra de Baldor)")
        st.markdown(r"""
        1. **Cuadrado de la suma:** $(a + b)^2 = a^2 + 2ab + b^2$
        2. **Cuadrado de la diferencia:** $(a - b)^2 = a^2 - 2ab + b^2$
        3. **Suma por diferencia:** $(a + b)(a - b) = a^2 - b^2$
        4. **Binomios con término común:** $(x + a)(x + b) = x^2 + (a + b)x + ab$
           *(También aplica si el primer término tiene coeficiente o exponente, ej. $(3x^2 + 5)(3x^2 - 2)$).*
        5. **Binomios con coeficientes distintos:** $(mx + a)(nx + b) = mnx^2 + (mb + na)x + ab$
        6. **Cubo de un binomio:** $(a \pm b)^3 = a^3 \pm 3a^2b + 3ab^2 \pm b^3$
        """)

        st.divider()
        st.subheader("Potencias mayores que 3: (a ± b)ⁿ")
        metodo = st.radio(
            "Seleccione el método a explorar:",
            ["🔺 Triángulo de Pascal", "🧮 Teorema del Binomio (Factorial y Combinaciones)"],
            horizontal=True
        )

        if metodo.startswith("🔺"):
            n = st.slider("Potencia n:", min_value=0, max_value=9, value=4)
            signo = st.radio("Signo del binomio:", ["+", "-"], horizontal=True, key="pascal_sig")

            st.markdown("**Construcción del Triángulo de Pascal (cada número es la suma de los dos de arriba):**")

            filas_html = []
            for i in range(n + 1):
                nums = _pascal_row(i)
                es_actual = (i == n)
                bg_num = "#dbeafe" if es_actual else "#f1f5f9"
                borde_num = "#2563eb" if es_actual else "#cbd5e1"
                color_num = "#1e3a8a" if es_actual else "#1e293b"
                color_flecha = "#2563eb" if i % 2 == 0 else "#dc2626"

                celdas = "".join(
                    f'<span style="display:inline-flex;align-items:center;justify-content:center;'
                    f'min-width:34px;height:30px;padding:0 6px;margin:0 4px;'
                    f'background:{bg_num};border:1.5px solid {borde_num};border-radius:8px;'
                    f'font-family:monospace;font-weight:700;font-size:14px;color:{color_num};">{x}</span>'
                    for x in nums
                )

                etiqueta_bin = f"(a {signo} b)<sup>{i}</sup>"
                if i == 0:
                    etiqueta_bin += " = 1"
                elif i == 1:
                    etiqueta_bin += f" = a {signo} b"

                filas_html.append(
                    f'<div style="display:grid;grid-template-columns:1fr 220px;align-items:center;gap:14px;margin:6px 0;">'
                    f'  <div style="text-align:center;white-space:nowrap;">{celdas}</div>'
                    f'  <div style="font-family:monospace;font-size:15px;font-weight:{"800" if es_actual else "600"};'
                    f'       color:{color_num};white-space:nowrap;">'
                    f'    <span style="color:{color_flecha};font-weight:900;margin-right:8px;">&#10142;</span>'
                    f'    {etiqueta_bin}'
                    f'  </div>'
                    f'</div>'
                )

            st.markdown(
                '<div style="background:#ffffff;border:1px solid #e2e8f0;border-radius:14px;'
                'padding:16px 20px;overflow-x:auto;margin-bottom:12px;">'
                + "".join(filas_html)
                + '</div>',
                unsafe_allow_html=True,
            )

            st.success(f"Desarrollo de $(a {signo} b)^{n}$ usando la fila $n = {n}$:")
            st.latex(rf"(a {signo} b)^{n} = " + _latex_binomio(n, signo))

        else:
            st.markdown(r"""
            * **Factorial ($n!$):** es el producto de todos los enteros positivos desde $1$ hasta $n$.
              Por ejemplo: $4! = 4 \times 3 \times 2 \times 1 = 24$, y por definición $0! = 1$.
            * **Combinación $\binom{n}{k}$:** indica de cuántas formas se pueden elegir $k$ elementos de un grupo de $n$:
              $$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$
            * **Fórmula del Teorema del Binomio:**
              $$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^{k}$$
            * **Término en la posición $r$ (sin desarrollar todo):** como $k = r - 1$,
              $$T_r = \binom{n}{r-1} a^{\,n-(r-1)} b^{\,r-1}$$
            """)

            c1, c2 = st.columns(2)
            with c1:
                n_b = st.number_input("Potencia n:", min_value=1, max_value=12, value=5, step=1)
            with c2:
                r_b = st.number_input("Posición del término que buscas (r):", min_value=1, max_value=int(n_b) + 1, value=3, step=1)

            k = int(r_b) - 1
            comb_val = math.comb(int(n_b), k)
            exp_a = int(n_b) - k
            st.info(f"**Cálculo del término {int(r_b)} ($k = {k}$) en $(a + b)^{{{int(n_b)}}}$:**")
            st.latex(
                rf"\binom{{{int(n_b)}}}{{{k}}} = \frac{{{int(n_b)}!}}{{{k}!\,({int(n_b)-k})!}} = {comb_val}"
            )
            st.latex(rf"T_{{{int(r_b)}}} = {comb_val}\,a^{{{exp_a}}}\,b^{{{k}}}")

    with tab_ejemplos:
        st.subheader("Banco de ejemplos graduados")
        ej = st.selectbox(
            "Seleccione un caso:",
            [
                "1. Cuadrado de una suma: (2x + 3)^2",
                "2. Cuadrado de una resta: (5a - 4b)^2",
                "3. Suma por diferencia: (3x + 7)(3x - 7)",
                "4. Término común con exponente: (3x^2 + 5)(3x^2 - 2)",
                "5. Coeficientes distintos: (2x + 3)(x - 5)",
                "6. Fracción en el binomio: (1/2 x + 1)^2",
                "7. Potencia mayor que 3: (a + b)^4 (Pascal)"
            ]
        )

        caso_map = {
            "1.": "cuadrado_suma",
            "2.": "cuadrado_resta",
            "3.": "dif_cuadrados",
            "4.": "termino_comun",
            "5.": "distintos",
            "6.": "cuadrado_suma",
            "7.": "cuadrado_suma",
        }

        if ej.startswith("1."):
            st.latex(r"(2x + 3)^2 = (2x)^2 + 2(2x)(3) + 3^2 = 4x^2 + 12x + 9")
        elif ej.startswith("2."):
            st.latex(r"(5a - 4b)^2 = (5a)^2 - 2(5a)(4b) + (4b)^2 = 25a^2 - 40ab + 16b^2")
        elif ej.startswith("3."):
            st.latex(r"(3x + 7)(3x - 7) = (3x)^2 - 7^2 = 9x^2 - 49")
        elif ej.startswith("4."):
            st.markdown("**Paso 1:** $(3x^2)^2 + (5 - 2)(3x^2) + (5)(-2)$")
            st.latex(r"(3x^2 + 5)(3x^2 - 2) = 9x^4 + 9x^2 - 10")
        elif ej.startswith("5."):
            st.markdown("**Paso 1 (distributiva):** $(2x)(x) + (2x)(-5) + (3)(x) + (3)(-5)$")
            st.markdown("**Paso 2 (reducir semejantes):** $2x^2 - 10x + 3x - 15$")
            st.latex(r"(2x + 3)(x - 5) = 2x^2 - 7x - 15")
        elif ej.startswith("6."):
            st.markdown(r"**Paso 1:** $\left(\frac{1}{2}x\right)^2 + 2\left(\frac{1}{2}x\right)(1) + 1^2$")
            st.latex(r"\left(\frac{1}{2}x + 1\right)^2 = \frac{1}{4}x^2 + x + 1")
        else:
            st.markdown("**Coeficientes de la fila $n = 4$ del Triángulo de Pascal:** `1, 4, 6, 4, 1`")
            st.latex(r"(a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4")

        pref = ej[:2]
        if st.button("📤 Enviar este caso a la Demostración Geométrica (Pestaña 4)"):
            st.session_state["pn_caso"] = caso_map.get(pref, "cuadrado_suma")
            st.success("¡Listo! Abre la pestaña «4. Demostración Geométrica (HTML)».")

    with tab_calc:
        st.subheader("Expansor libre de Productos Notables")
        st.caption("Puedes escribir con `^` o `**`, y sin `*` (ej: `(3x - 5y)^2`, `(2x + 3)(x - 5)` o `(1/2*x + 1)^2`).")
        expr_txt = st.text_input("Escribe tu producto notable:", value="(1/2*x + 1)^2")
        if st.button("Desarrollar paso a paso", type="primary"):
            try:
                expr = _leer_expr(expr_txt)
                # Mostrar paso intermedio usando sp.expand(..., mul=True) o desglose de factores
                res = sp.expand(expr)
                st.markdown("**1. Expresión inicial:**")
                st.latex(sp.latex(expr))
                st.markdown("**2. Términos parciales (antes de reducir semejantes):**")
                st.latex(sp.latex(sp.expand_mul(expr)))
                st.success("**3. Resultado final simplificado:**")
                st.latex(sp.latex(res))
            except Exception as e:
                st.error(f"Revisa la sintaxis: {e}")

    with tab_geo:
        st.subheader("Demostración geométrica interactiva")
        html_path = Path("visualizadores/productos_notables.html")
        if html_path.exists():
            html = html_path.read_text(encoding="utf-8")
            payload = json.dumps({"caso": st.session_state["pn_caso"]})
            html = html.replace("</head>", f"<script>window.PN_INIT = {payload};</script>\n</head>")
            components.html(html, height=590, scrolling=True)
        else:
            st.warning("No se encontró el archivo visualizadores/productos_notables.html")