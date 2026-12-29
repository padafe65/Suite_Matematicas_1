"""
Componente reutilizable: Teclado Matemático Rápido + Motor Algebraico (MathLive)
Centraliza Frac, latexToPlain, plainToLatex, splitTerms y parsePoly para toda la Suite Matemáticas.
"""

HTML_TECLADO_RAPIDO = """
<div class="bg-slate-100 rounded-xl border border-slate-200 p-2 space-y-2">
  <div class="flex flex-wrap items-center gap-1 border-b border-slate-200 pb-1.5 text-xs font-bold">
    <span class="text-slate-500 mr-2">Teclado Matemático Rápido:</span>
    <button type="button" onclick="mostrarTabKey('tab-basico')" class="px-2.5 py-1 rounded bg-white border border-slate-300 text-blue-700">Básico</button>
    <button type="button" onclick="mostrarTabKey('tab-trig')" class="px-2.5 py-1 rounded hover:bg-white text-slate-600">sin cos tan</button>
    <button type="button" onclick="mostrarTabKey('tab-calc')" class="px-2.5 py-1 rounded hover:bg-white text-slate-600">log ∑ ∫ d/dx</button>
  </div>

  <!-- Pestaña Básico -->
  <div id="tab-basico" class="tab-key-panel flex flex-wrap gap-1.5">
    <button type="button" class="key-btn" onclick="ins('^2')">□²</button>
    <button type="button" class="key-btn" onclick="ins('^3')">□³</button>
    <button type="button" class="key-btn" onclick="ins('^{#0}')">x<sup>□</sup></button>
    <button type="button" class="key-btn" onclick="ins('\\\\frac{#0}{#1}')">a/b</button>
    <button type="button" class="key-btn" onclick="ins('\\\\sqrt{#0}')">√□</button>
    <button type="button" class="key-btn" onclick="ins('\\\\sqrt[#0]{#1}')">ⁿ√□</button>
    <button type="button" class="key-btn" onclick="ins('\\\\left|#0\\\\right|')">|□|</button>
    <button type="button" class="key-btn" onclick="ins('(#0)')">(□)</button>
    <button type="button" class="key-btn" onclick="ins('\\\\pi')">π</button>
    <button type="button" class="key-btn" onclick="ins('\\\\infty')">∞</button>
    <button type="button" class="key-btn" onclick="ins('x')">x</button>
    <button type="button" class="key-btn" onclick="ins('y')">y</button>
    <button type="button" class="key-btn" onclick="ins('z')">z</button>
    <button type="button" class="key-btn" onclick="ins('a')">a</button>
    <button type="button" class="key-btn" onclick="ins('b')">b</button>
    <button type="button" class="key-btn" onclick="ins('+')">+</button>
    <button type="button" class="key-btn" onclick="ins('-')">−</button>
  </div>

  <!-- Pestaña Trigonometría -->
  <div id="tab-trig" class="tab-key-panel hidden flex flex-wrap gap-1.5">
    <button type="button" class="key-btn" onclick="ins('\\\\sin(#0)')">sin</button>
    <button type="button" class="key-btn" onclick="ins('\\\\cos(#0)')">cos</button>
    <button type="button" class="key-btn" onclick="ins('\\\\tan(#0)')">tan</button>
    <button type="button" class="key-btn" onclick="ins('\\\\cot(#0)')">cot</button>
    <button type="button" class="key-btn" onclick="ins('\\\\sec(#0)')">sec</button>
    <button type="button" class="key-btn" onclick="ins('\\\\csc(#0)')">csc</button>
    <button type="button" class="key-btn" onclick="ins('\\\\arcsin(#0)')">arcsin</button>
    <button type="button" class="key-btn" onclick="ins('\\\\arccos(#0)')">arccos</button>
    <button type="button" class="key-btn" onclick="ins('\\\\arctan(#0)')">arctan</button>
    <button type="button" class="key-btn" onclick="ins('\\\\theta')">θ</button>
  </div>

  <!-- Pestaña Cálculo y Logaritmos -->
  <div id="tab-calc" class="tab-key-panel hidden flex flex-wrap gap-1.5">
    <button type="button" class="key-btn" onclick="ins('\\\\log_{#0}(#1)')">log<sub>□</sub></button>
    <button type="button" class="key-btn" onclick="ins('\\\\ln(#0)')">ln</button>
    <button type="button" class="key-btn" onclick="ins('e^{#0}')">e<sup>□</sup></button>
    <button type="button" class="key-btn" onclick="ins('\\\\frac{d}{dx}\\\\left(#0\\\\right)')">d/dx</button>
    <button type="button" class="key-btn" onclick="ins('\\\\int #0\\\\,dx')">∫</button>
    <button type="button" class="key-btn" onclick="ins('\\\\int_{#0}^{#1} #2\\\\,dx')">∫<sub>a</sub><sup>b</sup></button>
    <button type="button" class="key-btn" onclick="ins('\\\\sum_{#0}^{#1} #2')">∑</button>
    <button type="button" class="key-btn" onclick="ins('\\\\lim_{#0 \\\\to #1} #2')">lim</button>
  </div>
</div>
"""

JS_MOTOR_ALGEBRA = """
<script>
  // --- Motor Algebraico Centralizado (Suite Matemáticas) ---
  function gcdBig(a, b) {
    a = a < 0n ? -a : a; b = b < 0n ? -b : b;
    while (b !== 0n) { const t = a % b; a = b; b = t; }
    return a || 1n;
  }
  function powBig(base, exp) {
    let r = 1n;
    for (let i = 0; i < exp; i++) r *= base;
    return r;
  }

  class Frac {
    constructor(n, d = 1n) {
      if (d === 0n) throw new Error("Denominador cero");
      if (d < 0n) { n = -n; d = -d; }
      const g = gcdBig(n, d);
      this.n = n / g; this.d = d / g;
    }
    add(o) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
    sub(o) { return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
    mul(o) { return new Frac(this.n * o.n, this.d * o.d); }
    pow(e) { return new Frac(powBig(this.n, e), powBig(this.d, e)); }
    neg()  { return new Frac(-this.n, this.d); }
    isZero() { return this.n === 0n; }
    toStr() { return `${this.n}/${this.d}`; }
    static fromStr(s) {
      if (s.includes('/')) {
        const [a, b] = s.split('/');
        return new Frac(BigInt(a), BigInt(b));
      }
      if (s.includes('.')) {
        const dec = s.split('.')[1].length;
        const d = powBig(10n, dec);
        return new Frac(BigInt(s.replace('.', '')), d);
      }
      return new Frac(BigInt(s), 1n);
    }
    toHtml(absOnly = false) {
      const n = absOnly && this.n < 0n ? -this.n : this.n;
      if (this.d === 1n) return `${n}`;
      return `<span class="inline-flex flex-col items-center align-middle leading-none text-[0.85em] mx-0.5"><span class="border-b border-current px-1 pb-[1px]">${n}</span><span class="px-1 pt-[1px]">${this.d}</span></span>`;
    }
  }

  function latexToPlain(latex) {
    return (latex || '')
      .replace(/\\\\left|\\\\right/g, '')
      .replace(/\\\\cdot|\\\\times/g, '*')
      .replace(/−/g, '-')
      // Raíces cuadradas numéricas exactas
      .replace(/\\\\sqrt\\s*\\{(\\d+)\\}/g, (_, n) => {
        const r = Math.sqrt(Number(n));
        return Number.isInteger(r) ? String(r) : `sqrt(${n})`;
      })
      .replace(/\\\\sqrt\\s*(\\d+)/g, (_, n) => {
        const r = Math.sqrt(Number(n));
        return Number.isInteger(r) ? String(r) : `sqrt(${n})`;
      })
      // Fracciones con/sin llaves (incluyendo signos en el numerador)
      .replace(/\\\\d?frac\\s*\\{([^{}]+)\\}\\s*\\{([^{}]+)\\}/g, '($1/$2)')
      .replace(/\\\\d?frac\\s*\\{([^{}]+)\\}\\s*([0-9a-zA-Z])/g, '($1/$2)')
      .replace(/\\\\d?frac\\s*([0-9a-zA-Z])\\s*\\{([^{}]+)\\}/g, '($1/$2)')
      .replace(/\\\\d?frac\\s*([0-9a-zA-Z])\\s*([0-9a-zA-Z])/g, '($1/$2)')
      // Exponentes protegidos
      .replace(/\\^\\{([^{}]+)\\}/g, '^($1)')
      .replace(/\\^(-?[0-9a-zA-Z])/g, '^($1)')
      .replace(/\\{|\\}/g, '')
      .replace(/\\s+/g, '');
  }

  function plainToLatex(s) {
    return (s || '')
      .replace(/(\\d+)\\/(\\d+)/g, '\\\\frac{$1}{$2}')
      .replace(/\\*/g, '')
      .replace(/\\^\\(([^)]+)\\)/g, '^{$1} ')
      .replace(/\\^(-?[0-9a-zA-Z]+)/g, '^{$1} ');
  }

  function splitTerms(str) {
    const terms = [];
    let cur = '';
    let depth = 0;
    for (let i = 0; i < str.length; i++) {
      const ch = str[i];
      if (ch === '(') depth++;
      else if (ch === ')') depth = Math.max(0, depth - 1);
      if ((ch === '+' || ch === '-') && depth === 0 && cur.length > 0) {
        terms.push(cur);
        cur = ch;
      } else {
        cur += ch;
      }
    }
    if (cur.length > 0) terms.push(cur);
    return terms;
  }

  function parsePoly(latexStr) {
    const clean = latexToPlain(latexStr).replace(/\\*\\*/g, '^').replace(/\\*/g, '');
    const parts = splitTerms(clean);
    return parts.map(raw => {
      let s = raw;
      let coef = new Frac(1n, 1n);

      while (s.startsWith('-') || s.startsWith('+')) {
        if (s.startsWith('-')) coef = coef.neg();
        s = s.slice(1);
      }
      if (!s) return null;

      const partsVar = [];
      const tokenRe = /\\(([+-]?\\d+)\\/([+-]?\\d+)\\)|(\\d+(?:\\.\\d+)?)(?:\\^\\((\\d+)\\))?|([a-zA-Z])(?:\\^\\(([^)]+)\\))?/g;
      let m;
      let matched = false;
      while ((m = tokenRe.exec(s)) !== null) {
        matched = true;
        if (m[1] !== undefined && m[2] !== undefined) {
          coef = coef.mul(new Frac(BigInt(m[1]), BigInt(m[2])));
        } else if (m[3] !== undefined) {
          const baseFrac = Frac.fromStr(m[3]);
          if (m[4] !== undefined) {
            const e = parseInt(m[4], 10);
            coef = coef.mul(baseFrac.pow(e));
          } else {
            coef = coef.mul(baseFrac);
          }
        } else if (m[5] !== undefined) {
          partsVar.push({ v: m[5], e: m[6] || '1' });
        }
      }
      if (!matched) return null;

      partsVar.sort((a, b) => a.v.localeCompare(b.v));
      const key = partsVar.map(p => `${p.v}^${p.e}`).join('|');
      return { coef, key };
    }).filter(Boolean);
  }
</script>
"""

JS_TECLADO_RAPIDO = """
<script>
  function mostrarTabKey(id) {
    document.querySelectorAll('.tab-key-panel').forEach(p => p.classList.add('hidden'));
    const el = document.getElementById(id);
    if (el) el.classList.remove('hidden');
  }

  // Compatible tanto con <math-field> (MathLive) como con <input type="text">
  if (typeof window.ins !== 'function') {
    window._campoActivo = null;
    document.addEventListener('focusin', (e) => {
      if (e.target.tagName === 'MATH-FIELD' || (e.target.tagName === 'INPUT' && e.target.type === 'text')) {
        window._campoActivo = e.target;
      }
    });
    window.ins = function(latexSnippet) {
      const el = window._campoActivo || document.querySelector('math-field, input[type="text"]');
      if (!el) return;
      el.focus();
      if (el.tagName === 'MATH-FIELD' && el.executeCommand) {
        el.executeCommand(['insert', latexSnippet]);
      } else {
        const plain = latexSnippet
          .replace(/\\\\frac\\{#0\\}\\{#1\\}/g, '()/()')
          .replace(/\\\\sqrt\\{#0\\}/g, 'sqrt()')
          .replace(/\\\\left\\|#0\\\\right\\|/g, '||')
          .replace(/\\^\\{#0\\}/g, '^')
          .replace(/#\\d+/g, '')
          .replace(/\\\\/g, '');
        const start = el.selectionStart || el.value.length;
        const end = el.selectionEnd || el.value.length;
        el.value = el.value.slice(0, start) + plain + el.value.slice(end);
        el.dispatchEvent(new Event('input', { bubbles: true }));
      }
    };
  }
</script>
"""


def inyectar_teclado_rapido(html: str) -> str:
    """Inyecta el Teclado Matemático Rápido y el motor algebraico centralizado en cualquier visualizador HTML."""
    if "<!-- TECLADO_RAPIDO -->" in html:
        html = html.replace("<!-- TECLADO_RAPIDO -->", HTML_TECLADO_RAPIDO)
    if "</head>" in html:
        html = html.replace("</head>", f"{JS_MOTOR_ALGEBRA}\n</head>")
    if "</body>" in html:
        html = html.replace("</body>", f"{JS_TECLADO_RAPIDO}\n</body>")
    return html