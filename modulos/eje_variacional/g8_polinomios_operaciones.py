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
    """Convierte texto algebraico (ej. 2x^2 + 3x - 5) a expresión SymPy."""
    limpio = texto.strip().replace("[", "(").replace("]", ")").replace("{", "(").replace("}", ")")
    return parse_expr(limpio, transformations=TRANS)


def _mostrar_latex(titulo: str, expr):
    st.markdown(f"**{titulo}**")
    st.latex(sp.latex(expr))


def _mapear_modo_tablero(modo_calc: str) -> str:
    if modo_calc == "Suma de polinomios (A + B + C)":
        return "suma"
    if modo_calc == "Resta: De A restar B (A - B)":
        return "resta"
    if modo_calc == "De la suma (A + B) restar la diferencia (C - D)":
        return "ab_menos_cd"
    if modo_calc == "Restar la suma (A + B + C) de D":
        return "d_menos_abc"
    return "suma"


def render():
    st.title("Eje Variacional · 8.º · Operaciones con Polinomios")
    st.caption("Disposición estilo Álgebra de Baldor + Calculadora Dinámica Baldor + Tablero interactivo")

    # Valores iniciales compartidos entre Pestaña 3 y Pestaña 4
    if "baldor_data" not in st.session_state:
        st.session_state["baldor_data"] = {
            "op": "suma",
            "A": "x^3 - 5x^2 + 4x",
            "B": "6x^2 - 6x + 3",
            "C": "8x^2 + 8x - 3",
            "D": "2x^3 - 16x^2 + 5x + 12",
        }

    tab_teoria, tab_ejemplos, tab_calc, tab_tablero = st.tabs([
        "📖 1. Fundamento Teórico",
        "✏️ 2. Ejemplos de tus Guías",
        "🧮 3. Calculadora Dinámica Baldor",
        "🧩 4. Tablero Baldor (Arrastrar)"
    ])

    with tab_teoria:
        st.subheader("Reglas de operaciones con polinomios (Álgebra de Baldor)")
        st.markdown(r"""
        * **Suma de polinomios:** se escriben unos debajo de los otros de modo que los **términos semejantes queden en columna** y se reducen sus coeficientes.
        * **Resta de polinomios:** *"Para restar un polinomio (sustraendo) de otro (minuendo), se escribe el minuendo con sus propios signos y a continuación el sustraendo con los signos cambiados"*, luego se reducen los términos semejantes.
        * **Frases clave en enunciados:**
          * *"De $A$ restar $B$"* $\;\Longrightarrow\; A - B$
          * *"Restar $A$ de $B$"* $\;\Longrightarrow\; B - A$
          * *"De la suma de $A$ y $B$, restar la diferencia de $C$ y $D$"* $\;\Longrightarrow\; (A + B) - (C - D)$
        * **Multiplicación:** se multiplica cada término del primer polinomio por cada término del segundo (ley distributiva + producto de potencias de igual base) y se reducen términos semejantes.
        * **División:** se ordenan dividendo y divisor en forma descendente respecto a una misma letra y se divide iterativamente el primer término del resto entre el primer término del divisor.
        """)

    with tab_ejemplos:
        st.subheader("Banco de ejemplos reales de tus guías de 8.º")
        ej = st.selectbox(
            "Seleccione un ejemplo:",
            [
                "1. Resta combinada (Recuperación La Chucua · Punto 5)",
                "2. Perímetro del trapecio (Evaluación 8.º · Punto 6)",
                "3. Ingresos = Precio × Unidades (Evaluación 8.º · Punto 13)",
                "4. División de polinomios (Recuperación La Chucua · Punto 4.1)",
                "5. Expresión con signos de agrupación (Jerarquía)"
            ]
        )

        x, y, a, b = sp.symbols("x y a b")

        if ej.startswith("1."):
            st.info(
                "Restar la suma de $x^3 - 5x^2 + 4x$, $6x^2 - 6x + 3$ y $8x^2 + 8x - 3$ "
                "de $2x^3 - 16x^2 + 5x + 12$."
            )
            p1 = x**3 - 5*x**2 + 4*x
            p2 = 6*x**2 - 6*x + 3
            p3 = 8*x**2 + 8*x - 3
            minuendo = 2*x**3 - 16*x**2 + 5*x + 12
            suma = sp.expand(p1 + p2 + p3)
            resultado = sp.expand(minuendo - suma)
            _mostrar_latex("Paso 1. Suma (sustraendo):", suma)
            _mostrar_latex("Paso 2. Minuendo − Suma:", resultado)

        elif ej.startswith("2."):
            st.info("Hallar el perímetro del trapecio con lados $a, b, c, d$ dados en la evaluación.")
            la = 10*x**2*y + 15*x*y**2 - 8*x*y + 20
            lb = -4*x*y + 12*x*y**2 + 19*x**2*y - 11
            lc = 10*x**2*y + 15*x*y - 2*x*y**2 - 19
            ld = x**2*y - 7*x*y**2 + 13*x*y - 5
            _mostrar_latex("Lado a:", la)
            _mostrar_latex("Lado b:", lb)
            _mostrar_latex("Lado c:", lc)
            _mostrar_latex("Lado d:", ld)
            st.divider()
            _mostrar_latex("Perímetro total (a + b + c + d):", sp.expand(la + lb + lc + ld))

        elif ej.startswith("3."):
            st.info(r"Los ingresos $I(x)$ se hallan multiplicando precio $P(x)=7x^3-2x+3$ por unidades $Q(x)=4x^2+3x-5$.")
            P = 7*x**3 - 2*x + 3
            Q = 4*x**2 + 3*x - 5
            _mostrar_latex("Producto P(x) · Q(x):", sp.expand(P * Q))

        elif ej.startswith("4."):
            st.info(r"Dividir $(a^3 - 3a^2b + 3ab^2 - b^3) \div (a - b)$.")
            dividendo = a**3 - 3*a**2*b + 3*a*b**2 - b**3
            divisor = a - b
            cociente, residuo = sp.div(dividendo, divisor, domain="ZZ")
            _mostrar_latex("Cociente:", cociente)
            _mostrar_latex("Residuo:", residuo)

        else:
            st.info(r"Simplificar: $(2x^2 + 3x - 10) - 3[10x - 2(-5x^2 - 13x + 1)]$")
            expr = (2*x**2 + 3*x - 10) - 3*(10*x - 2*(-5*x**2 - 13*x + 1))
            _mostrar_latex("Resultado simplificado:", sp.expand(expr))

    with tab_calc:
        st.subheader("Calculadora Dinámica Baldor")
        modo = st.selectbox(
            "Seleccione la operación:",
            [
                "Suma de polinomios (A + B + C)",
                "Resta: De A restar B (A - B)",
                "De la suma (A + B) restar la diferencia (C - D)",
                "Restar la suma (A + B + C) de D",
                "Multiplicación de polinomios (A × B)",
                "División de polinomios (A ÷ B)",
                "Expresión libre con signos de agrupación"
            ]
        )

        st.caption("Puedes escribir con `^` o `**`, y sin `*` (ej: `2x^2 + 3x - 10`). Los polinomios de suma/resta se envían automáticamente a la pestaña 4.")

        if modo == "Expresión libre con signos de agrupación":
            expr_txt = st.text_input(
                "Escribe tu expresión algebraica:",
                value="(2x^2 + 3x - 10) - 3[10x - 2(-5x^2 - 13x + 1)]"
            )
            if st.button("Calcular", type="primary"):
                try:
                    expr = _leer_expr(expr_txt)
                    res = sp.expand(expr)
                    _mostrar_latex("Expresión interpretada:", expr)
                    st.success("Resultado simplificado:")
                    st.latex(sp.latex(res))
                except Exception as e:
                    st.error(f"Revisa la sintaxis de la expresión: {e}")

        else:
            usa_c = modo in [
                "Suma de polinomios (A + B + C)",
                "De la suma (A + B) restar la diferencia (C - D)",
                "Restar la suma (A + B + C) de D",
            ]
            usa_d = modo in [
                "De la suma (A + B) restar la diferencia (C - D)",
                "Restar la suma (A + B + C) de D",
            ]

            prev = st.session_state["baldor_data"]
            c1, c2 = st.columns(2)
            with c1:
                txt_a = st.text_input("Polinomio A:", value=prev["A"])
                txt_c = st.text_input("Polinomio C:", value=prev["C"]) if usa_c else prev["C"]
            with c2:
                txt_b = st.text_input("Polinomio B:", value=prev["B"])
                txt_d = st.text_input("Polinomio D:", value=prev["D"]) if usa_d else prev["D"]

            # Sincronizar automáticamente hacia la Pestaña 4 (Tablero Baldor)
            st.session_state["baldor_data"] = {
                "op": _mapear_modo_tablero(modo),
                "A": txt_a,
                "B": txt_b,
                "C": txt_c,
                "D": txt_d,
            }

            if st.button("Resolver paso a paso", type="primary"):
                try:
                    A = _leer_expr(txt_a)
                    B = _leer_expr(txt_b)
                    C = _leer_expr(txt_c) if usa_c else 0
                    D = _leer_expr(txt_d) if usa_d else 0

                    st.markdown("### Disposición y procedimiento")
                    if modo == "Suma de polinomios (A + B + C)":
                        _mostrar_latex("Polinomio A:", A)
                        _mostrar_latex("+ Polinomio B:", B)
                        _mostrar_latex("+ Polinomio C:", C)
                        st.divider()
                        _mostrar_latex("Suma total:", sp.expand(A + B + C))

                    elif modo == "Resta: De A restar B (A - B)":
                        _mostrar_latex("Minuendo (A):", A)
                        _mostrar_latex("Sustraendo con signos cambiados (-B):", sp.expand(-B))
                        st.divider()
                        _mostrar_latex("Diferencia (A - B):", sp.expand(A - B))

                    elif modo == "De la suma (A + B) restar la diferencia (C - D)":
                        suma_ab = sp.expand(A + B)
                        dif_cd = sp.expand(C - D)
                        _mostrar_latex("1) Suma (A + B):", suma_ab)
                        _mostrar_latex("2) Diferencia (C - D):", dif_cd)
                        _mostrar_latex("3) Opuesto de la diferencia -(C - D):", sp.expand(-dif_cd))
                        st.divider()
                        _mostrar_latex("Resultado final (A + B) - (C - D):", sp.expand(suma_ab - dif_cd))

                    elif modo == "Restar la suma (A + B + C) de D":
                        suma_abc = sp.expand(A + B + C)
                        _mostrar_latex("1) Suma (A + B + C):", suma_abc)
                        _mostrar_latex("2) Minuendo (D):", D)
                        _mostrar_latex("3) Sustraendo con signos cambiados -(A + B + C):", sp.expand(-suma_abc))
                        st.divider()
                        _mostrar_latex("Resultado final D - (A + B + C):", sp.expand(D - suma_abc))

                    elif modo == "Multiplicación de polinomios (A × B)":
                        _mostrar_latex("Factor A:", A)
                        _mostrar_latex("Factor B:", B)
                        st.divider()
                        _mostrar_latex("Producto (A × B):", sp.expand(A * B))

                    elif modo == "División de polinomios (A ÷ B)":
                        cociente, residuo = sp.div(A, B)
                        _mostrar_latex("Dividendo (A):", A)
                        _mostrar_latex("Divisor (B):", B)
                        st.divider()
                        _mostrar_latex("Cociente:", sp.simplify(cociente))
                        _mostrar_latex("Residuo:", sp.simplify(residuo))

                except Exception as e:
                    st.error(f"Revisa la sintaxis de los polinomios: {e}")

    with tab_tablero:
        st.subheader("Tablero interactivo de columnas (Arrastrar y soltar)")
        html_path = Path("visualizadores/baldor_arrastrar.html")
        if html_path.exists():
            html = html_path.read_text(encoding="utf-8")
            # Inyectar datos desde la Pestaña 3 para precargar el tablero
            payload = json.dumps(st.session_state["baldor_data"], ensure_ascii=False)
            inyeccion = f"<script>window.BALDOR_INIT = {payload};</script>"
            html = html.replace("</head>", f"{inyeccion}\n</head>")
            html = inyectar_teclado_rapido(html)
            components.html(html, height=760, scrolling=True)
        else:
            st.warning("No se encontró el archivo visualizadores/baldor_arrastrar.html")