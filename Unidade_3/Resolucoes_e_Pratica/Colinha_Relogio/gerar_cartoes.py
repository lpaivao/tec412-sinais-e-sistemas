# Gera os cartões da colinha (Unidade 3) para o mostrador "Fotos" do Galaxy Watch.
# Conteúdo: só o essencial para revisão (fórmulas e macetes, sem questões).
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


# ---------------------------------------------------------------- gráfico (SVG)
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
    ("Euler", [
        f"{EJ('±jθ')} = cos θ ± j sen θ",
        f"cos θ = ({EJ('jθ')} + {EJ('−jθ')})/2",
        f"sen θ = ({EJ('jθ')} − {EJ('−jθ')})/(2j)",
        f"{EJ('jθ')} + {EJ('−jθ')} = 2 cos θ",
        f"{EJ('jθ')} − {EJ('−jθ')} = 2j sen θ",
        f"{EJ('−jθ')} − {EJ('jθ')} = −2j sen θ",
    ]),
    ("1 − e" + s("−jθ") + ": metade do expoente", [
        f"<i>põe {EJ('−jθ/2')} em evidência:</i>",
        f"1 − {EJ('−jθ')} = {EJ('−jθ/2')}({EJ('jθ/2')} − {EJ('−jθ/2')})",
        f"<b>1 − {EJ('−jθ')} = {EJ('−jθ/2')} · 2j sen(θ/2)</b>",
        f"1 + {EJ('−jθ')} = {EJ('−jθ/2')} · 2 cos(θ/2)",
        f"(1 − {EJ('−jΩN')})/(1 − {EJ('−jΩ')})",
        f"= {EJ('−jΩ(N−1)/2')} · sen(ΩN/2)/sen(Ω/2)",
    ]),
    ("PG infinita", [
        "<i>à direita, só com |r| &lt; 1:</i>",
        f"Σ{b('n=A')}{s('∞')} r{s('n')} = r{s('A')}/(1 − r)",
        "A = 0: 1/(1 − r)",
        "<i>à esquerda, só com |r| &gt; 1:</i>",
        f"Σ{b('n=−∞')}{s('B')} r{s('n')} = r{s('B+1')}/(r − 1)",
        "B = −1: 1/(r − 1) ;  B = 0: r/(r − 1)",
    ]),
    ("Série contínua", [
        "ω₀ = 2π/T₀",
        f"x(t) = Σ{b('k')} a{b('k')} {EJ('jkω₀t')}",
        f"a{b('k')} = (1/T₀) ∫{b('T₀')} x(t) {EJ('−jkω₀t')} dt",
        "a₀ = (1/T₀) ∫ x dt = valor médio",
        "<i>integra em qualquer período de T₀</i>",
    ]),
    ("Série discreta", [
        "período N ;  Ω₀ = 2π/N",
        f"x[n] = Σ{b('k=⟨N⟩')} a{b('k')} {EJ('jkΩ₀n')}",
        f"a{b('k')} = (1/N) Σ{b('n=⟨N⟩')} x[n] {EJ('−jkΩ₀n')}",
        f"a{b('k+N')} = a{b('k')} ;  a₀ = valor médio",
        "<i>⟨N⟩: quaisquer N valores seguidos</i>",
    ]),
    ("Transformada contínua", [
        f"X(jω) = ∫ x(t) {EJ('−jωt')} dt",
        f"x(t) = (1/2π) ∫ X(jω) {EJ('jωt')} dω",
        "X(j0) = ∫ x(t) dt  (área)",
        "x real ⇒ X(−jω) = X*(jω)",
        "<i>espectro contínuo em ω</i>",
    ]),
    ("Transformada discreta", [
        f"X(e{s('jΩ')}) = Σ{b('n')} x[n] {EJ('−jΩn')}",
        f"x[n] = (1/2π) ∫{b('2π')} X(e{s('jΩ')}) {EJ('jΩn')} dΩ",
        "período 2π: desenhe de −π a π",
        "Ω = 0: Σ x[n] ;  Ω = π: Σ (−1)" + s("n") + " x[n]",
        "x[±n] = a ⇒ 2a cos Ωn",
        "x[n] = a, x[−n] = −a ⇒ −2ja sen Ωn",
        f"<i>igual para h[n] → H(e{s('jΩ')})</i>",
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
    ("LIT: autofunção", [
        f"{EJ('jωt')} → H(jω) {EJ('jωt')}",
        f"b{b('k')} = a{b('k')} H(jkω₀)  ou  a{b('k')} H(e{s('jkΩ₀')})",
        "h real ⇒ H(−jω) = H*(jω)",
        "cos(ω₀t + φ) → |H| cos(ω₀t + φ + ∠H)",
        "A = |H(jω₀)| ;  t₀ = −∠H(jω₀)/ω₀",
    ]),
    # Unidade 1
    ("Energia, potência e RMS", [
        f"E = ∫{b('−∞')}{s('∞')} |x(t)|² dt  ou  Σ{b('n')} |x[n]|²",
        f"P = lim{b('T→∞')} (1/2T) ∫{b('−T')}{s('T')} |x(t)|² dt",
        f"periódico: P = (1/T₀) ∫{b('T₀')} |x(t)|² dt",
        f"<b>x{b('RMS')} = √P</b>",
        "A cos(ω₀t + φ): P = A²/2 ;  RMS = A/√2",
        "soma: P = A₀² + A₁²/2 + A₂²/2 + …",
        "<i>frequências distintas: some P, nunca RMS</i>",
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
