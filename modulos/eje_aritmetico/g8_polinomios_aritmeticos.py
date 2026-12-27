import json
import re
from fractions import Fraction
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, convert_xor

TRANS = standard_transformations + (convert_xor,)


def _limpiar_para_sympy(texto: str) -> str:
    """Normaliza llaves, corchetes y símbolos comunes para SymPy."""
    return (
        texto.strip()
        .replace("[", "(")
        .replace("]", ")")
        .replace("{", "(")
        .replace("}", ")")
        .replace("÷", "/")
        .replace("×", "*")
        .replace("−", "-")
    )


def _eval_exacta_plana(texto: str) -> Fraction:
    """Evalúa una subexpresión sin paréntesis usando Fraction (exacta)."""
    limpio = _limpiar_para_sympy(texto)
    expr = sp.sympify(limpio)
    val = sp.nsimplify(expr, rational=True)
    if isinstance(val, sp.Rational):
        return Fraction(int(val.p), int(val.q))
    if isinstance(val, sp.Integer):
        return Fraction(int(val), 1)
    return Fraction(str(float(val))).limit_denominator()


def _generar_pasos_aritmeticos(expr_str: str):
    """Devuelve una lista de pasos (descripcion, expresion_resultante) de adentro hacia afuera."""
    pasos = []
    actual = expr_str.strip().replace("−", "-").replace("×", "*").replace("÷", "/")
    patron = re.compile(r"(\([^\(\)\[\]\{\}]+\)|\[[^\(\)\[\]\{\}]+\]|\{[^\(\)\[\]\{\}]+\})")

    for _ in range(30):
        m = patron.search(actual)
        if not m:
            break
        bloque = m.group(0)
        interno = bloque[1:-1]
        val = _eval_exacta_plana(interno)
        val_txt = str(val)
        tipo = "paréntesis ( )" if bloque[0] == "(" else "corchete [ ]" if bloque[0] == "[" else "llave { }"
        siguiente = actual[: m.start()] + val_txt + actual[m.end() :]
        pasos.append((f"Resolvemos {tipo}: `{bloque} = {val_txt}`", siguiente))
        actual = siguiente

    # Paso final si aún quedan operaciones fuera de signos de agrupación
    if re.search(r"[+\-*/]", actual[1:]):
        final_val = _eval_exacta_plana(actual)
        pasos.append((f"Operación final: `{actual} = {final_val}`", str(final_val)))

    return pasos


def render():
    st.title("Eje Numérico / Aritmético · 8.º · Polinomios Aritméticos y Fracciones")
    st.caption("Jerarquía de operaciones, signos de agrupación y repaso de números racionales")

    # Estado compartido entre Pestaña 2/3 y Pestaña 4
    if "arit_data" not in st.session_state:
        st.session_state["arit_data"] = {
            "enunciado": "Resolver el polinomio aritmético con fracciones (Modulo 8.pdf · Punto 8.B):",
            "expr": "(-15/5) / {13/6 + [16/5 - ((2/7) / (4/5))] + 7}",
        }

    tab_teoria, tab_ejemplos, tab_calc, tab_vis = st.tabs([
        "📖 1. Fundamento Teórico",
        "✏️ 2. Ejemplos de tus Guías",
        "🧮 3. Calculadora Paso a Paso",
        "🧩 4. Visualizador Interactivo (HTML)"
    ])

    with tab_teoria:
        st.subheader("1. Jerarquía de las operaciones")
        st.markdown(r"""
        Para evitar resultados distintos (como en $2 + 3 \cdot 5$: ¿$25$ o $17$?), siempre seguimos este orden:
        1. **Signos de agrupación** (de **adentro hacia afuera**):
           * Primero paréntesis **$( \; )$**
           * Luego corchetes **$[ \; ]$**
           * Por último llaves **$\{ \; \}$**
        2. **Potencias y raíces** (si las hay).
        3. **Multiplicaciones y divisiones** (de izquierda a derecha).
        4. **Sumas y restas** (de izquierda a derecha).
        """)

        st.subheader("2. Repaso rápido de operaciones con fracciones")
        st.markdown(r"""
        * **Suma / Resta:** $\dfrac{a}{b} \pm \dfrac{c}{d} = \dfrac{a \cdot d \pm b \cdot c}{b \cdot d}$ *(o con m.c.m. de los denominadores)*.
        * **Multiplicación:** $\dfrac{a}{b} \times \dfrac{c}{d} = \dfrac{a \cdot c}{b \cdot d}$.
        * **División:** $\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \times \dfrac{d}{c} = \dfrac{a \cdot d}{b \cdot c}$.
        """)

    with tab_ejemplos:
        st.subheader("Ejercicios reales de tus guías (Modulo 8.pdf y Evaluación 8.º)")
        ejemplos = {
            "1. Enteros con llaves y corchetes (Modulo 8 · Punto 7.C)": (
                "Resolver el polinomio aritmético con números enteros (Punto 7.C):",
                "{[(9 - 4) + 14 - 31 + (10 - 6)] - 7}"
            ),
            "2. Enteros con multiplicación y división (Modulo 8 · Punto 7.G)": (
                "Resolver respetando la jerarquía de operaciones (Punto 7.G):",
                "{10 - [(4 * 8 - 5) / 15 + 15 * 6] - 20}"
            ),
            "3. Fracciones con llaves y división (Modulo 8 · Punto 8.B)": (
                "Resolver el polinomio aritmético con fracciones (Punto 8.B):",
                "(-15/5) / {13/6 + [16/5 - ((2/7) / (4/5))] + 7}"
            ),
            "4. Fracciones con corchetes (Modulo 8 · Punto 8.F)": (
                "Resolver la operación con números racionales (Punto 8.F):",
                "-[15/7 - (6/8 - 4/8)] * (6/7)"
            ),
            "5. Evaluación 8.º · Punto 7 (Fracciones)": (
                "Al resolver el siguiente polinomio aritmético (Evaluación 8.º · Punto 7):",
                "(9/3 - 1/6) - [-(1/19 / 2/6) + (5/4) * (10/9)]"
            ),
        }

        seleccion = st.selectbox("Seleccione un ejercicio:", list(ejemplos.keys()))
        enunc_ej, expr_ej = ejemplos[seleccion]
        st.info(f"**Enunciado:** {enunc_ej}")
        st.code(expr_ej, language="text")

        if st.button("📤 Enviar este ejemplo al Visualizador (Pestaña 4)"):
            st.session_state["arit_data"] = {"enunciado": enunc_ej, "expr": expr_ej}
            st.success("¡Enviado! Abre la pestaña «4. Visualizador Interactivo (HTML)».")

        try:
            pasos = _generar_pasos_aritmeticos(expr_ej)
            st.markdown("### Procedimiento paso a paso")
            for idx, (desc, res_str) in enumerate(pasos, start=1):
                st.markdown(f"**Paso {idx}.** {desc}")
                st.code(res_str, language="text")
        except Exception as e:
            st.error(f"Error al desglosar el ejemplo: {e}")

    with tab_calc:
        st.subheader("Calculadora paso a paso (fracciones y signos de agrupación)")
        st.caption("Usa `( )`, `[ ]`, `{ }` y `/` para fracciones. Todo lo que escribas se envía automáticamente a la Pestaña 4.")

        prev = st.session_state["arit_data"]
        enunc_in = st.text_input("Enunciado del ejercicio (editable):", value=prev["enunciado"])
        expr_input = st.text_input("Escribe el polinomio aritmético:", value=prev["expr"])

        # Sincronizar automáticamente hacia la Pestaña 4
        st.session_state["arit_data"] = {"enunciado": enunc_in, "expr": expr_input}

        if st.button("Resolver paso a paso", type="primary"):
            try:
                limpio = _limpiar_para_sympy(expr_input)
                expr_raw = parse_expr(limpio, evaluate=False, transformations=TRANS)
                expr_val = sp.simplify(parse_expr(limpio, evaluate=True, transformations=TRANS))

                st.markdown("**Expresión escrita:**")
                st.latex(sp.latex(expr_raw))

                st.markdown("### Reducción de adentro hacia afuera")
                for idx, (desc, res_str) in enumerate(_generar_pasos_aritmeticos(expr_input), start=1):
                    st.markdown(f"**Paso {idx}.** {desc}  →  `{res_str}`")

                st.success("Resultado exacto (fracción irreducible):")
                st.latex(sp.latex(expr_val))
                st.info(f"Valor decimal aproximado: **{float(expr_val):.6f}**")
            except Exception as e:
                st.error(f"Revisa los paréntesis o la sintaxis: {e}")

    with tab_vis:
        st.subheader("Visualizador interactivo por colores y niveles")
        html_path = Path("visualizadores/jerarquia_aritmetica.html")
        if html_path.exists():
            html = html_path.read_text(encoding="utf-8")
            payload = json.dumps(st.session_state["arit_data"], ensure_ascii=False)
            inyeccion = f"<script>window.ARIT_INIT = {payload};</script>"
            html = html.replace("</head>", f"{inyeccion}\n</head>")
            components.html(html, height=720, scrolling=True)
        else:
            st.warning("No se encontró el archivo visualizadores/jerarquia_aritmetica.html")