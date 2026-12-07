import pathlib
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_dir = pathlib.Path(__file__).resolve().parent

plt.rcParams.update(
    {
        "figure.facecolor": "white",
        "axes.facecolor": "#fafafa",
        "axes.edgecolor": "#333333",
        "axes.grid": True,
        "grid.alpha": 0.35,
        "grid.linestyle": "--",
        "font.size": 11,
        "axes.titlesize": 11.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
    }
)


def style_ax(ax):
    ax.axhline(0, color="#222222", linewidth=1.1)
    ax.axvline(0, color="#222222", linewidth=0.9, alpha=0.55)


# ---------------- Q21: Discrete Spectrum a_k (Stems / Palitos) ----------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.2, 5.6), sharex=True, constrained_layout=True)
ks = np.arange(-3, 4)
mag21 = np.array([0, 2, 1, 1, 1, 2, 0], dtype=float)
pha21 = np.array([0, np.pi / 2, 0, 0, 0, -np.pi / 2, 0], dtype=float)

m1, s1, _ = ax1.stem(ks, mag21, linefmt="#c0392b", markerfmt="o", basefmt=" ")
plt.setp(s1, linewidth=2.4)
plt.setp(m1, markersize=7, color="#c0392b")
style_ax(ax1)
ax1.set_title(r"Q21 — Série de Fourier de $x(t) = 1 + 2\cos(\omega_0 t) + 4\,\mathrm{sen}(2\omega_0 t)$")
ax1.set_ylabel(r"Magnitude $|a_k|$")
ax1.set_ylim(-0.25, 2.55)
ax1.set_yticks([0, 1, 2])
for k, v in zip(ks, mag21):
    if v > 0:
        ax1.annotate(
            f"{int(v)}",
            (k, v),
            xytext=(0, 6),
            textcoords="offset points",
            ha="center",
            fontweight="bold",
            color="#900",
        )

m2, s2, _ = ax2.stem(ks, pha21, linefmt="#1f618d", markerfmt="o", basefmt=" ")
plt.setp(s2, linewidth=2.4)
plt.setp(m2, markersize=7, color="#1f618d")
style_ax(ax2)
ax2.set_ylabel(r"Fase $\angle a_k$ (rad)")
ax2.set_xlabel(r"Índice harmônico $k$ (somente inteiros — gráfico de hastes!)")
ax2.set_xticks(ks)
ax2.set_ylim(-2.2, 2.2)
ax2.set_yticks([-np.pi / 2, 0, np.pi / 2])
ax2.set_yticklabels([r"$-\pi/2$", r"$0$", r"$+\pi/2$"])
ax2.annotate(
    r"$a_{-2}=+2j \Rightarrow +\pi/2$",
    (-2, np.pi / 2),
    xytext=(12, -4),
    textcoords="offset points",
    fontsize=9.5,
    color="#1f618d",
)
ax2.annotate(
    r"$a_{2}=-2j \Rightarrow -\pi/2$",
    (2, -np.pi / 2),
    xytext=(-108, -4),
    textcoords="offset points",
    fontsize=9.5,
    color="#1f618d",
)
fig.savefig(out_dir / "q21_espectro_serie.png", dpi=160)
plt.close(fig)

# ---------------- Q22: X(jw) = 2 cos(w) -> Bounce + Phase Jumps of pi ----------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.4, 5.8), sharex=True, constrained_layout=True)
w = np.linspace(-2 * np.pi, 2 * np.pi, 2000)
Xw = 2 * np.cos(w)
ax1.plot(w, Xw, "--", color="#888888", linewidth=1.3, label=r"$X(j\omega)=2\cos(\omega)$ (com sinal)")
ax1.plot(w, np.abs(Xw), color="#c0392b", linewidth=2.5, label=r"$|X(j\omega)|=2|\cos(\omega)|$ (rebatido $\geq 0$)")
zeros22 = [-1.5 * np.pi, -0.5 * np.pi, 0.5 * np.pi, 1.5 * np.pi]
ax1.plot(zeros22, [0] * 4, "ko", markersize=5.5, zorder=5)
style_ax(ax1)
ax1.set_title(r"Q22 — $X(j\omega) = 2\cos(\omega)$ (Rebater Magnitude + Saltos de $\pi$ na Fase)")
ax1.set_ylabel(r"Magnitude $|X(j\omega)|$")
ax1.set_ylim(-2.3, 2.55)
ax1.legend(loc="upper right", fontsize=9.5)

segs = [
    (-2 * np.pi, -1.5 * np.pi, 0.0),
    (-1.5 * np.pi, -0.5 * np.pi, np.pi),
    (-0.5 * np.pi, 0.5 * np.pi, 0.0),
    (0.5 * np.pi, 1.5 * np.pi, np.pi),
    (1.5 * np.pi, 2 * np.pi, 0.0),
]
for a, b, val in segs:
    ws = np.linspace(a + 0.015, b - 0.015, 200)
    ax2.plot(ws, np.full_like(ws, val), color="#1f618d", linewidth=2.6)
for z in zeros22:
    ax2.plot([z, z], [0, np.pi], ":", color="#1f618d", linewidth=1.4)
style_ax(ax2)
ax2.set_ylabel(r"Fase $\angle X(j\omega)$")
ax2.set_xlabel(r"Frequência $\omega$ (rad/s)")
ticks22 = [-2 * np.pi, -1.5 * np.pi, -np.pi, -0.5 * np.pi, 0, 0.5 * np.pi, np.pi, 1.5 * np.pi, 2 * np.pi]
ax2.set_xticks(ticks22)
ax2.set_xticklabels(
    [r"$-2\pi$", r"$-\frac{3\pi}{2}$", r"$-\pi$", r"$-\frac{\pi}{2}$", r"$0$", r"$\frac{\pi}{2}$", r"$\pi$", r"$\frac{3\pi}{2}$", r"$2\pi$"]
)
ax2.set_ylim(-0.6, 3.85)
ax2.set_yticks([0, np.pi])
ax2.set_yticklabels([r"$0$", r"$\pi$ (ou $-\pi$)"])
ax2.annotate(
    r"Onde $2\cos\omega < 0 \Rightarrow$ fase salta para $\pi$",
    (np.pi, np.pi),
    xytext=(0, 8),
    textcoords="offset points",
    ha="center",
    fontsize=9.5,
    color="#1f618d",
)
fig.savefig(out_dir / "q22_cosseno_rebate_saltos.png", dpi=160)
plt.close(fig)

# ---------------- Q23: X(jw) = e^{-jw} / (2 + jw) ----------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.2, 5.6), sharex=True, constrained_layout=True)
w23 = np.linspace(-8, 8, 1000)
mag23 = 1.0 / np.sqrt(4 + w23**2)
pha23 = -w23 - np.arctan(w23 / 2.0)

ax1.plot(w23, mag23, color="#c0392b", linewidth=2.5)
ax1.plot([0, -2, 2], [0.5, 1 / np.sqrt(8), 1 / np.sqrt(8)], "ko", markersize=5.5)
ax1.annotate("Pico: 1/2 = 0,5", (0, 0.5), xytext=(10, -4), textcoords="offset points", fontsize=9.5, fontweight="bold")
ax1.annotate(r"$1/(2\sqrt{2})$" + " ≈ 0,35", (2, 1 / np.sqrt(8)), xytext=(10, 4), textcoords="offset points", fontsize=9.5)
style_ax(ax1)
ax1.set_title(r"Q23 — $X(j\omega) = \frac{e^{-j\omega}}{2+j\omega}$ (Sino Par na Magnitude + Fase Ímpar)")
ax1.set_ylabel(r"$|X(j\omega)| = \frac{1}{\sqrt{4+\omega^2}}$")
ax1.set_ylim(-0.03, 0.58)

ax2.plot(w23, -np.arctan(w23 / 2.0), "--", color="#888888", linewidth=1.3, label=r"$-\mathrm{arctg}(\omega/2)$ (sem o atraso)")
ax2.plot(w23, pha23, color="#1f618d", linewidth=2.5, label=r"$\angle X(j\omega) = -\omega - \mathrm{arctg}(\omega/2)$")
ax2.plot([-2, 0, 2], [2 + np.pi / 4, 0, -2 - np.pi / 4], "ko", markersize=5)
style_ax(ax2)
ax2.set_ylabel(r"Fase $\angle X(j\omega)$ (rad)")
ax2.set_xlabel(r"Frequência $\omega$ (rad/s)")
ax2.set_xticks([-8, -6, -4, -2, 0, 2, 4, 6, 8])
ax2.legend(loc="upper right", fontsize=9.5)
fig.savefig(out_dir / "q23_exponencial_atrasada.png", dpi=160)
plt.close(fig)

# ---------------- Q24: Rectangular Pulse CTFT vs CTFS (Prova Q2!) ----------------
fig, axes = plt.subplots(2, 2, figsize=(11.2, 6.4), constrained_layout=True)
(ax_m1, ax_m2), (ax_p1, ax_p2) = axes
w24 = np.linspace(-3 * np.pi, 3 * np.pi, 2400)
X24 = 2 * np.sinc(w24 / np.pi)

ax_m1.plot(w24, X24, "--", color="#999999", linewidth=1.2, label=r"$X(j\omega)$ c/ sinal")
ax_m1.plot(w24, np.abs(X24), color="#c0392b", linewidth=2.4, label=r"$|X(j\omega)|$")
ax_m1.plot([-3 * np.pi, -2 * np.pi, -np.pi, np.pi, 2 * np.pi, 3 * np.pi], [0] * 6, "ko", markersize=4.8)
style_ax(ax_m1)
ax_m1.set_title(r"(a) Transformada $|X(j\omega)| = \left|\frac{2\,\mathrm{sen}(\omega)}{\omega}\right|$ (Contínua)")
ax_m1.set_ylabel("Magnitude")
ax_m1.set_ylim(-0.6, 2.3)
ax_m1.legend(loc="upper right", fontsize=9)

segs24 = [
    (-3 * np.pi, -2 * np.pi, 0.0),
    (-2 * np.pi, -np.pi, np.pi),
    (-np.pi, np.pi, 0.0),
    (np.pi, 2 * np.pi, -np.pi),
    (2 * np.pi, 3 * np.pi, 0.0),
]
for a, b, val in segs24:
    ws = np.linspace(a + 0.015, b - 0.015, 150)
    ax_p1.plot(ws, np.full_like(ws, val), color="#1f618d", linewidth=2.5)
for z, v in [(-2 * np.pi, np.pi), (-np.pi, np.pi), (np.pi, -np.pi), (2 * np.pi, -np.pi)]:
    ax_p1.plot([z, z], [0, v], ":", color="#1f618d", linewidth=1.2)
style_ax(ax_p1)
ax_p1.set_title(r"(b) Fase $\angle X(j\omega)$ (0 onde $X>0$; $\pm\pi$ onde $X<0$)")
ax_p1.set_ylabel("Fase (rad)")
ax_p1.set_xlabel(r"$\omega$ (rad/s)")
t24 = [-3 * np.pi, -2 * np.pi, -np.pi, 0, np.pi, 2 * np.pi, 3 * np.pi]
for ax in (ax_m1, ax_p1):
    ax.set_xticks(t24)
    ax.set_xticklabels([r"$-3\pi$", r"$-2\pi$", r"$-\pi$", r"$0$", r"$\pi$", r"$2\pi$", r"$3\pi$"])
ax_p1.set_yticks([-np.pi, 0, np.pi])
ax_p1.set_yticklabels([r"$-\pi$", r"$0$", r"$+\pi$"])
ax_p1.set_ylim(-3.8, 3.8)

ks24 = np.arange(-6, 7)
ak24 = 0.5 * np.sinc(ks24 / 2.0)
k_cont = np.linspace(-6, 6, 1200)
env24 = 0.5 * np.abs(np.sinc(k_cont / 2.0))
ax_m2.plot(k_cont, env24, "--", color="#777777", linewidth=1.4, label=r"Envoltória $|X(jk\omega_0)|/T_0$")
m3, s3, _ = ax_m2.stem(ks24, np.abs(ak24), linefmt="#c0392b", markerfmt="o", basefmt=" ", label=r"Raias $|a_k|$")
plt.setp(s3, linewidth=2.2)
plt.setp(m3, markersize=6, color="#c0392b")
style_ax(ax_m2)
ax_m2.set_title(r"(c) Série $|a_k|$ ($T_0=4 \Rightarrow \omega_0=\pi/2$, Discreta)")
ax_m2.set_ylabel(r"$|a_k|$")
ax_m2.set_ylim(-0.05, 0.6)
ax_m2.set_yticks([0, 1 / (3 * np.pi), 1 / np.pi, 0.5])
ax_m2.set_yticklabels([r"$0$", r"$\frac{1}{3\pi}$", r"$\frac{1}{\pi}$", r"$\frac{1}{2}$"])
ax_m2.legend(loc="upper right", fontsize=8.8)

pha_ak = np.zeros_like(ks24, dtype=float)
pha_ak[ks24 == 3] = -np.pi
pha_ak[ks24 == -3] = np.pi
m4, s4, _ = ax_p2.stem(ks24, pha_ak, linefmt="#1f618d", markerfmt="o", basefmt=" ")
plt.setp(s4, linewidth=2.2)
plt.setp(m4, markersize=6, color="#1f618d")
style_ax(ax_p2)
ax_p2.set_title(r"(d) Fase $\angle a_k$ (salto em $k=\pm 3$, pois $a_{\pm 3}=-1/(3\pi)<0$)")
ax_p2.set_ylabel("Fase (rad)")
ax_p2.set_xlabel(r"Índice harmônico $k$ (amostrando em $\omega = k\frac{\pi}{2}$)")
for ax in (ax_m2, ax_p2):
    ax.set_xticks(ks24)
ax_p2.set_yticks([-np.pi, 0, np.pi])
ax_p2.set_yticklabels([r"$-\pi$", r"$0$", r"$+\pi$"])
ax_p2.set_ylim(-3.8, 3.8)
fig.savefig(out_dir / "q24_pulso_ctft_vs_ctfs.png", dpi=160)
plt.close(fig)

# ---------------- Q25: DTFT Moving Sum N=4 (Lista 3 Q2!) ----------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.8, 6.0), sharex=True, constrained_layout=True)
W = np.linspace(-2 * np.pi, 2 * np.pi, 4000)
R_W = np.where(np.isclose(np.sin(W / 2), 0, atol=1e-7), 4.0 * np.cos(2 * W) / np.cos(W / 2), np.sin(2 * W) / np.sin(W / 2))
mag25 = np.abs(R_W)
H25 = np.exp(-1.5j * W) * R_W
pha25 = np.angle(H25)

ax1.axvspan(-np.pi, np.pi, color="#fef9e7", alpha=0.85, label=r"Período principal $[-\pi, \pi]$")
ax1.plot(W, mag25, color="#c0392b", linewidth=2.4, label=r"$|H_1(e^{j\Omega})| = \left|\frac{\mathrm{sen}(2\Omega)}{\mathrm{sen}(\Omega/2)}\right|$")
zeros25 = [-1.5 * np.pi, -np.pi, -0.5 * np.pi, 0.5 * np.pi, np.pi, 1.5 * np.pi]
ax1.plot(zeros25, [0] * len(zeros25), "ko", markersize=5)
ax1.plot([-2 * np.pi, 0, 2 * np.pi], [4, 4, 4], "o", color="#900", markersize=6)
style_ax(ax1)
ax1.set_title(r"Q25 — DTFT de $h_1[n]=1$ ($0\leq n\leq 3$, $N=4$): Periódico em $2\pi$ + Fase Linear com Saltos de $\pi$")
ax1.set_ylabel(r"Magnitude $|H_1(e^{j\Omega})|$")
ax1.set_ylim(-0.3, 4.6)
ax1.set_yticks([0, 1, 2, 3, 4])
ax1.legend(loc="upper right", fontsize=9.5)

ax2.axvspan(-np.pi, np.pi, color="#fef9e7", alpha=0.85)
jumps = np.where(np.abs(np.diff(pha25)) > 2.2)[0] + 1
for seg_w, seg_p in zip(np.split(W, jumps), np.split(pha25, jumps)):
    ax2.plot(seg_w, seg_p, color="#1f618d", linewidth=2.4)
for idx in jumps:
    ax2.plot([W[idx], W[idx]], [pha25[idx - 1], pha25[idx]], ":", color="#1f618d", linewidth=1.3)
style_ax(ax2)
ax2.set_ylabel(r"Fase $\angle H_1(e^{j\Omega})$")
ax2.set_xlabel(r"Frequência discreta $\Omega$ (rad)")
t25 = [-2 * np.pi, -1.5 * np.pi, -np.pi, -0.5 * np.pi, 0, 0.5 * np.pi, np.pi, 1.5 * np.pi, 2 * np.pi]
ax2.set_xticks(t25)
ax2.set_xticklabels(
    [r"$-2\pi$", r"$-\frac{3\pi}{2}$", r"$-\pi$", r"$-\frac{\pi}{2}$", r"$0$", r"$\frac{\pi}{2}$", r"$\pi$", r"$\frac{3\pi}{2}$", r"$2\pi$"]
)
ax2.set_yticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
ax2.set_yticklabels([r"$-\pi$", r"$-\frac{\pi}{2}$", r"$0$", r"$\frac{\pi}{2}$", r"$\pi$"])
ax2.set_ylim(-3.6, 3.6)
ax2.annotate(
    r"Reta $-\frac{3}{2}\Omega$ (lóbulo central)",
    (-0.2, 0.3),
    xytext=(-148, -68),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->", color="#1f618d"),
    fontsize=9.5,
    color="#1f618d",
)
fig.savefig(out_dir / "q25_dtft_pg_n4.png", dpi=160)
plt.close(fig)

print("Generated all 5 plots successfully!")
