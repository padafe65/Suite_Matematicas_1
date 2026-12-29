import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
import sympy as sp
from utils.teclado_matematico import inyectar_teclado_rapido
import re
from collections import defaultdict
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)
TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)

MAP_CASO_SELECT = {
    "(a^n - b^n) / (a - b)": "general_resta",
    "(a^n + b^n) / (a + b)": "general_suma_impar",
    "(a^n - b^n) / (a + b)": "general_resta_par",
    "(a^n + b^n) / (a - b)": "no_exacto",
}


def _cargar_banco_cn():
    ruta = Path("banco_ejercicios/g8_variacional_cocientes_notables.json")
    if ruta.exists():
        return json.loads(ruta.read_text(encoding="utf-8"))
    return []

def _normalizar_monomio(raw: str) -> str:
    """Evalúa todos los coeficientes y potencias numéricas y ordena la parte literal."""
    s = raw.replace(" ", "").replace("−", "-").replace("**", "^").replace("*", "")
    if not s:
        return "1"
    signo = -1 if s.startswith("-") else 1
    s = s.lstrip("+-")

    coef = sp.Integer(signo)
    exps = defaultdict(int)

    for num, num_exp, var, var_exp in re.findall(r"(\d+(?:/\d+)?)(?:\^(-?\d+))?|([a-zA-Z])(?:\^(-?\d+))?", s):
        if num:
            val = sp.Rational(num)
            if num_exp:
                val = val ** int(num_exp)
            coef *= val
        elif var:
            exps[var] += int(var_exp) if var_exp else 1

    partes = []
    if coef != 1 or not exps:
        partes.append(str(coef))
    for v in sorted(exps.keys()):
        e = exps[v]
        if e == 1:
            partes.append(v)
        elif e != 0:
            partes.append(f"{v}^{e}")
    return "*".join(partes) if partes else "1"


def render():
    st.title("Eje Variacional · 8.º · Cocientes Notables (Baldor)")
    st.caption("Casos exactos + Teorema del Residuo + Banco JSON + Visualizador gráfico (HTML)")

    if "cn_init_data" not in st.session_state:
        st.session_state["cn_init_data"] = {
            "caso": "dif_cubos",
            "a": "x",
            "b": "2y^2",
            "n": 3,
        }

    tab_teoria, tab_banco, tab_calc, tab_vis = st.tabs([
        "📖 1. Fundamento Teórico (Baldor)",
        "📚 2. Banco de Ejercicios",
        "✏️ 3. Calculadora Paso a Paso",
        "🧩 4. Visualizador Gráfico (HTML)"
    ])

    with tab_teoria:
        st.subheader("¿Qué es un cociente notable?")
        st.markdown(r"""
        Un **cociente notable** es una división exacta entre dos polinomios que sigue una regla fija, de modo que su resultado se puede escribir **sin realizar la división larga**.
        """)

        st.markdown("**Caso 1 · Diferencia de cuadrados entre suma o diferencia:**")
        st.latex(r"\frac{a^2 - b^2}{a + b} = a - b \qquad\text{y}\qquad \frac{a^2 - b^2}{a - b} = a + b")

        st.markdown("**Caso 2 · Suma de cubos entre suma:**")
        st.latex(r"\frac{a^3 + b^3}{a + b} = a^2 - ab + b^2")

        st.markdown("**Caso 3 · Diferencia de cubos entre diferencia:**")
        st.latex(r"\frac{a^3 - b^3}{a - b} = a^2 + ab + b^2")

        st.markdown("**Caso 4 · Caso general para cualquier exponente entero positivo $n$:**")
        st.latex(r"\frac{a^n - b^n}{a - b} = a^{n-1} + a^{n-2}b + a^{n-3}b^2 + \dots + b^{n-1} \quad (\text{exacta para todo } n)")
        st.latex(r"\frac{a^n + b^n}{a + b} = a^{n-1} - a^{n-2}b + a^{n-3}b^2 - \dots + b^{n-1} \quad (\text{exacta si } n \text{ es impar})")
        st.latex(r"\frac{a^n - b^n}{a + b} = a^{n-1} - a^{n-2}b + a^{n-3}b^2 - \dots - b^{n-1} \quad (\text{exacta si } n \text{ es par})")

        st.info(
            "**Regla de signos rápida:**\n"
            "- Si el divisor es **(a − b)**, **todos** los términos del cociente llevan signo **+**.\n"
            "- Si el divisor es **(a + b)**, los signos se **alternan** empezando en **+** (`+, −, +, −, ...`).\n"
            "- El caso **(aⁿ + bⁿ) ÷ (a − b)** **nunca** es exacto."
        )

        st.divider()
        st.subheader("Comprobación con el Teorema del Residuo")
        st.markdown(r"""
        Evaluando el numerador $P(a)$ en la raíz del divisor ($a = b$ si divide por $a - b$, o $a = -b$ si divide por $a + b$):
        * **$\dfrac{a^n + b^n}{a - b}$ (nunca exacta):** $P(b) = b^n + b^n = 2b^n \neq 0$.
        * **$\dfrac{a^n - b^n}{a - b}$ (siempre exacta):** $P(b) = b^n - b^n = 0$.
        * **$\dfrac{a^n + b^n}{a + b}$ (exacta si $n$ es impar):** $P(-b) = (-b)^n + b^n = 0$ solo cuando $n$ es impar.
        * **$\dfrac{a^n - b^n}{a + b}$ (exacta si $n$ es par):** $P(-b) = (-b)^n - b^n = 0$ solo cuando $n$ es par.
        """)

    with tab_banco:
        st.subheader("Ejercicios graduados y problemas de la vida real")
        banco = _cargar_banco_cn()
        if banco:
            titulos = [item["titulo"] for item in banco]
            sel = st.selectbox("Elige un ejercicio del banco:", titulos, key="banco_cn")
            item = next(x for x in banco if x["titulo"] == sel)

            st.info(f"**Enunciado:** {item['enunciado']}")
            c1, c2, c3 = st.columns(3)
            c1.code(f"a = {item['a']}", language="text")
            c2.code(f"b = {item['b']}", language="text")
            c3.code(f"n = {item['n']}", language="text")

            if st.button("📤 Enviar al Visualizador Gráfico (Pestaña 4)", type="primary", key="send_cn_banco"):
                st.session_state["cn_init_data"] = {
                    "caso": item["caso"],
                    "a": item["a"],
                    "b": item["b"],
                    "n": item["n"],
                }
                st.success("¡Enviado! Abre la pestaña «4. Visualizador Gráfico (HTML)».")
        else:
            st.warning("No se encontró `banco_ejercicios/g8_variacional_cocientes_notables.json`.")

    with tab_calc:
        st.subheader("Desarrollo rápido de un cociente notable")
        c1, c2, c3, c4 = st.columns([2, 1, 1, 1])
        with c1:
            caso = st.selectbox(
                "Forma del cociente:",
                [
                    "(a^n - b^n) / (a - b)",
                    "(a^n + b^n) / (a + b)",
                    "(a^n - b^n) / (a + b)",
                    "(a^n + b^n) / (a - b)",
                ],
            )
        with c2:
            a_str = st.text_input("Base a:", value="x")
        with c3:
            b_str = st.text_input("Base b:", value="2y^2")
        with c4:
            n = int(st.number_input("Exponente n:", min_value=2, max_value=8, value=3, step=1))

        b1, b2 = st.columns([1, 1])
        btn_calc = b1.button("Calcular cociente notable", type="primary", use_container_width=True)
        btn_send = b2.button("📤 Enviar al Visualizador Gráfico (Pestaña 4)", key="send_cn_calc", use_container_width=True)

        if btn_send:
            try:
                a_clean = str(sp.simplify(parse_expr(a_str.strip(), transformations=TRANS))).replace("**", "^")
                b_clean = str(sp.simplify(parse_expr(b_str.strip(), transformations=TRANS))).replace("**", "^")
            except Exception:
                a_clean, b_clean = a_str, b_str

            caso_html = MAP_CASO_SELECT[caso]
            if caso_html == "general_resta" and n == 2:
                caso_html = "dif_cuad_resta"
            elif caso_html == "general_resta" and n == 3:
                caso_html = "dif_cubos"
            elif caso_html == "general_suma_impar" and n == 3:
                caso_html = "suma_cubos"
            elif caso_html == "general_resta_par" and n == 2:
                caso_html = "dif_cuad_suma"

            st.session_state["cn_init_data"] = {
                "caso": caso_html,
                "a": a_clean,
                "b": b_clean,
                "n": n,
            }
            st.success("¡Enviado! Abre la pestaña «4. Visualizador Gráfico (HTML)».")

        if btn_calc:
            try:
                a_expr = parse_expr(a_str.strip(), transformations=TRANS)
                b_expr = parse_expr(b_str.strip(), transformations=TRANS)

                if caso == "(a^n + b^n) / (a - b)":
                    residuo = sp.expand(2 * b_expr**n)
                    st.error("Este caso **NO es un cociente notable**: la división nunca es exacta.")
                    st.latex(rf"\text{{Residuo por Teorema del Residuo:}}\quad P(b) = 2({sp.latex(b_expr)})^{{{n}}} = {sp.latex(residuo)}")
                elif caso == "(a^n + b^n) / (a + b)" and n % 2 == 0:
                    st.error(f"Para $(a^n + b^n) \\div (a + b)$, la división solo es exacta cuando $n$ es **impar**. Con $n={n}$ deja residuo.")
                elif caso == "(a^n - b^n) / (a + b)" and n % 2 != 0:
                    st.error(f"Para $(a^n - b^n) \\div (a + b)$, la división solo es exacta cuando $n$ es **par**. Con $n={n}$ deja residuo.")
                else:
                    alterno = "(a + b)" in caso
                    signo_num = "+" if "a^n + b^n" in caso else "-"
                    signo_den = "+" if alterno else "-"

                    num = a_expr**n + (b_expr**n if signo_num == "+" else -b_expr**n)
                    den = a_expr + (b_expr if signo_den == "+" else -b_expr)

                    terminos = []
                    for k in range(n):
                        sgn = (-1)**k if alterno else 1
                        terminos.append(sgn * (a_expr**(n - 1 - k)) * (b_expr**k))

                    resultado = sp.expand(sum(terminos))
                    st.success("Cociente notable exacto (residuo = 0):")
                    st.latex(rf"\frac{{{sp.latex(sp.expand(num))}}}{{{sp.latex(den)}}} = {sp.latex(resultado)}")

                    st.markdown("**Detalle término a término:**")
                    pasos_tex = " ".join(
                        (f"{'+' if k > 0 else ''} {sp.latex(t)}" if not str(t).startswith("-") else sp.latex(t))
                        for k, t in enumerate(terminos)
                    )
                    st.latex(pasos_tex)
            except Exception as e:
                st.error(f"Revisa la sintaxis de las bases: {e}")

    with tab_vis:
        st.subheader("Visualizador interactivo y esquema geométrico")
        html_path = Path("visualizadores/cocientes_notables.html")
        if html_path.exists():
            html = html_path.read_text(encoding="utf-8")
            payload = json.dumps(st.session_state["cn_init_data"], ensure_ascii=False)
            html = html.replace("</head>", f"<script>window.CN_INIT = {payload};</script>\n</head>")
            html = inyectar_teclado_rapido(html)
            components.html(html, height=680, scrolling=True)
        else:
            st.warning("No se encontró el archivo visualizadores/cocientes_notables.html")