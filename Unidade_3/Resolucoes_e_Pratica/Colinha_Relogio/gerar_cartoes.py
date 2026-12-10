# Gera os cartões da colinha (Unidade 3) para o mostrador "Fotos" do Galaxy Watch.
# Conteúdo: fórmulas, identidades e macetes (sem resolução de questões).
# O mostrador usa no máximo 20 fotos de um álbum: manter len(CARDS) <= 20.
# Cada cartão é um HTML 480x480 renderizado pelo Chrome sem janela e reduzido para 432x432.
# O conteúdo fica dentro do círculo e acima da faixa do relógio (y > ~330 fica livre).
# Uso: python gerar_cartoes.py            -> grava colinha_XX.png ao lado deste script
import glob, math, os, subprocess, sys, tempfile

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
MAX_FOTOS = 20


def s(x):  # sobrescrito
    return f"<sup>{x}</sup>"


def b(x):  # subscrito
    return f"<sub>{x}</sub>"


EJ = lambda x: "e" + s(x)


# ---------------------------------------------------------------- gráficos (SVG)
def grafico(w, h, xr, yr, curvas=(), palitos=(), xt=(), yt=(), fs=13):
    eixo, cor, txt = "#999", "#ff6b5a", "#ddd"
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
        cor_c = txt if tracejado else cor
        o.append(f'<polyline points="{d}" fill="none" stroke="{cor_c}" stroke-width="1.8"{extra}/>')
    for x, y in palitos:
        o.append(f'<line x1="{X(x):.1f}" y1="{Y(0):.1f}" x2="{X(x):.1f}" y2="{Y(y):.1f}" stroke="{txt}" stroke-width="1.6"/>')
        o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="2.6" fill="{txt}"/>')
    o.append("</svg>")
    return "".join(o)


def amostrar(f, a, z, n=400):
    return [(a + (z - a) * i / n, f(a + (z - a) * i / n)) for i in range(n + 1)]


PI = math.pi
T = 0.25  # pulso de exemplo (zeros em ω = ±8π, ±16π, ...)
XT_W = [(-16 * PI, "−4π/T"), (-8 * PI, "−2π/T"), (8 * PI, "2π/T"), (16 * PI, "4π/T")]


def X_pulso(w):
    return T if abs(w) < 1e-9 else 2 * math.sin(w * T / 2) / w


def g_rebate(w, h):  # R com sinal (tracejado) e |R| (cheio)
    return grafico(w, h, (-24 * PI, 24 * PI), (-T * 0.3, T * 1.1),
                   curvas=[(amostrar(X_pulso, -24 * PI, 24 * PI), True),
                           (amostrar(lambda x: abs(X_pulso(x)), -24 * PI, 24 * PI), False)],
                   xt=XT_W, yt=[(T, "T")])


def g_fase_pi(w, h):  # fase 0 onde R > 0, π onde R < 0
    pts = []
    for m in range(-3, 3):
        a, z = m * 8 * PI, (m + 1) * 8 * PI
        v = PI if X_pulso((a + z) / 2) < 0 else 0
        pts += [(a, v), (z, v)]
    return grafico(w, h, (-24 * PI, 24 * PI), (0, PI * 1.25), curvas=[(pts, False)],
                   xt=XT_W, yt=[(PI, "π")])


def rosa(w=340, h=186):  # rosa dos ventos complexa
    cx, cy, r = w / 2, 93, 56
    cor, eixo, txt = "#ff6b5a", "#777", "#fff"
    sup = lambda t: f'<tspan dy="-8" font-size="12">{t}</tspan>'
    o = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Cambria Math,Cambria,serif" font-size="18">',
         '<defs><marker id="p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{cor}"/></marker></defs>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{eixo}" stroke-dasharray="3,3"/>',
         f'<line x1="{cx-r-6}" y1="{cy}" x2="{cx+r+6}" y2="{cy}" stroke="{eixo}"/>',
         f'<line x1="{cx}" y1="{cy-r-6}" x2="{cx}" y2="{cy+r+6}" stroke="{eixo}"/>']
    for dx, dy in [(r, 0), (0, -r), (-r, 0), (0, r)]:
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+dx*0.97:.1f}" y2="{cy+dy*0.97:.1f}" stroke="{cor}" stroke-width="2.2" marker-end="url(#p)"/>')
    # arco do ângulo (anti-horário = +)
    a = math.radians(40)
    o.append(f'<path d="M{cx+26},{cy} A26,26 0 0 0 {cx+26*math.cos(a):.1f},{cy-26*math.sin(a):.1f}" fill="none" stroke="#bbb" stroke-width="1.2"/>')
    o.append(f'<text x="{cx+30}" y="{cy-12}" font-size="14" fill="#bbb">+θ</text>')
    o.append(f'<text x="{cx}" y="{cy-r-12}" fill="{txt}" text-anchor="middle">+j = e{sup("jπ/2")}</text>')
    o.append(f'<text x="{cx}" y="{cy+r+26}" fill="{txt}" text-anchor="middle">−j = e{sup("−jπ/2")}</text>')
    o.append(f'<text x="{cx+r+10}" y="{cy-6}" fill="{txt}">+1</text>')
    o.append(f'<text x="{cx+r+10}" y="{cy+20}" fill="{txt}">e{sup("j0")}</text>')
    o.append(f'<text x="{cx-r-10}" y="{cy-6}" fill="{txt}" text-anchor="end">−1</text>')
    o.append(f'<text x="{cx-r-10}" y="{cy+20}" fill="{txt}" text-anchor="end">e{sup("±jπ")}</text>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- cartões
def G(titulo, *svgs_e_legenda):
    *svgs, legenda = svgs_e_legenda
    return (titulo, [*svgs, f"<i>{legenda}</i>"])


CARDS = [
    G("Rosa dos ventos", rosa(), "anti-horário = fase +  ·  1/j = −j"),
    ("Forma polar  A·e" + s("jθ"), [
        f"A ≥ 0 sempre: o lado fica no {EJ('jθ')}",
        f"5 = 5{EJ('j0')} ;  −5 = 5{EJ('jπ')}",
        f"4j = 4{EJ('jπ/2')} ;  −2j = 2{EJ('−jπ/2')}",
        "a + bj: A = √(a² + b²)",
        "θ = arctg(b/a) ;  a &lt; 0: soma ±π",
        "produto: multiplica A, soma θ",
    ]),
    ("Euler", [
        f"{EJ('±jθ')} = cos θ ± j sen θ",
        f"cos θ = ({EJ('jθ')} + {EJ('−jθ')})/2",
        f"sen θ = ({EJ('jθ')} − {EJ('−jθ')})/(2j)",
        f"{EJ('jθ')} + {EJ('−jθ')} = 2 cos θ",
        f"{EJ('jθ')} − {EJ('−jθ')} = 2j sen θ",
        f"{EJ('−jθ')} − {EJ('jθ')} = −2j sen θ",
    ]),
    ("Exponenciais de π e conjugado", [
        f"{EJ('±j2πk')} = 1 ;  {EJ('±jπk')} = (−1){s('k')}",
        f"{EJ('±jπ/2')} = ±j ;  |{EJ('jθ')}| = 1",
        f"{EJ('a')}·{EJ('b')} = {EJ('a+b')} ;  1/{EJ('jθ')} = {EJ('−jθ')}",
        f"({EJ('jθ')})* = {EJ('−jθ')} ;  (z₁z₂)* = z₁*z₂*",
        "z + z* = 2 Re{z} ;  z − z* = 2j Im{z}",
        "z · z* = |z|²",
    ]),
    ("Integral, PG e metade do expoente", [
        f"∫ {EJ('−jαt')} dt = {EJ('−jαt')}/(−jα)  (α ≠ 0)",
        "α = 0 à parte: ∫ 1 dt",
        f"Σ{b('0')}{s('N−1')} r{s('n')} = (1 − r{s('N')})/(1 − r) ;  r = 1: N",
        f"1 − {EJ('−jθ')} = {EJ('−jθ/2')}·2j sen(θ/2)",
        f"{EJ('jθ')} − 1 = {EJ('jθ/2')}·2j sen(θ/2)",
        f"(1 − {EJ('−jΩN')})/(1 − {EJ('−jΩ')})",
        f"= {EJ('−jΩ(N−1)/2')}·sen(ΩN/2)/sen(Ω/2)",
    ]),
    ("Qual ferramenta", [
        "contínuo periódico → a" + b("k") + " (raias)",
        "contínuo aperiódico → X(jω)",
        "sistema h(t) → H(jω)",
        "sistema h[n] → H(e" + s("jΩ") + "), período 2π",
        "<i>análise: expoente com − · síntese: com +</i>",
    ]),
    ("Série de Fourier", [
        "ω₀ = 2π/T₀",
        f"x(t) = Σ{b('k')} a{b('k')} {EJ('jkω₀t')}",
        f"a{b('k')} = (1/T₀) ∫{b('T₀')} x(t) {EJ('−jkω₀t')} dt",
        "a₀ = (1/T₀) ∫ x dt = valor médio",
        "<i>integra em qualquer período de T₀</i>",
    ]),
    ("Transformada contínua", [
        f"X(jω) = ∫ x(t) {EJ('−jωt')} dt",
        f"x(t) = (1/2π) ∫ X(jω) {EJ('jωt')} dω",
        "X(j0) = ∫ x(t) dt  (área)",
        "x real ⇒ X(−jω) = X*(jω)",
        "<i>espectro contínuo em ω</i>",
    ]),
    ("H(e" + s("jΩ") + ") discreto", [
        f"H(e{s('jΩ')}) = Σ{b('n')} h[n] {EJ('−jΩn')}",
        "período 2π: desenhe de −π a π",
        "Ω = 0: H = Σ h[n]",
        "Ω = π: H = Σ (−1)" + s("n") + " h[n]",
        "h[±n] = a ⇒ 2a cos Ωn",
        "h[n] = a, h[−n] = −a ⇒ −2ja sen Ωn",
    ]),
    ("Simetrias (x real)", [
        f"a{b('−k')} = a{b('k')}* ;  X(−jω) = X*(jω)",
        "módulo par ; fase ímpar ; a₀ real",
        "real e par ⇒ reais e pares",
        "<i>(fase só 0 ou ±π)</i>",
        "real e ímpar ⇒ imaginários e ímpares",
    ]),
    ("a" + b("k") + " ↔ cossenos", [
        f"x = a₀ + Σ{b('k≥1')} 2|a{b('k')}| cos(kω₀t + ∠a{b('k')})",
        f"A{b('k')} = 2|a{b('k')}| ;  φ{b('k')} = ∠a{b('k')}",
        f"A cos(kω₀t + φ) ⇒ a{b('±k')} = (A/2){EJ('±jφ')}",
        "<i>só k ≥ 1: o −k já vem casado</i>",
    ]),
    ("Senos → a" + b("k") + " sem integral", [
        "ω₀ = MDC das frequências",
        "constante C ⇒ a₀ = C",
        f"A cos(mω₀t) ⇒ a{b('±m')} = A/2",
        f"B sen(mω₀t) ⇒ a{b('m')} = −jB/2",
        f"e a{b('−m')} = +jB/2 ;  demais a{b('k')} = 0",
    ]),
    ("Pulso Π(t/T)", [
        "1 em |t| ≤ T/2, 0 fora",
        "X(jω) = 2 sen(ωT/2)/ω",
        "= T·sen(ωT/2)/(ωT/2) ;  X(j0) = T",
        "zeros: ω = 2πm/T, m ≠ 0",
        "periódico (T₀): a₀ = T/T₀",
        f"a{b('k')} = sen(kπT/T₀)/(kπ) = X(jkω₀)/T₀",
    ]),
    ("Pares de transformada", [
        "δ(t) ↔ 1 ;  1 ↔ 2πδ(ω)",
        f"δ(t − t₀) ↔ {EJ('−jωt₀')}",
        f"{EJ('−at')}u(t) ↔ 1/(a + jω), a &gt; 0",
        f"{EJ('jω₀t')} ↔ 2πδ(ω − ω₀)",
        "cos ω₀t ↔ π[δ(ω−ω₀) + δ(ω+ω₀)]",
        f"a{s('n')}u[n] ↔ 1/(1 − a{EJ('−jΩ')}), |a| &lt; 1",
    ]),
    ("Propriedades", [
        f"x(t − t₀) ↔ {EJ('−jωt₀')} X(jω)",
        f"{EJ('jω₀t')} x(t) ↔ X(j(ω − ω₀))",
        "dx/dt ↔ jω X(jω)",
        "x ∗ h ↔ X · H  (contínuo e discreto)",
        f"x[n − n₀] ↔ {EJ('−jΩn₀')} X(e{s('jΩ')})",
        f"Parseval: (1/T₀)∫|x|² dt = Σ|a{b('k')}|²",
    ]),
    ("LIT: autofunção", [
        f"{EJ('jωt')} → H(jω) {EJ('jωt')}",
        f"b{b('k')} = a{b('k')} H(jkω₀)  ou  a{b('k')} H(e{s('jkΩ₀')})",
        "h real ⇒ H(−jω) = H*(jω)",
        "cos(ω₀t + φ) → |H| cos(ω₀t + φ + ∠H)",
        "A = |H(jω₀)| ;  t₀ = −∠H(jω₀)/ω₀",
    ]),
    ("Convolução → produto", [
        f"y[n] = Σ{b('k')} x[k] h[n−k]",
        f"Y = Σ{b('n')} Σ{b('k')} x[k] h[n−k] {EJ('−jΩn')}",
        f"m = n − k: {EJ('−jΩn')} = {EJ('−jΩk')}·{EJ('−jΩm')}",
        f"Y = Σ{b('k')} x[k]{EJ('−jΩk')} · Σ{b('m')} h[m]{EJ('−jΩm')}",
        "Y = X · H",
    ]),
    ("Módulo e fase: regra do sinal", [
        f"F = R·{EJ('jψ')}, R real (pode ser &lt; 0)",
        "|F| = |R|: rebate as barrigas para cima",
        "R &gt; 0: ∠F = ψ",
        f"R &lt; 0: −1 = {EJ('±jπ')} ⇒ ∠F = ψ ± π",
        "R troca de sinal ⇒ fase salta π",
        "<i>fase ímpar: −π em ω &gt; 0 também vale</i>",
    ]),
    G("Rebate e salto de π", g_rebate(350, 104), g_fase_pi(350, 74),
      "tracejado: R com sinal · cheio: |R|"),
    ("Antes de entregar", [
        "k = 0, ω = 0, Ω = 0 à parte",
        "análise com −, síntese com +",
        "A" + b("k") + " = 2|a" + b("k") + "| ;  1/j = −j",
        "módulo nunca negativo",
        "fase salta π onde o sinal troca",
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
.t{{font-size:{ft}px;font-weight:700;color:#ff6b5a;margin-bottom:8px;white-space:nowrap;}}
.l{{font-family:"Cambria Math",Cambria,"Times New Roman",serif;font-size:{fs}px;line-height:1.3;margin:2px 0;white-space:nowrap;}}
.l i{{font-family:"Segoe UI",Arial,sans-serif;font-style:normal;color:#aaa;font-size:16px;}}
.l svg{{display:block;}}
sup,sub{{font-size:68%;line-height:0;}}
</style></head><body>
<div class="n">{i}/{tot}</div>
<div class="box"><div class="t">{titulo}</div>{linhas}</div>
</body></html>"""

TAM = {4: 26, 5: 23, 6: 21}  # 7 ou mais linhas: 19


def transbordou(png):
    """Conteúdo fora da área útil: laterais do círculo ou faixa do relógio."""
    im = Image.open(png).convert("L")
    w, h = im.size
    px = im.load()
    for y in range(58, 330):
        for x in list(range(0, 44)) + list(range(w - 44, w)):
            if px[x, y] > 60:
                return f"lateral (x={x}, y={y})"
    for y in range(332, h):
        for x in range(w):
            if px[x, y] > 60:
                return f"abaixo (x={x}, y={y})"
    return None


if __name__ == "__main__":
    tot = len(CARDS)
    assert tot <= MAX_FOTOS, f"{tot} cartões: o mostrador só mostra {MAX_FOTOS}"
    tmp = tempfile.mkdtemp(prefix="cartoes_")
    for png in glob.glob(os.path.join(AQUI, "colinha_*.png")):
        os.remove(png)
    problemas = []
    for i, (titulo, linhas) in enumerate(CARDS, 1):
        fs = TAM.get(len(linhas), 26 if len(linhas) < 4 else 19)
        ft = 24 if len(titulo) <= 26 else 21
        html = TPL.format(i=i, tot=tot, titulo=titulo, fs=fs, ft=ft,
                          linhas="".join(f'<div class="l">{l}</div>' for l in linhas))
        fh = os.path.join(tmp, f"card{i:02d}.html")
        with open(fh, "w", encoding="utf-8") as f:
            f.write(html)
        bruto = os.path.join(tmp, f"card{i:02d}.png")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--window-size=480,480",
                        f"--screenshot={bruto}", "file:///" + fh.replace("\\", "/")],
                       check=True, capture_output=True)
        p = transbordou(bruto)
        if p:
            problemas.append(f"cartão {i:02d} ({titulo}): {p}")
        Image.open(bruto).convert("RGB").resize((432, 432), Image.LANCZOS).save(
            os.path.join(AQUI, f"colinha_{i:02d}.png"))
    print(f"{tot} cartões gerados")
    for p in problemas:
        print("TRANSBORDOU:", p)
