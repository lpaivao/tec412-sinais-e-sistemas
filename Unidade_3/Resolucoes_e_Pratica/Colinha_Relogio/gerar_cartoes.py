# Gera um HTML 480x480 por cartão da colinha (Unidade 3) para o mostrador "Fotos" do relógio.
# Conteúdo fica dentro do círculo e acima da faixa do relógio (y > ~330 fica livre).
# Uso: python gerar_cartoes.py <pasta_de_saida>
import math, os, sys


def s(x):  # sobrescrito
    return f"<sup>{x}</sup>"


def b(x):  # subscrito
    return f"<sub>{x}</sub>"


# ---------------------------------------------------------------- gráficos (SVG)
def grafico(w, h, xr, yr, curvas=(), palitos=(), xt=(), yt=(), claro=False, fs=13):
    eixo, cor, txt = ("#555", "#c0392b", "#111") if claro else ("#999", "#ff6b5a", "#ddd")
    ml, mr, mt, mb = 30, 8, 8, 18

    def X(x):
        return ml + (x - xr[0]) / (xr[1] - xr[0]) * (w - ml - mr)

    def Y(y):
        return mt + (yr[1] - y) / (yr[1] - yr[0]) * (h - mt - mb)

    o = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Segoe UI,Arial">',
         f'<line x1="{ml}" y1="{Y(0):.1f}" x2="{w-mr}" y2="{Y(0):.1f}" stroke="{eixo}"/>',
         f'<line x1="{X(0):.1f}" y1="{mt}" x2="{X(0):.1f}" y2="{h-mb}" stroke="{eixo}" stroke-width="0.6"/>']
    for x, r in xt:
        o.append(f'<line x1="{X(x):.1f}" y1="{Y(0)-3:.1f}" x2="{X(x):.1f}" y2="{Y(0)+3:.1f}" stroke="{eixo}"/>')
        o.append(f'<text x="{X(x):.1f}" y="{h-4}" font-size="{fs}" fill="{txt}" text-anchor="middle">{r}</text>')
    for y, r in yt:
        o.append(f'<line x1="{ml}" y1="{Y(y):.1f}" x2="{w-mr}" y2="{Y(y):.1f}" stroke="{eixo}" stroke-width="0.4" stroke-dasharray="2,3"/>')
        o.append(f'<text x="{ml-3}" y="{Y(y)+4:.1f}" font-size="{fs}" fill="{txt}" text-anchor="end">{r}</text>')
    for pts, tracejado in curvas:
        d = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)
        extra = ' stroke-dasharray="4,3" opacity="0.7"' if tracejado else ""
        o.append(f'<polyline points="{d}" fill="none" stroke="{cor}" stroke-width="1.8"{extra}/>')
    for x, y in palitos:
        o.append(f'<line x1="{X(x):.1f}" y1="{Y(0):.1f}" x2="{X(x):.1f}" y2="{Y(y):.1f}" stroke="{txt}" stroke-width="1.6"/>')
        o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="2.6" fill="{txt}"/>')
    o.append("</svg>")
    return "".join(o)


def amostrar(f, a, z, n=400):
    return [(a + (z - a) * i / n, f(a + (z - a) * i / n)) for i in range(n + 1)]


T = 0.25  # exemplo dos gráficos do pulso (zeros em k = ±4, ±8)
N = 5     # exemplo dos gráficos de h[n]


def X_pulso(w):  # T0 = 1
    return T if abs(w) < 1e-9 else 2 * math.sin(w * T / 2) / w


def R(O):
    return N if abs(math.sin(O / 2)) < 1e-9 else math.sin(O * N / 2) / math.sin(O / 2)


PI = math.pi
XT_W = [(-16 * PI, "−4π/T"), (-8 * PI, "−2π/T"), (8 * PI, "2π/T"), (16 * PI, "4π/T")]
XT_K = [(-8, "−8"), (-4, "−4"), (0, "0"), (4, "4"), (8, "8")]
XT_O = [(-PI, "−π"), (-2 * PI / N, "−2π/N"), (2 * PI / N, "2π/N"), (PI, "π")]


def g_modX(w, h, **kw):
    return grafico(w, h, (-24 * PI, 24 * PI), (0, T * 1.1),
                   curvas=[(amostrar(lambda x: abs(X_pulso(x)), -24 * PI, 24 * PI), False)],
                   xt=XT_W, yt=[(T, "T")], **kw)


def g_faseX(w, h, **kw):
    pts = []
    for m in range(-3, 3):  # blocos entre zeros consecutivos
        a, z = m * 8 * PI, (m + 1) * 8 * PI
        v = PI if X_pulso((a + z) / 2) < 0 else 0
        pts += [(a, v), (z, v)]
    return grafico(w, h, (-24 * PI, 24 * PI), (0, PI * 1.25), curvas=[(pts, False)],
                   xt=XT_W, yt=[(PI, "π")], **kw)


def g_ak(w, h, **kw):
    ks = range(-8, 9)
    return grafico(w, h, (-9, 9), (0, T * 1.15),
                   curvas=[(amostrar(lambda k: abs(X_pulso(2 * PI * k)), -9, 9), True)],
                   palitos=[(k, abs(X_pulso(2 * PI * k))) for k in ks], xt=XT_K, yt=[(T, "T")], **kw)


def g_faseak(w, h, **kw):
    ks = range(-8, 9)
    pal = [(k, PI if X_pulso(2 * PI * k) < -1e-9 else 0) for k in ks if k % 4 != 0 or k == 0]
    return grafico(w, h, (-9, 9), (0, PI * 1.25), palitos=pal, xt=XT_K, yt=[(PI, "π")], **kw)


def g_modH(w, h, **kw):
    return grafico(w, h, (-PI, PI), (0, N * 1.1),
                   curvas=[(amostrar(lambda o: abs(R(o)), -PI, PI), False)],
                   xt=XT_O, yt=[(N, "N")], **kw)


def g_faseH(w, h, **kw):
    def fase(o):
        a = -o * (N - 1) / 2 + (0 if R(o) >= 0 else (PI if o > 0 else -PI))
        return (a + PI) % (2 * PI) - PI

    z = 2 * PI / N
    bordas = [-PI, -2 * z, -z, z, 2 * z, PI]
    curvas = [(amostrar(fase, a + 1e-6, c - 1e-6, 60), False) for a, c in zip(bordas, bordas[1:])]
    return grafico(w, h, (-PI, PI), (-PI, PI), curvas=curvas, xt=XT_O, yt=[(PI, "π"), (-PI, "−π")], **kw)


# ---------------------------------------------------------------- cartões
def G(titulo, svg, legenda):
    return (titulo, [svg, f"<i>{legenda}</i>"])


EJ = lambda x: "e" + s(x)

CARDS = [
    ("Definições", [
        "ω" + b("0") + " = 2π/T" + b("0"),
        f"x(t) = Σ a{b('k')} {EJ('jkω₀t')}",
        f"a{b('k')} = (1/T{b('0')}) ∫{b('T₀')} x(t) {EJ('−jkω₀t')} dt",
        f"X(jω) = ∫ x(t) {EJ('−jωt')} dt",
        f"H({EJ('jΩ')}) = Σ{b('n')} h[n] {EJ('−jΩn')}",
    ]),
    ("Euler", [
        f"{EJ('jθ')} = cos θ + j sen θ",
        f"{EJ('jθ')} + {EJ('−jθ')} = 2 cos θ",
        f"{EJ('jθ')} − {EJ('−jθ')} = 2j sen θ",
        f"{EJ('−jθ')} − {EJ('jθ')} = −2j sen θ",
    ]),
    ("Complexos", [
        "1/j = −j ;  j² = −1",
        f"j = {EJ('jπ/2')} ;  −1 = {EJ('±jπ')}",
        f"{EJ('±j2πk')} = 1",
        f"{EJ('±jπk')} = (−1){s('k')}",
        f"|{EJ('jθ')}| = 1 ;  z+z* = 2Re z",
    ]),
    ("Q1 demonstração (1)", [
        f"x(t) = Σ a{b('k')} {EJ('jkω₀t')}",
        "x real: x = x*",
        f"x* = Σ a{b('k')}* {EJ('−jkω₀t')}",
        f"m = −k: x* = Σ a{b('−m')}* {EJ('jmω₀t')}",
        f"⇒ a{b('−k')} = a{b('k')}* (a{b('0')} real)",
    ]),
    ("Q1 demonstração (2)", [
        f"x = a{b('0')} + Σ{b('1')}{s('∞')} a{b('k')}{EJ('jkω₀t')}",
        f"+ Σ{b('−∞')}{s('−1')} a{b('k')}{EJ('jkω₀t')}",
        "no 2º: troca k por −k",
        f"x = a{b('0')} + Σ{b('1')}{s('∞')} (a{b('k')}{EJ('jkω₀t')}",
        f"+ a{b('k')}*{EJ('−jkω₀t')})",
    ]),
    ("Q1 demonstração (3)", [
        f"a{b('k')} = |a{b('k')}| {EJ('jθₖ')}",
        f"Σ |a{b('k')}| ({EJ('j(kω₀t+θₖ)')} + {EJ('−j(kω₀t+θₖ)')})",
        f"x = a{b('0')} + Σ{b('1')}{s('∞')} 2|a{b('k')}| cos(kω{b('0')}t+θ{b('k')})",
        "<i>concluir: DC + cossenos ponderados</i>",
        "<i>e harmonicamente relacionados</i>",
    ]),
    ("Q2 transformada (1)", [
        "x = 1 em |t| ≤ T/2",
        f"X(jω) = ∫{b('−T/2')}{s('T/2')} {EJ('−jωt')} dt",
        "ω = 0: ∫ 1 dt",
        "= T/2 − (−T/2) = T",
    ]),
    ("Q2 transformada (2)", [
        f"ω≠0: [{EJ('−jωt')}/(−jω)]{b('−T/2')}{s('T/2')}",
        f"= ({EJ('jωT/2')} − {EJ('−jωT/2')})/(jω)",
        "= 2j sen(ωT/2)/(jω)",
        "X(jω) = 2 sen(ωT/2)/ω",
        "zeros: ω = 2πm/T, m≠0",
    ]),
    ("Q2 série (1)", [
        "T" + b("0") + " = 1 ⇒ ω" + b("0") + " = 2π",
        f"a{b('k')} = ∫{b('−T/2')}{s('T/2')} {EJ('−j2πkt')} dt",
        f"a{b('0')} = T/2 − (−T/2) = T",
        f"k≠0: [{EJ('−j2πkt')}/(−j2πk)]",
    ]),
    ("Q2 série (2)", [
        f"= ({EJ('jπkT')} − {EJ('−jπkT')})/(j2πk)",
        f"a{b('k')} = sen(kπT)/(kπ)",
        f"x{b('p')}(t) = T + Σ{b('k≠0')} a{b('k')} {EJ('j2πkt')}",
        f"confere: a{b('k')} = X(jkω{b('0')})/T{b('0')}",
    ]),
    G("|X(jω)|", g_modX(350, 170), "contínua, par, pico T"),
    G("Fase de X(jω)", g_faseX(350, 150), "0 se X&gt;0 · π se X&lt;0"),
    G("|a" + b("k") + "| (T = 0,25)", g_ak(350, 170), "palitos sob a envoltória |X|"),
    G("Fase de a" + b("k"), g_faseak(350, 150), "0 ou π · a₄ = a₈ = 0 (sem fase)"),
    ("Q2 conclusões", [
        f"1. a{b('k')} = amostras de X/T{b('0')}",
        "2. periódico: espectro discreto;",
        "T₀→∞: vira a transformada",
        "3. pulso estreito: espectro largo",
        "4. real e par: X e a" + b("k") + " reais, pares",
    ]),
    ("h[n] = 1, 0..N−1", [
        f"H = Σ{b('0')}{s('N−1')} {EJ('−jΩn')}",
        "Ω = 2πm: H = N",
        f"senão: (1−{EJ('−jΩN')})/(1−{EJ('−jΩ')})",
        f"1−{EJ('−jθ')} = {EJ('−jθ/2')}·2j sen(θ/2)",
        f"H = {EJ('−jΩ(N−1)/2')}·sen(ΩN/2)/sen(Ω/2)",
    ]),
    G("|H| (N = 5)", g_modH(350, 170), "pico N · zeros 2πm/N · período 2π"),
    G("Fase de H (N = 5)", g_faseH(350, 170), "inclinação −(N−1)/2 · saltos de π"),
    ("h[n]: conclusões", [
        "passa-baixas (média móvel",
        "sem o fator 1/N)",
        "periódica em 2π",
        "fase linear: atraso (N−1)/2",
        "N maior: mais seletivo, atrasa mais",
    ]),
    ("a" + b("k") + " → cossenos (3.1, 3.21)", [
        f"A{b('k')} = 2|a{b('k')}| ;  φ{b('k')} = ∠a{b('k')}",
        "3.1: 4cos(πt/4)",
        "+ 8cos(3πt/4 + π/2)",
        "3.21: 2cos(πt/4 + π/2)",
        "+ 4cos(5πt/4)",
    ]),
    ("Senos → a" + b("k") + " (3.3)", [
        "ω₀ = MDC das frequências",
        "A cos: A/2 e A/2",
        "B sen: −jB/2 (+k), +jB/2 (−k)",
        "ω₀ = π/3 ; a₀ = 2 ; a" + b("±2") + " = ½",
        "a₅ = −2j ;  a" + b("−5") + " = 2j",
    ]),
    ("Onda ±1,5 (3.4)", [
        f"T=2 ;  a₀ = ½(1,5−1,5) = 0",
        f"a{b('k')} = ¾[∫{b('0')}{s('1')} − ∫{b('1')}{s('2')}] {EJ('−jkπt')} dt",
        f"= 3/(−j4kπ)·[2(−1){s('k')} − 2]",
        f"= 3(1−(−1){s('k')})/(j2kπ)",
        "par: 0 ;  ímpar: −3j/(kπ)",
    ]),
    ("h de 5 amostras (3.38)", [
        "h = {−1, −1, <u>1</u>, 1, 1}",
        f"H = −{EJ('j2Ω')} − {EJ('jΩ')} + 1",
        f"+ {EJ('−jΩ')} + {EJ('−j2Ω')}",
        "H = 1 − 2j(sen Ω + sen 2Ω)",
        "<i>sublinhado: n = 0</i>",
    ]),
    ("3.38: saída", [
        "x = Σ δ[n−4k]: Ω₀ = π/2",
        f"a{b('k')} = ¼ ;  b{b('k')} = ¼·H({EJ('jkπ/2')})",
        "b₀ = ¼ ;  b₁ = ¼ − j/2",
        "b₂ = ¼ ;  b₃ = ¼ + j/2",
    ]),
    ("Cosseno no LIT (6.1)", [
        "entra cos(ω₀t + φ₀), h real",
        "sai |H| cos(ω₀t + φ₀ + ∠H)",
        "A = |H(jω₀)|",
        "t₀ = −∠H(jω₀)/ω₀",
        "<i>H(−jω₀) = H*(jω₀)</i>",
    ]),
    ("Antes de entregar", [
        "k=0, ω=0, Ω=0 à parte",
        "análise: expoente com −",
        "A" + b("k") + " = 2|a" + b("k") + "|",
        "módulo nunca negativo",
        "conta toda escrita + gráficos",
    ]),
]

TPL = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;background:#000;}}
body{{width:480px;height:480px;overflow:hidden;position:relative;
 font-family:"Segoe UI",Arial,sans-serif;color:#fff;}}
.n{{position:absolute;top:34px;left:0;right:0;text-align:center;font-size:15px;color:#888;}}
.box{{position:absolute;top:58px;left:56px;right:56px;height:268px;
 display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;}}
.t{{font-size:24px;font-weight:700;color:#ff6b5a;margin-bottom:10px;white-space:nowrap;}}
.l{{font-family:"Cambria Math",Cambria,"Times New Roman",serif;font-size:{fs}px;line-height:1.3;margin:2px 0;white-space:nowrap;}}
.l i{{font-family:"Segoe UI",Arial,sans-serif;font-style:normal;color:#aaa;font-size:17px;}}
sup,sub{{font-size:68%;line-height:0;}}
</style></head><body>
<div class="n">{i}/{tot}</div>
<div class="box"><div class="t">{titulo}</div>{linhas}</div>
</body></html>"""

if __name__ == "__main__":
    OUT = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    tot = len(CARDS)
    for i, (titulo, linhas) in enumerate(CARDS, 1):
        fs = 26 if len(linhas) <= 4 else 23
        html = TPL.format(i=i, tot=tot, titulo=titulo, fs=fs,
                          linhas="".join(f'<div class="l">{l}</div>' for l in linhas))
        with open(os.path.join(OUT, f"card{i:02d}.html"), "w", encoding="utf-8") as f:
            f.write(html)
    print(tot)
