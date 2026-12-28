import json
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
from utils.teclado_matematico import inyectar_teclado_rapido

TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)


def _leer_expr(texto: str):
    limpio = texto.strip().replace("[", "(").replace("]", ")")
    return parse_expr(limpio, transformations=TRANS)


def _cargar_banco_mult_div():
    ruta = Path("banco_ejercicios/g8_variacional_mult_div.json")
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))
    return []


def _division_larga_pasos(dividendo_expr, divisor_expr, var):
    """Genera los pasos de la división larga estilo Baldor para polinomios en una variable."""
    P = sp.Poly(sp.expand(dividendo_expr), var, domain="QQ")
    D = sp.Poly(sp.expand(divisor_expr), var, domain="QQ")
    if D.is_zero:
        raise ValueError("El divisor no puede ser cero.")

    resto = P
    cociente_terminos = []
    pasos = []

    while not resto.is_zero and resto.degree() >= D.degree():
        lt_r = sp.Poly.from_dict({(resto.degree(),): resto.LC()}, var, domain="QQ")
        lt_d = sp.Poly.from_dict({(D.degree(),): D.LC()}, var, domain="QQ")
        q_term = sp.simplify(lt_r.as_expr() / lt_d.as_expr())
        q_poly = sp.Poly(q_term, var, domain="QQ")

        cociente_terminos.append(q_term)
        producto = q_poly * D
        nuevo_resto = resto - producto

        pasos.append({
            "q_term": q_term,
            "producto": sp.expand(producto.as_expr()),
            "opuesto": sp.expand((-producto).as_expr()),
            "resto_ant": sp.expand(resto.as_expr()),
            "nuevo_resto": sp.expand(nuevo_resto.as_expr()),
        })
        resto = nuevo_resto

    cociente_total = sp.expand(sum(cociente_terminos)) if cociente_terminos else sp.Integer(0)
    residuo_total = sp.expand(resto.as_expr())
    return cociente_total, residuo_total, pasos


def render():
    st.title("Eje Variacional · 8.º · Multiplicación y División de Polinomios")
    st.caption("Teoría graduada estilo Álgebra de Baldor + Banco JSON + Tablero pizarra interactivo (HTML)")

    if "baldor_md_data" not in st.session_state:
        st.session_state["baldor_md_data"] = {
            "modo": "division",
            "enunciado": "Dividir a^2 + 2a - 3 entre a + 3.",
            "A": "a^2 + 2a - 3",
            "B": "a + 3",
        }

    tab_teoria, tab_banco, tab_mult, tab_div, tab_vis = st.tabs([
        "📖 1. Fundamento Teórico (Baldor)",
        "📚 2. Banco de Ejercicios",
        "✖️ 3. Multiplicación Paso a Paso",
        "➗ 4. División Larga Paso a Paso",
        "🧩 5. Tablero Baldor (HTML)"
    ])

    with tab_teoria:
        st.subheader("¿Qué es un monomio?")
        st.markdown(r"""
        Un **monomio** es una expresión algebraica que consta de un solo término (un signo, un coeficiente numérico y una parte literal con exponentes enteros no negativos), por ejemplo: $-5x^3$, $\frac{1}{2}ab^2$ o $7$.
- **Ley de signos:** $(+)(+)=+$, $(-)(-)=+$, $(+)(-)=-$, $(-)(+)=-$.
- **Multiplicación de potencias de igual base:** $a^m \cdot a^n = a^{m+n}$.
- **División de potencias de igual base:** $\dfrac{a^m}{a^n} = a^{m-n}$.
        """)

        st.divider()
        st.subheader("1. Multiplicación graduada (Baldor)")

        st.markdown("**A. Monomio × Monomio (3 ejemplos):**")
        st.latex(r"1)\; (3x^2)(-5x^3) = -15x^{2+3} = -15x^5")
        st.latex(r"2)\; (-4a^3b)(2ab^2) = -8a^4b^3")
        st.latex(r"3)\; \left(\tfrac{1}{2}x^2\right)\left(\tfrac{2}{3}x^4\right) = \tfrac{2}{6}x^6 = \tfrac{1}{3}x^6")

        st.markdown("**B. Monomio × Binomio (propiedad distributiva, 3 ejemplos):**")
        st.latex(r"1)\; 3x(2x^2 - 4x) = 6x^3 - 12x^2")
        st.latex(r"2)\; -2a(5a - 3b) = -10a^2 + 6ab")
        st.latex(r"3)\; 4x^2(x^3 + 2) = 4x^5 + 8x^2")

        st.markdown("**C. Binomio × Binomio (3 ejemplos):**")
        st.latex(r"1)\; (x + 3)(x + 2) = x^2 + 2x + 3x + 6 = x^2 + 5x + 6")
        st.latex(r"2)\; (2x - 1)(x + 4) = 2x^2 + 8x - x - 4 = 2x^2 + 7x - 4")
        st.latex(r"3)\; (3a - 2b)(a - 5b) = 3a^2 - 15ab - 2ab + 10b^2 = 3a^2 - 17ab + 10b^2")

        st.markdown("**D. Polinomio × Polinomio (1 ejemplo):**")
        st.latex(r"(3x^2 - 2x + 4)(2x - 5) = (6x^3 - 4x^2 + 8x) + (-15x^2 + 10x - 20) = 6x^3 - 19x^2 + 18x - 20")

        st.divider()
        st.subheader("2. División graduada (Baldor)")

        st.markdown("**A. Monomio ÷ Monomio (3 ejemplos):**")
        st.latex(r"1)\; \frac{12x^5}{4x^2} = 3x^{5-2} = 3x^3")
        st.latex(r"2)\; \frac{-18a^4b^3}{6a^2b} = -3a^2b^2")
        st.latex(r"3)\; \frac{-15m^6}{-5m^6} = 3m^0 = 3")

        st.markdown("**B. Polinomio ÷ Monomio (3 ejemplos):**")
        st.latex(r"1)\; \frac{6x^4 - 9x^3 + 3x^2}{3x^2} = \frac{6x^4}{3x^2} - \frac{9x^3}{3x^2} + \frac{3x^2}{3x^2} = 2x^2 - 3x + 1")
        st.latex(r"2)\; \frac{8a^3 - 4a^2b}{2a} = 4a^2 - 2ab")
        st.latex(r"3)\; \frac{-10x^5 + 5x^3}{-5x^2} = 2x^3 - x")

        st.markdown("**C. División de Polinomios (regla de Baldor):**")
        st.markdown(r"""
1. Ordenar dividendo y divisor en forma descendente respecto a una misma letra.
2. Dividir el **primer término del dividendo** entre el **primer término del divisor** para hallar el primer término del cociente.
3. Multiplicar ese término por todo el divisor y **restar** el resultado del dividendo (se escribe con signos cambiados).
4. Repetir con el nuevo resto hasta que sea cero o de grado menor que el divisor.
        """)
        st.divider()
        st.subheader("3. Teorema del Residuo (Regla rápida)")
        st.markdown(r"""
                El residuo de dividir un polinomio entero y racional $P(x)$ entre un binomio de la forma $(x - r)$ se obtiene **sustituyendo $x$ por $r$** en el polinomio, **sin necesidad de hacer la división larga**:
                """)
        st.latex(r"\text{Residuo} = P(r)")
        st.markdown(r"""
                * Si el divisor es $(x + r)$, se evalúa en $-r$: $\;\text{Residuo} = P(-r)$.
                * **Ejemplo:** ¿Cuál es el residuo de dividir $P(x) = x^3 + 2x^2 - x + 5$ entre $(x + 2)$?
                  Evaluamos en $x = -2$:
                """)
        st.latex(r"P(-2) = (-2)^3 + 2(-2)^2 - (-2) + 5 = -8 + 8 + 2 + 5 = 7")
        st.success("Si el residuo da **0**, la división es **exacta** (y decimos que $x - r$ es un factor de $P(x)$).")

    with tab_banco:
        st.subheader("Ejercicios graduados y problemas de la vida real")
        banco = _cargar_banco_mult_div()
        if banco:
            titulos = [item["titulo"] for item in banco]
            sel = st.selectbox("Elige un ejercicio del banco:", titulos, key="banco_md")
            item = next(x for x in banco if x["titulo"] == sel)

            st.info(f"**Enunciado:** {item['enunciado']}")
            c1, c2 = st.columns(2)
            c1.code(f"A = {item['A']}", language="text")
            c2.code(f"B = {item['B']}", language="text")

            if st.button("📤 Enviar al Tablero Baldor (Pestaña 5)", type="primary", key="send_banco_tab"):
                st.session_state["baldor_md_data"] = {
                    "modo": item["tipo"],
                    "enunciado": item["enunciado"],
                    "A": item["A"],
                    "B": item["B"],
                }
                st.success("¡Enviado! Abre la pestaña «5. Tablero Baldor (HTML)».")
        else:
            st.warning("No se encontró `banco_ejercicios/g8_variacional_mult_div.json`.")

    with tab_mult:
        st.subheader("Calculadora de Multiplicación (Productos parciales por filas)")
        c1, c2 = st.columns(2)
        with c1:
            txt_m1 = st.text_input("Multiplicando (A):", value="3x^2 - 2x + 4")
        with c2:
            txt_m2 = st.text_input("Multiplicador (B):", value="2x - 5")

        b1, b2 = st.columns([1, 1])
        resolver_mult = b1.button("Multiplicar paso a paso", type="primary", use_container_width=True)
        enviar_mult = b2.button("📤 Enviar al Tablero Baldor (Pestaña 5)", key="send_mult_tab", use_container_width=True)

        if enviar_mult:
            st.session_state["baldor_md_data"] = {
                "modo": "multiplicacion",
                "enunciado": f"Multiplicar ({txt_m1}) por ({txt_m2}).",
                "A": txt_m1,
                "B": txt_m2,
            }
            st.success("¡Enviado! Abre la pestaña «5. Tablero Baldor (HTML)».")

        if resolver_mult:
            try:
                A = sp.expand(_leer_expr(txt_m1))
                B = sp.expand(_leer_expr(txt_m2))
                terminos_b = sp.Add.make_args(B)

                st.markdown("### Filas de productos parciales (Baldor)")
                for i, tb in enumerate(terminos_b, start=1):
                    parcial = sp.expand(A * tb)
                    st.markdown(f"**Fila {i}:** $A \\cdot ({sp.latex(tb)})$")
                    st.latex(sp.latex(parcial))

                st.divider()
                st.success("Resultado final (suma de filas):")
                st.latex(sp.latex(sp.expand(A * B)))
            except Exception as e:
                st.error(f"Revisa la sintaxis: {e}")

    with tab_div:
        st.subheader("Calculadora de División Larga (en una variable)")
        c1, c2 = st.columns(2)
        with c1:
            txt_d1 = st.text_input("Dividendo (P):", value="a^2 + 2a - 3")
        with c2:
            txt_d2 = st.text_input("Divisor (D):", value="a + 3")

        b1, b2 = st.columns([1, 1])
        resolver_div = b1.button("Dividir paso a paso", type="primary", use_container_width=True)
        enviar_div = b2.button("📤 Enviar al Tablero Baldor (Pestaña 5)", key="send_div_tab", use_container_width=True)

        if enviar_div:
            st.session_state["baldor_md_data"] = {
                "modo": "division",
                "enunciado": f"Dividir ({txt_d1}) entre ({txt_d2}).",
                "A": txt_d1,
                "B": txt_d2,
            }
            st.success("¡Enviado! Abre la pestaña «5. Tablero Baldor (HTML)».")

        if resolver_div:
            try:
                P = _leer_expr(txt_d1)
                D = _leer_expr(txt_d2)
                vars_set = sorted(P.free_symbols | D.free_symbols, key=lambda s: str(s))
                if len(vars_set) > 1:
                    st.warning("Para la división paso a paso usa una sola variable (por ejemplo `x` o `a`).")
                else:
                    var = vars_set[0] if vars_set else sp.Symbol("x")
                    cociente, residuo, pasos = _division_larga_pasos(P, D, var)

                    st.markdown("### Procedimiento iterativo (Baldor)")
                    for idx, p in enumerate(pasos, start=1):
                        st.markdown(f"**Paso {idx}:** término del cociente $\\; {sp.latex(p['q_term'])}$")
                        st.latex(
                            rf"\text{{Resto anterior:}}\; {sp.latex(p['resto_ant'])}"
                            rf"\quad\Big|\quad -\text{{Producto:}}\; {sp.latex(p['opuesto'])}"
                        )
                        st.latex(rf"\text{{Nuevo resto:}}\; {sp.latex(p['nuevo_resto'])}")
                        st.divider()

                    st.success("Cociente final:")
                    st.latex(sp.latex(cociente))
                    st.info("Residuo:")
                    st.latex(sp.latex(residuo))
            except Exception as e:
                st.error(f"Revisa la sintaxis: {e}")

    with tab_vis:
        st.subheader("Tablero interactivo estilo pizarra Baldor")
        html_path = Path("visualizadores/baldor_mult_div.html")
        if html_path.exists():
            html = html_path.read_text(encoding="utf-8")
            payload = json.dumps(st.session_state["baldor_md_data"], ensure_ascii=False)
            html = html.replace("</head>", f"<script>window.BALDOR_MD_INIT = {payload};</script>\n</head>")
            html = inyectar_teclado_rapido(html)
            components.html(html, height=680, scrolling=True)
        else:
            st.warning("No se encontró el archivo visualizadores/baldor_mult_div.html")