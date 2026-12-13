---
title: "Prova Final — 5 Simulados Fechados de Sinais e Sistemas (TEC 412)"
instituicao: "Universidade Estadual de Feira de Santana (UEFS) — DTEC"
disciplina: "TEC 412 - Sinais e Sistemas"
professor: "Prof. Dr. Edgar Silva Júnior"
tags:
  - sinais-e-sistemas
  - tec412
  - prova-final
  - simulados
  - multipla-escolha
status: em-pratica
---

# Prova Final (TEC 412) — 5 Simulados de Questões Fechadas

> [!info] Como usar este caderno de simulados no Obsidian
> Cada um dos **5 simulados** segue o formato exato do Prof. Dr. Edgar Silva Júnior na 2ª e 3ª Avaliações: **4 questões fechadas × 2,5 pts = 10,00**, com **5 alternativas (A–E)** e distratores baseados nos erros reais de prova, cobrindo **Unidades 1, 2 e 3**.
>
> - **Para simular a prova real sem spoiler:** use o PDF limpo `Simulados_Prova_Final_Caderno_de_Provas.pdf` (ou resolva daqui sem abrir as caixas recolhidas), cronometrando **1h30 a 2h00** por simulado.
> - **Conferência em 2 etapas:** abra primeiro `Conferir Apenas o Gabarito`, conte sua nota (`× 2,5 pts`) e só então abra `Ver Resolução Passo a Passo e Análise (A–E)`!
> - **Arquivos de apoio:** `Simulados_Prova_Final_Caderno_de_Provas.pdf` (sem gabarito) e `Simulados_Prova_Final_Gabarito_Comentado.pdf` (gabarito completo).

---

## Mapa dos 5 Simulados (Cobertura Completa do Semestre)

| Simulado | Perfil | Q1 (2,5 pts) | Q2 (2,5 pts) | Q3 (2,5 pts) | Q4 (2,5 pts) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [[#Simulado 1 — Espelho Direto das 3 Provas\|Simulado 1]] | Espelho das Provas 1–3 | **U1:** Energia de integral de impulsos | **U2:** Convolução discreta exponencial $\times$ degrau | **U3:** Pulso retangular CTFT vs. CTFS | **U3:** DTFT de filtro FIR atrasado (PG) |
| [[#Simulado 2 — Demonstrações & Passos Intermediários\|Simulado 2]] | Estilo Prova 3 (Q3–Q4) | **U1:** Periodicidade discreta | **U2:** Causalidade e estabilidade BIBO ($h[n]$) | **U3:** Série compacta sob reversão $\tilde{x}(-t)$ | **U3:** Demonstração da convolução na CTFT |
| [[#Simulado 3 — Foco U1 + Convolução Contínua\|Simulado 3]] | U1 pesada + U2/U3 | **U1:** Impulsos $\to u[Mn - n_0]$ | **U1:** Potência média e valor RMS | **U2:** Convolução contínua por intervalos | **U3:** Série de Fourier via Euler e MDC |
| [[#Simulado 4 — SLITs, Interconexões & Cosseno\|Simulado 4]] | Foco SLITs (U2 + U3) | **U1:** Propriedades de $y(t) = x(2t)$ | **U2:** Convolução discreta finita ($0 \le n \le 4$) | **U2:** Interconexão série-paralelo de SLITs | **U3:** EDO + entrada cosseno ($A$ e $t_0$) |
| [[#Simulado 5 — Simulado Final Boss (Mix Completo)\|Simulado 5]] | Revisão geral final | **U1:** Propriedades do acumulador discreto | **U2:** Convolução contínua (dois pulsos) | **U3:** DTFT (3 amostras) + saída periódica | **U2+U3:** Gráficos de magnitude e fase (FIR) |

---

# Guia Completo de Revisão Pré-Simulado — Unidades 1, 2 e 3 (Sem Spoiler!)

> [!tip] Como estudar esta seção antes dos 5 simulados
> Esta revisão funciona como uma **mini-apostila completa** cobrindo **100% dos assuntos, fórmulas, demonstrações e pegadinhas** que aparecem nos 5 simulados e nas 3 provas do semestre.
> - Todos os **exemplos resolvidos em câmera lenta** abaixo usam **números diferentes** dos simulados — assim você aprende o mecanismo completo **sem estragar a surpresa** na hora de resolver!
> - Ao terminar de ler, vá para o **Simulado 1** sem consulta.

---

## 1. Unidade 1 — Sinais, Energia/Potência/RMS, Periodicidade e Sistemas

### 1.1 Conceitos Fundamentais (Os Dois Eixos que Não Podem Ser Confundidos)
Para nunca trocar **contínuo/discreto** com **analógico/digital**, olhe separadamente para os dois eixos do gráfico:

| Classificação | Eixo que define | Explicação direta | Exemplos |
| :--- | :--- | :--- | :--- |
| **Tempo Contínuo $x(t)$ vs. Tempo Discreto $x[n]$** | **Eixo horizontal (tempo)** | **Contínuo:** definido para todo real $t \in \mathbb{R}$. **Discreto:** definido apenas em instantes isolados $n \in \mathbb{Z}$ (entre $n$ e $n+1$ o sinal não existe!). | Contínuo: tensão num circuito. Discreto: amostras $x[n] = x(nT_s)$, fechamento diário da bolsa. |
| **Analógico vs. Digital** | **Eixo vertical (amplitude)** | **Analógico:** amplitude assume **infinitos valores contínuos** num intervalo. **Digital:** amplitude restrita a um **conjunto finito/quantizado** de níveis (ex.: $2^B$ níveis em $B$ bits) e, na prática, também discreto no tempo. | Analógico: saída de microfone. Digital: arquivo WAV/MP3, bits em um barramento. |

*(Atenção: existe sinal de tempo discreto com amplitude analógica — por exemplo, logo após um circuito amostrador antes da quantização!)*

---

### 1.2 Impulso $\delta$, Degrau $u$, Energia Total ($E_\infty$) e Reescrita $u[Mn - n_0]$

#### Regra de ouro para ler impulsos e degraus deslocados
- O degrau $u(\text{arg})$ vale **$1$** quando $\text{arg} \ge 0$ e **$0$** quando $\text{arg} < 0$.
  - $u(t + 5) = 1 \iff t + 5 \ge 0 \iff t \ge -5$ *(liga em $t = -5$!)*.
  - $u(t - 2) = 1 \iff t - 2 \ge 0 \iff t \ge +2$ *(liga em $t = +2$!)*.
  - $u(-t + 4) = 1 \iff -t + 4 \ge 0 \iff t \le 4$ *(degrau invertido: vale $1$ à esquerda de $4$!)*.
- A integral acumulada de um impulso deslocado vira um degrau na mesma posição:
  $$\int_{-\infty}^{t} \delta(\tau - t_0)\,d\tau = u(t - t_0)$$
- A **energia total** de um sinal contínuo $y(t)$ é a integral do **módulo ao quadrado**:
  $$E_\infty = \int_{-\infty}^{+\infty} \lvert y(t)\rvert^2\,dt$$

> [!example] Exemplo Resolvido 1A — Integral de Impulsos e Energia $E_\infty$
> **Problema:** Seja $x(t) = 3\delta(t + 1) - 3\delta(t - 4)$. Calcule $E_\infty$ para $y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$.
> 1. **Integrar os impulsos:**
>    $$y(t) = 3u(t + 1) - 3u(t - 4) = \begin{cases} 3, & -1 \le t < 4 \\ 0, & \text{caso contrário} \end{cases}$$
>    *(O primeiro degrau sobe para $+3$ em $t = -1$; o segundo subtrai $3$ em $t = +4$, voltando para $0$.)*
> 2. **Calcular a energia** *(NUNCA esqueça de elevar a altura $3$ ao quadrado!)*:
>    $$E_\infty = \int_{-1}^{4} 3^2\,dt = \int_{-1}^{4} 9\,dt = 9\cdot\big(4 - (-1)\big) = 9\cdot 5 = \mathbf{45}$$
>    *(Armadilha clássica nas alternativas erradas: fazer $3\cdot 5 = 15$ esquecendo o quadrado!)*

> [!example] Exemplo Resolvido 1B — Reescrever Somatório de Impulsos como $u[Mn - n_0]$
> **Problema:** Escreva $x[n] = 1 - \sum_{k=2}^{\infty} \delta[n - 1 - k]$ na forma $x[n] = u[Mn - n_0]$.
> 1. **Onde o somatório vale $1$?** O impulso $\delta[n - 1 - k]$ só dispara quando $n - 1 - k = 0 \iff k = n - 1$. Como o somatório só inclui $k \ge 2$, ele dispara sempre que $n - 1 \ge 2 \iff \mathbf{n \ge 3}$.
> 2. **Subtrair de $1$:**
>    - Para $n \ge 3$: $x[n] = 1 - 1 = 0$.
>    - Para $n \le 2$: $x[n] = 1 - 0 = 1$.
> 3. **Transformar $n \le 2$ em $\text{arg} \ge 0$:**
>    $$n \le 2 \iff -n + 2 \ge 0 \implies x[n] = u[-n + 2]$$
> 4. **Comparar termo a termo com $u[Mn - n_0]$:**
>    - Coeficiente de $n$: **$M = -1$**.
>    - Termo constante: $-n_0 = +2 \implies$ **$n_0 = -2$** *(atenção ao sinal de menos na frente de $n_0$!)*.

---

### 1.3 Potência Média ($P_\infty$) e Valor RMS
O valor RMS (*Root Mean Square*) de um sinal periódico de período $T_0$ é a raiz quadrada da potência média em 1 período:
$$P_\infty = \frac{1}{T_0}\int_{0}^{T_0} \lvert x(t)\rvert^2\,dt \qquad\text{e}\qquad x_{\text{RMS}} = \sqrt{P_\infty}$$

- **Para uma senoide pura** $x(t) = A\sin(2\pi f_0 t + \phi)$ ou $A\cos(2\pi f_0 t + \phi)$ (usando $\sin^2\theta = \frac{1 - \cos 2\theta}{2}$, onde a integral do cosseno em múltiplos de períodos é $0$):
  $$P_\infty = \frac{A^2}{2} \qquad\text{e}\qquad x_{\text{RMS}} = \frac{A}{\sqrt{2}} \approx 0{,}707\,A \qquad (\text{independe de } f_0 \text{ e } \phi!)$$
- **Para soma de componente DC ($A_0$) + senoides de frequências DISTINTAS ($A_1, A_2, \dots$):**
  Como senoides de frequências diferentes são **ortogonais** no período comum (os produtos cruzados integram a $0$!), as **potências** se somam diretamente:
  $$P_\infty = A_0^2 + \frac{A_1^2}{2} + \frac{A_2^2}{2} + \dots \qquad\text{e}\qquad x_{\text{RMS}} = \sqrt{P_\infty}$$

> [!example] Exemplo Resolvido 1C — Potência Média e RMS de Soma Ortogonal
> **Problema:** Calcule $P_\infty$ e $x_{\text{RMS}}$ de $x(t) = 4 + 6\cos(5\pi t) + 2\sqrt{2}\sin(15\pi t)$.
> 1. Frequências presentes: $0$ (DC), $5\pi$ e $15\pi$ — todas distintas (ortogonais!).
> 2. Somar as potências individuais *(atenção: DC **não** divide por $2$; senoides **dividem** por $2$!)*:
>    $$P_\infty = 4^2 + \frac{6^2}{2} + \frac{(2\sqrt{2})^2}{2} = 16 + \frac{36}{2} + \frac{8}{2} = 16 + 18 + 4 = \mathbf{38}$$
> 3. Tirar a raiz só no final: **$x_{\text{RMS}} = \sqrt{38}$**.
>    *(Erros clássicos das alternativas erradas: dividir o $4^2$ por $2$; esquecer de dividir $6^2$ por $2$; ou somar $4 + \frac{6}{\sqrt{2}} + \frac{2\sqrt{2}}{\sqrt{2}}$ linearmente!)*

---

### 1.4 Periodicidade em Tempo Discreto
Um sinal discreto $x[n]$ é periódico se existir um **número inteiro positivo $N$** tal que $x[n + N] = x[n]$ para todo $n \in \mathbb{Z}$. O menor inteiro positivo $N$ é o **período fundamental $N_0$**.

- **Por que $\cos(5t)$ contínuo É periódico, mas $\cos(5n)$ discreto NÃO é?**
  Porque no tempo contínuo o período $T_0 = \frac{2\pi}{5}$ pode ser qualquer número real; mas no tempo discreto o período $N_0$ **precisa ser inteiro**!
- **Receita infalível de 3 passos para $\cos(\Omega_0 n)$ ou $\sin(\Omega_0 n)$:**
  1. Divida a frequência $\Omega_0$ por $2\pi$: calcule $\dfrac{\Omega_0}{2\pi}$.
  2. Se o $\pi$ **não** cancelar (número irracional) $\implies$ **NÃO é periódico!**
  3. Se o $\pi$ cancelar, reduza até a **fração irredutível** $\dfrac{m}{N_0}$ $\implies$ **É periódico**, e o período fundamental é exatamente o denominador **$N_0$**!

> [!example] Exemplo Resolvido 1D — 3 Testes Rápidos de Periodicidade Discreta
> - $x_a[n] = \cos\!\left(\dfrac{5\pi}{6}n\right)$: $\dfrac{5\pi/6}{2\pi} = \dfrac{5}{12}$ (irredutível!) $\implies$ **periódico**, **$N_0 = 12$** *(cuidado: $N = 6$ dá $\cos(5\pi) = -1 \ne \cos(0) = 1$!)*.
> - $x_b[n] = \cos(5n)$: $\dfrac{5}{2\pi}$ é **irracional** $\implies$ **NÃO é periódico**.
> - $x_c[n] = \displaystyle\sum_{k=-\infty}^{\infty}\big\{\delta[n - 5k] - \delta[n - 2 - 5k]\big\}$: trocando $n \to n + 5$ e $m = k - 1$, temos $x_c[n + 5] = x_c[n]$. Listando $n = 0,1,2,3,4$: $\{+1, 0, -1, 0, 0\}$ (não repete antes de $5$) $\implies$ **periódico**, **$N_0 = 5$**.

---

### 1.5 As 5 Propriedades de Sistemas (Passo a Passo + Os 3 Clássicos de Prova)

1. **Memória:** depende **só** do instante atual ($t$ ou $n$) $\to$ **sem memória**; depende de qualquer outro instante ($t-1$, $2t$, $\sum_{k \le n}$) $\to$ **com memória**.
2. **Causalidade:** a saída em $t$ (ou $n$) depende **apenas do presente e do passado** ($\le t$ ou $\le n$). Se precisar de qualquer instante futuro ($> t$ ou $> n$) $\to$ **não causal**. *(Todo sistema sem memória é causal!)*
3. **Linearidade:** para $x_3 = a x_1 + b x_2$, verifique se a saída dá $y_3 = a y_1 + b y_2$.
   - *Quebram linearidade:* constantes somadas ($x(t) + 2$), potências ($x^2(t)$), módulo ($\lvert x(t)\rvert$), $\cos(x(t))$.
   - *Mantêm linearidade:* multiplicar por função do tempo ($t\cdot x(t)$), escalar o tempo ($x(2t)$), derivar, integrar, somar!
4. **Invariância no Tempo (o teste de 2 linhas que nunca erra!):**
   - **Linha 1 ($y_1$):** substitua $x(\cdot)$ por $x(\cdot - t_0)$ (atrase a entrada).
   - **Linha 2 ($y(t - t_0)$):** pegue a fórmula de $y(t)$ e troque **todo $t$** por $(t - t_0)$.
   - Compare: se Linha 1 $=$ Linha 2 $\implies$ **invariante**; se forem diferentes $\implies$ **variante no tempo**!
5. **Estabilidade BIBO:** toda entrada limitada ($\lvert x\rvert \le M$) deve gerar saída limitada ($\lvert y\rvert \le M_y$). Para provar que é **instável**, basta testar **$x(t) = 1$** ou **$x[n] = u[n]$** e ver a saída explodir para $\infty$!

> [!example] Quadro dos 3 Sistemas Clássicos de Prova (Compare as 5 Propriedades!)
>
> | Sistema | Memória | Causal? | Linear? | Invariante no Tempo? | Estável BIBO? |
> | :--- | :---: | :---: | :---: | :---: | :---: |
> | $y(t) = t\cdot x(t)$ | Sem memória | **SIM** | **SIM** | **NÃO** ($t\,x(t-t_0) \ne (t-t_0)x(t-t_0)$) | **NÃO** ($x(t)=1 \to y(t)=t \to \infty$) |
> | $y(t) = x(3t)$ | Com memória | **NÃO** ($y(1)=x(3)$ usa futuro!) | **SIM** | **NÃO** ($x(3t-t_0) \ne x(3t-3t_0)$) | **SIM** ($\lvert x(3t)\rvert \le M$) |
> | $y[n] = \sum_{k=-\infty}^{n} x[k]$ | Com memória | **SIM** (só usa $k \le n$) | **SIM** | **SIM** (SLIT com $h[n]=u[n]$) | **NÃO** ($x[n]=u[n] \to y[n]=n+1 \to \infty$) |

---

## 2. Unidade 2 — Sistemas LIT no Domínio do Tempo (Convolução, $h$ e Interconexões)

### 2.1 Causalidade e Estabilidade BIBO Direto da Resposta ao Impulso $h$
Para um sistema **SLIT**, você não precisa testar entradas — tudo está escrito na resposta ao impulso $h[n]$ ou $h(t)$:
- **Causalidade:** $h[n] = 0$ para todo **$n < 0$** (ou $h(t) = 0$ para todo **$t < 0$**).
  - *Pegadinha fatal:* $h(t) = 0$ para $t > 0$ (ou seja, sinal só existe no passado $t \le 0$) é **anticausal**, ou seja, **NÃO causal**!
- **Estabilidade BIBO:**
  $$\sum_{n=-\infty}^{+\infty} \lvert h[n]\rvert < \infty \qquad\text{(discreto)} \qquad\qquad \int_{-\infty}^{+\infty} \lvert h(t)\rvert\,dt < \infty \qquad\text{(contínuo)}$$

> [!example] Exemplo Resolvido 2A — A Pegadinha da Exponencial à Esquerda!
> **Por que $h[n] = 4^n u[-n - 1]$ e $h(t) = e^{3t}u(-2 - t)$ SÃO ESTÁVEIS mesmo com base $4 > 1$ e expoente $+3t$?**
> - **No discreto ($h[n] = 4^n u[-n - 1]$):**
>   1. Suporte: $-n - 1 \ge 0 \iff \mathbf{n \le -1}$ (logo $h[n] \ne 0$ para $n < 0 \implies$ **NÃO causal**!).
>   2. Como $n$ é **negativo** ($-1, -2, -3, \dots$), faça $m = -n$ ($m = 1, 2, 3, \dots$): $4^n = 4^{-m} = (1/4)^m$ **decai**!
>   3. Pela PG infinita ($\sum_{m=1}^{\infty} r^m = \frac{r}{1 - r}$ para $\lvert r\rvert < 1$):
>      $$\sum_{n=-\infty}^{-1} 4^n = \sum_{m=1}^{\infty} \left(\frac{1}{4}\right)^m = \frac{1/4}{1 - 1/4} = \frac{1/4}{3/4} = \frac{1}{3} < \infty \implies \textbf{ESTÁVEL!}$$
>      *(Atenção: o termo $m = 0$ **não** entra porque $n \le -1$, não $n \le 0$!)*
> - **No contínuo ($h(t) = e^{3t}u(-2 - t)$):**
>   1. Suporte: $-2 - t \ge 0 \iff \mathbf{t \le -2}$ ($\implies$ **NÃO causal**!).
>   2. Integral: $\int_{-\infty}^{-2} e^{3t}\,dt = \left[\frac{e^{3t}}{3}\right]_{-\infty}^{-2} = \frac{e^{-6} - 0}{3} = \frac{e^{-6}}{3} < \infty \implies$ **ESTÁVEL!** *(Pois $e^{3(-\infty)} = 0$!)*

---

### 2.2 Convolução Discreta $y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k]$ (Os 2 Modelos de Prova)
Ferramenta obrigatória — **Fórmula da PG Finita começando em qualquer índice $k = a$ até $k = b$**:
$$\sum_{k=a}^{b} r^k = r^a\cdot\frac{1 - r^{M}}{1 - r} = \frac{r^{b+1} - r^a}{r - 1}, \qquad \text{onde } M = b - a + 1 \text{ (quantidade de termos!)}$$
*(Use $\frac{1 - r^M}{1 - r}$ quando $\lvert r\rvert < 1$, e $\frac{r^{b+1} - r^a}{r - 1}$ quando $r > 1$ — são a mesma fórmula multiplicada por $-1$ em cima e embaixo!)*

> [!example] Exemplo Resolvido 2B — Modelo 1: Exponencial $\times$ Degrau Deslocado (Estilo Prova 2 Q1)
> **Problema:** $x[n] = (1/3)^n u[n - 2]$ e $h[n] = u[n + 3]$. Calcule $y[n] = x[n] \ast h[n]$.
> 1. **Escrever a soma:** $y[n] = \sum_{k=-\infty}^{\infty} (1/3)^k\,u[k - 2]\,u[n - k + 3]$.
> 2. **Achar os limites de $k$ pelos degraus:**
>    - $k - 2 \ge 0 \implies \mathbf{k \ge 2}$
>    - $n - k + 3 \ge 0 \implies \mathbf{k \le n + 3}$
> 3. **Achar o suporte de $n$ (exigir limite inferior $\le$ limite superior):**
>    $$2 \le n + 3 \iff \mathbf{n \ge -1} \implies \text{fator } \mathbf{u[n + 1]}$$
> 4. **Somar a PG de $k = 2$ até $n + 3$:** primeiro termo $(1/3)^2 = \frac{1}{9}$, quantidade de termos $M = (n + 3) - 2 + 1 = \mathbf{n + 2}$, razão $r = \frac{1}{3}$:
>    $$y[n] = \frac{1}{9}\cdot\frac{1 - (1/3)^{n+2}}{1 - 1/3}\,u[n + 1] = \frac{1}{9}\cdot\frac{3}{2}\left(1 - \left(\frac{1}{3}\right)^{n+2}\right)u[n + 1] = \frac{1}{6}\left(1 - \left(\frac{1}{3}\right)^{n+2}\right)u[n + 1]$$
>    *(Conferência relâmpago no primeiro ponto $n = -1$: fórmula dá $\frac{1}{6}(1 - \frac{1}{3}) = \frac{1}{9}$; direto dá $x[2]h[-3] = (1/3)^2\cdot 1 = \frac{1}{9}$! Bateu!)*

> [!example] Exemplo Resolvido 2C — Modelo 2: Dois Sinais Finitos (Estilo Prova 2 Q2)
> **Problema:** $x[n] = 1$ em $0 \le n \le 3$ e $h[n] = a^n$ em $0 \le n \le 3$ ($a > 1$). Calcule $y[n]$.
> 1. **Comutatividade:** deixe $h[k] = a^k$ parado ($0 \le k \le 3$) e deslize $x[n - k]$ ($0 \le n - k \le 3 \iff n - 3 \le k \le n$).
> 2. **Suporte total:** soma dos extremos $\implies$ vai de $0 + 0 = 0$ até $3 + 3 = \mathbf{6}$ ($y[n] = 0$ para $n < 0$ ou $n > 6$).
> 3. **Os 2 trechos:**
>    - **Entrada ($0 \le n \le 3$):** $k$ vai de $0$ até $n$ $\implies \sum_{k=0}^{n} a^k = \dfrac{a^{n+1} - 1}{a - 1}$.
>    - **Saída ($3 < n \le 6$):** $k$ vai de $n - 3$ até $3$ $\implies \sum_{k=n-3}^{3} a^k = \dfrac{a^{3+1} - a^{n-3}}{a - 1} = \dfrac{a^4 - a^{n-3}}{a - 1}$.
> 4. **Macete matador de prova fechada (Teste das Bordas!):**
>    - Em $n = 0$: tem que dar $x[0]h[0] = 1$. Na fórmula: $\frac{a^1 - 1}{a - 1} = 1$!
>    - Em $n = 6$: tem que dar $x[3]h[3] = a^3$. Na fórmula: $\frac{a^4 - a^3}{a - 1} = \frac{a^3(a - 1)}{a - 1} = a^3$!

---

### 2.3 Convolução Contínua $y(t) = \int_{-\infty}^{+\infty} x(\tau)\,h(t - \tau)\,d\tau$
- **Regra do suporte:** convolução de $[a_1, b_1]$ com $[a_2, b_2]$ só existe entre **$a_1 + a_2$** e **$b_1 + b_2$**!
- **Macete da Comutatividade:** deixe sempre a função mais trabalhosa ($e^{-at}$ ou rampa $t$) **parada** e deslize o pulso retangular!
- **Macete de Prova Fechada (Continuidade Obrigatória!):** a convolução de sinais limitados contínuos por partes é **SEMPRE contínua**! Em toda fronteira entre dois intervalos, os dois lados têm que dar **o mesmo valor**, e nas bordas do suporte tem que dar **$0$**!

> [!example] Exemplo Resolvido 2D — Pulso $\times$ Exponencial Causal
> **Problema:** $x(t) = 1$ em $0 < t < 3$ ($0$ fora) e $h(t) = e^{-2t}u(t)$. Calcule $y(t) = x(t) \ast h(t)$.
> 1. **Condições:** $x(\tau) = 1 \implies 0 < \tau < 3$; $\;h(t - \tau) = e^{-2(t - \tau)} \implies t - \tau \ge 0 \iff \tau \le t$.
> 2. **Os 3 intervalos:**
>    - **$t \le 0$:** sem interseção $\implies y(t) = 0$.
>    - **$0 < t \le 3$:** integra de $\tau = 0$ até $t$:
>      $$y(t) = \int_{0}^{t} e^{-2(t-\tau)}\,d\tau = e^{-2t}\left[\frac{e^{2\tau}}{2}\right]_{0}^{t} = \frac{e^{-2t}(e^{2t} - 1)}{2} = \frac{1 - e^{-2t}}{2}$$
>    - **$t > 3$:** a exponencial passou toda a largura $[0, 3]$, integra de $\tau = 0$ até $3$:
>      $$y(t) = \int_{0}^{3} e^{-2(t-\tau)}\,d\tau = e^{-2t}\left[\frac{e^{2\tau}}{2}\right]_{0}^{3} = \frac{e^{-2t}(e^{6} - 1)}{2} = \frac{e^{-2(t-3)} - e^{-2t}}{2}$$
> 3. **Conferência de continuidade:** em $t = 3$, ambos os trechos dão $\frac{1 - e^{-6}}{2}$, e para $t \to \infty$ o sinal decai a $0$!

> [!example] Exemplo Resolvido 2E — Dois Pulsos de Larguras Diferentes ($\to$ Trapézio!)
> **Problema:** $x(t) = 3$ em $0 < t < T$ e $h(t) = 1$ em $0 < t < 2T$.
> - Suporte total: de $0$ até $T + 2T = \mathbf{3T}$.
> - **$0 < t \le T$ (subida):** $\int_{0}^{t} 3\,d\tau = \mathbf{3t}$.
> - **$T < t \le 2T$ (patamar constante):** o pulso menor está 100% dentro do maior $\implies \int_{0}^{T} 3\,d\tau = \mathbf{3T}$.
> - **$2T < t < 3T$ (descida):** o pulso sai, integrando de $t - 2T$ até $T \implies 3\big(T - (t - 2T)\big) = \mathbf{9T - 3t}$.
> - **Teste nas bordas:** em $t = 2T$: $9T - 6T = 3T$ (contínuo!); em $t = 3T$: $9T - 9T = 0$ (zerou!).

---

### 2.4 Interconexões Série-Paralelo de SLITs
- **Associação em Paralelo:** **soma** as respostas impulsivas ($h_p = h_2 + h_3$).
- **Associação em Série (Cascata):** **convolui** as respostas impulsivas ($h_{\text{eq}} = h_1 \ast h_p$), podendo usar a propriedade distributiva $h_1 \ast (h_2 + h_3) = h_1 \ast h_2 + h_1 \ast h_3$!
- **Identidades que salvam a conta:**
  $$x[n] \ast \delta[n - n_0] = x[n - n_0] \qquad\text{e}\qquad \big(\delta[n] - \delta[n - 1]\big) \ast u[n] = u[n] - u[n - 1] = \delta[n]$$

> [!example] Exemplo Resolvido 2F — Série + Paralelo com Cancelamento de Instabilidade
> **Problema:** $h_1[n] = \delta[n] - \delta[n - 1]$ em série com o paralelo de $h_2[n] = u[n]$ e $h_3[n] = 2\delta[n - 1]$.
> 1. Paralelo: $h_p[n] = u[n] + 2\delta[n - 1]$.
> 2. Série:
>    $$h_{\text{eq}}[n] = \big(\delta[n] - \delta[n - 1]\big) \ast \big(u[n] + 2\delta[n - 1]\big) = \underbrace{(u[n] - u[n - 1])}_{=\,\delta[n]} + \big(2\delta[n - 1] - 2\delta[n - 2]\big)$$
>    $$h_{\text{eq}}[n] = \delta[n] + 2\delta[n - 1] - 2\delta[n - 2]$$
> 3. **Conclusão:** embora $h_2[n] = u[n]$ sozinho fosse instável, o sistema equivalente é **finito (FIR)**, $h_{\text{eq}}[n] = 0$ para $n < 0$ e $\sum\lvert h_{\text{eq}}\rvert = 1 + 2 + 2 = 5 < \infty \implies$ **CAUSAL e ESTÁVEL BIBO**!

---

## 3. Unidade 3 — Séries de Fourier, Transformadas e Resposta em Frequência

### 3.1 Achar $\omega_0$ (MDC) e Coeficientes $a_k$ via Euler (Sem Integral!)
- **Frequência fundamental $\omega_0$:** coloque todas as frequências oscilatórias no mesmo denominador (constante DC **não** entra!) e faça $\omega_0 = \dfrac{\text{MDC}(\text{numeradores})}{\text{denominador comum}}\pi$.
- **Euler:** $\cos\theta = \dfrac{e^{j\theta} + e^{-j\theta}}{2}$, $\;\sin\theta = \dfrac{e^{j\theta} - e^{-j\theta}}{2j}$ *(lembre sempre: $\dfrac{1}{j} = -j$, logo no seno o coeficiente de $+k$ fica **negativo** e o de $-k$ fica **positivo**!)*.

> [!example] Exemplo Resolvido 3A — MDC + Euler
> **Problema:** $x(t) = 5 + 4\cos\!\left(\dfrac{2\pi}{5}t\right) + 8\sin\!\left(\dfrac{3\pi}{5}t\right)$.
> 1. $\text{MDC}(2, 3) = 1 \implies \omega_0 = \dfrac{\pi}{5}\text{ rad/s}$ (então $\frac{2\pi}{5} = 2\omega_0$ e $\frac{3\pi}{5} = 3\omega_0$).
> 2. Abrindo por Euler:
>    $$x(t) = 5 + 4\left(\frac{e^{j2\omega_0 t} + e^{-j2\omega_0 t}}{2}\right) + 8\left(\frac{e^{j3\omega_0 t} - e^{-j3\omega_0 t}}{2j}\right) = 5 + 2e^{j2\omega_0 t} + 2e^{-j2\omega_0 t} - 4j\,e^{j3\omega_0 t} + 4j\,e^{-j3\omega_0 t}$$
> 3. Coeficientes: $a_0 = 5$, $a_{\pm 2} = 2$, $a_3 = -4j$, $a_{-3} = +4j$ (demais $0$).

---

### 3.2 Série Compacta de Sinal Real & Transformações no Tempo (Estilo Prova 3 Q3)
Todo sinal periódico **real** $\tilde{x}(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$ obedece à **simetria conjugada $a_{-k} = a_k^*$** (isso depende **apenas** de o sinal ser **real** — **não** exige que o sinal seja par!). Escrevendo $a_k = \lvert a_k\rvert e^{j\theta_k}$, nasce a forma compacta:
$$\tilde{x}(t) = A_0 + \sum_{k=1}^{\infty} A_k\cos(k\omega_0 t + \theta_k), \qquad A_0 = a_0 \in \mathbb{R},\;\; A_k = 2\lvert a_k\rvert,\;\; \theta_k = \measuredangle a_k$$

Regra fundamental de módulo complexo: **$\lvert e^{j\alpha}\rvert = 1$ SEMPRE** (para qualquer $\alpha \in \mathbb{R}$)! Multiplicar um coeficiente por uma exponencial complexa pura **NUNCA altera o módulo**!

| Operação no Tempo | Novo Coeficiente $b_k$ | Como ficam $B_0, B_k, \phi_k$ | Conferência em 1 linha no cosseno |
| :--- | :--- | :--- | :--- |
| **Atraso** $\tilde{y}(t) = \tilde{x}(t - \tau)$ | $b_k = a_k\,e^{-jk\omega_0\tau}$ | $B_0 = A_0$, $B_k = A_k$, **$\phi_k = \theta_k - k\omega_0\tau$** | $\cos(k\omega_0(t-\tau)+\theta_k) = \cos(k\omega_0 t + \theta_k - k\omega_0\tau)$ |
| **Reversão** $\tilde{y}(t) = \tilde{x}(-t)$ | $b_k = a_{-k} = a_k^*$ | $B_0 = A_0$, $B_k = A_k$, **$\phi_k = -\theta_k$** | $\cos(-k\omega_0 t + \theta_k) = \cos(k\omega_0 t - \theta_k)$ |

**Atenção nas duas operações:** como o sinal transformado continua sendo **real**, a simetria conjugada $b_{-k} = b_k^{\ast}$ **continua válida**!

---

### 3.3 Pulso Retangular $\Pi(t/T)$ — CTFT vs. CTFS (Estilo Prova 3 Q2)
- **CTFT (1 pulso isolado de largura $T$):**
  $$X(j\omega) = \begin{cases} T, & \omega = 0 \\ \dfrac{2\sin(\omega T/2)}{\omega}, & \omega \ne 0 \end{cases} \qquad\text{(zeros em } \omega = \frac{2\pi m}{T},\;\; m \in \mathbb{Z}^*\text{)}$$
- **CTFS (pulso repetido com período $T_0 > T$, $\omega_0 = \frac{2\pi}{T_0}$):**
  $$a_0 = \frac{T}{T_0} \qquad\text{e}\qquad a_k = \frac{1}{T_0}X(jk\omega_0) = \frac{\sin(k\pi T/T_0)}{k\pi}$$
- **As 4 regras que o professor cobra nas alternativas fechadas:**
  1. **Envoltória:** $\frac{1}{T_0}\lvert X(j\omega)\rvert$ passa exatamente sobre as hastes $\lvert a_k\rvert$ avaliadas em $\omega = k\omega_0$.
  2. **Condição de nulo espectral:** $a_k = 0 \iff k\omega_0 = \dfrac{2\pi m}{T} \iff k\dfrac{T}{T_0} = m$ ($m \in \mathbb{Z}^*$).
  3. **Dualidade inversa ($T$ vs. $\omega$):** diminuir $T$ pela metade **dobra** a frequência do 1º zero ($\frac{2\pi}{T/2} = \frac{4\pi}{T}$ $\to$ espectro mais **largo**, mais energia em altas frequências!). Aumentar $T_0$ **diminui** o espaçamento $\omega_0 = \frac{2\pi}{T_0}$ entre as hastes (não muda os zeros em $\omega$!).
  4. **Fase de real puro:** como $X(j\omega)$ e $a_k$ são reais mas **trocam de sinal** nos lóbulos secundários, a fase é **$0$** onde o valor é positivo e **$\pm\pi\text{ rad}$** onde o valor é negativo!

> [!example] Exemplo Resolvido 3B — Pulso Retangular com $T_0 = 4\text{ s}$ e $T = 0{,}5\text{ s}$
> - $\omega_0 = \dfrac{2\pi}{4} = \dfrac{\pi}{2}\text{ rad/s}$; $\;a_0 = \dfrac{0{,}5}{4} = 0{,}125$.
> - $a_k = \dfrac{1}{4}X\!\left(jk\frac{\pi}{2}\right) = \dfrac{\sin(k\pi\cdot 0{,}5/4)}{k\pi} = \dfrac{\sin(k\pi/8)}{k\pi}$.
> - **1º nulo:** $\frac{k\pi}{8} = \pi \implies \mathbf{k = \pm 8}$.
> - **Fase em $k = 9$:** $\sin(9\pi/8) = \sin(202{,}5^\circ) < 0 \implies a_9 < 0 \implies \mathbf{\angle a_9 = \pm\pi\text{ rad}}$!

---

### 3.4 DTFT / Resposta em Frequência Discreta $H(e^{j\Omega})$ e Gráficos (Estilo Prova 3 Q1)
$$H(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} h[n]\,e^{-j\Omega n} \qquad (\text{sempre periódica em } \Omega \text{ com período } 2\pi!)$$

- **Caso 1 — Poucas amostras (3 a 5):** **NÃO use PG!** Abra termo a termo (lembre que para $n < 0$ o expoente $-j\Omega n$ fica **positivo**) e junte os pares simétricos!
  - *Exemplo rápido:* $h[-1] = 1, h[0] = 4, h[1] = 1 \implies H(e^{j\Omega}) = e^{j\Omega} + 4 + e^{-j\Omega} = 4 + 2\cos(\Omega)$.
- **Caso 2 — Pulso finito de $N$ amostras iguais ($a \le n \le b$, $N = b - a + 1$):**
  - Em $\Omega = 2\pi k$: volte ao somatório original $\implies H(e^{j0}) = \mathbf{N}$.
  - Para $\Omega \ne 2\pi k$: use a **PG geral** ($e^{-ja\Omega}\frac{1 - e^{-j\Omega N}}{1 - e^{-j\Omega}}$) + **metade do expoente** ($1 - e^{-j\theta} = e^{-j\theta/2}\cdot 2j\sin(\theta/2)$):
    $$H(e^{j\Omega}) = e^{-j\left(a + \frac{N-1}{2}\right)\Omega}\,\frac{\sin(\Omega N/2)}{\sin(\Omega/2)}$$
    *(Dica de ouro para conferir o expoente: a fase linear é sempre menos o **ponto médio** do intervalo $[a, b]$, ou seja, $-\frac{a + b}{2}\Omega$! Ex.: para $1 \le n \le 4$, ponto médio é $\frac{1+4}{2} = \frac{5}{2}$ e $N = 4 \implies e^{-j\frac{5}{2}\Omega}\frac{\sin(2\Omega)}{\sin(\Omega/2)}$!)*
- **Leitura dos gráficos de $H(e^{j\Omega})$ (para $0 \le n \le N - 1$):**
  - **Magnitude:** $\lvert H(e^{j\Omega})\rvert = \left\lvert\frac{\sin(\Omega N/2)}{\sin(\Omega/2)}\right\rvert \ge 0$ (nunca negativa!), pico **$N$** em $\Omega = 0, \pm 2\pi$, zeros em **$\Omega = \frac{2\pi m}{N}$** ($m$ não múltiplo de $N$), caráter **passa-baixas**.
  - **Fase:** inclinação constante **$-\dfrac{N - 1}{2}$** (atraso de $\frac{N-1}{2}$ amostras) no lóbulo principal, sofrendo **saltos verticais de $\pm\pi$** em cada zero!

---

### 3.5 EDO + Entrada Senoidal/Periódica e Demonstração da Convolução (Estilo Prova 3 Q4)

- **Achar $H(j\omega)$ pela EDO:** troque $\dfrac{d}{dt} \to j\omega$ (e $\frac{d^2}{dt^2} \to (j\omega)^2$) e isole $H(j\omega) = \frac{Y(j\omega)}{X(j\omega)}$.
- **Entrada cosseno em SLIT real:** $x(t) = \cos(\omega_0 t + \phi_0) \implies y(t) = A\,x(t - t_0)$ com:
  $$A = \lvert H(j\omega_0)\rvert \qquad\text{e}\qquad t_0 = -\frac{\measuredangle H(j\omega_0)}{\omega_0}$$
- **Entrada periódica (coeficientes $a_k$):** a saída tem coeficientes **$b_k = a_k\cdot H(jk\omega_0)$** (contínuo) ou **$b_k = a_k\cdot H(e^{jk\Omega_0})$** (discreto).

> [!example] Exemplo Resolvido 3C — EDO + Cosseno ($A$ e $t_0$ sem esquecer o $\div \omega_0$!)
> **Problema:** $\frac{dy}{dt} + 3y = 3x$, entrada $x(t) = \cos(3t)$. Ache $A$ e $t_0$ em $y(t) = A\,x(t - t_0)$.
> 1. $(j\omega + 3)H(j\omega) = 3 \implies H(j\omega) = \dfrac{3}{3 + j\omega}$.
> 2. Na frequência da entrada $\omega_0 = 3$: $H(j3) = \dfrac{3}{3 + 3j} = \dfrac{1}{1 + j} = \dfrac{1}{\sqrt{2}\,e^{j\pi/4}} = \dfrac{1}{\sqrt{2}}\,e^{-j\pi/4}$.
> 3. Ganho e atraso *(não esqueça de dividir por $\omega_0 = 3$!)*:
>    $$A = \frac{1}{\sqrt{2}} \qquad\text{e}\qquad t_0 = -\frac{-\pi/4}{3} = +\frac{\pi}{12}\text{ s}$$
>    *(Conferência: $y(t) = \frac{1}{\sqrt{2}}\cos(3t - \frac{\pi}{4}) = \frac{1}{\sqrt{2}}\cos\!\big(3(t - \frac{\pi}{12})\big)$!)*

- **Esqueleto de 5 passos da Demonstração da Convolução (DTFT e CTFT — lado a lado!):**
  - **Passo 1–3:** Definição da transformada $\to$ substituir convolução $\to$ inverter ordem e puxar $x[k]$ (ou $x(\tau)$) para fora.
  - **Passo 4 (O PASSO MAIS COBRADO EM PROVA FECHADA!):** fazer a troca **$m = n - k$** (DTFT) ou **$m = t - \tau$** (CTFT):
    - Isolar a variável antiga dá sinal de **MAIS**: **$n = m + k$** (ou **$t = m + \tau$**, $dt = dm$).
    - Os **limites continuam de $-\infty$ até $+\infty$** (nunca mudam para $-k$ ou $-\tau$!).
    - Expressão exata imediatamente antes de fatorar:
      $$\text{DTFT: } \sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m+k)}\right) \qquad\text{CTFT: } \int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(m)\,e^{-j\omega(m+\tau)}\,dm\right)d\tau$$
  - **Passo 5:** Quebrar $e^{-j\Omega(m+k)} = e^{-j\Omega m}e^{-j\Omega k}$ (ou $e^{-j\omega m}e^{-j\omega\tau}$) e separar em $X\cdot H$!

---

## 4. Estratégia Ninja para Prova Fechada (Elimine Erradas em 10 Segundos!)

> [!warning] 6 Testes Relâmpago Antes de Marcar o Gabarito
> 1. **Teste da borda na convolução discreta:** confira $y[n_{\text{ini}}]$ e $y[n_{\text{fim}}]$ (onde só sobra 1 produto $x\cdot h$!).
> 2. **Teste da continuidade na convolução contínua:** nas fronteiras entre trechos, os dois lados têm que empatar, e na borda final tem que dar **$0$**!
> 3. **Teste do $k = 0$ / $\Omega = 0$ / $\omega = 0$:** em $H(e^{j0}) = N$, $X(j0) = T$, $a_0 = T/T_0$ — já derruba fatores $1/N$, $T_0$ invertido ou $N+1$!
> 4. **Teste do sinal do atraso:** atrasar no tempo ($t - \tau$ ou causal em $n \ge 0$) gera sempre fase **negativa** ($-k\omega_0\tau$, $-j\Omega(N-1)/2$, $-\omega_0 t_0$).
> 5. **Teste do módulo unitário:** $\lvert e^{j\alpha}\rvert = 1$ sempre — qualquer alternativa dizendo que $e^{-jk\omega_0\tau}$ altera amplitudes é **falsa**!
> 6. **Teste do contraexemplo na estabilidade BIBO:** jogue $x(t) = 1$ ou $x[n] = u[n]$; se explodir para $\infty$, o sistema é **instável**!

---

# Simulado 1 — Espelho Direto das 3 Provas

- [ ] **S1 — Questão 1 (2,5 pts | Unidade 1 — Energia de Integral de Impulsos)**  
Considere o sinal contínuo no tempo $x(t) = 2\delta(t + 3) - 2\delta(t - 1)$. Definindo o sinal $y(t) = \displaystyle\int_{-\infty}^{t} x(\tau)\,d\tau$, determine a expressão de $y(t)$ e o valor de sua energia total $E_\infty = \displaystyle\int_{-\infty}^{+\infty} \lvert y(t)\rvert^2\,dt$.
- **A)** $y(t) = 2[u(t + 3) - u(t - 1)]$ e $E_\infty = 8$
- **B)** $y(t) = 2[u(t - 3) - u(t + 1)]$ e $E_\infty = 16$
- **C)** $y(t) = 2[u(t + 3) - u(t - 1)]$ e $E_\infty = 16$
- **D)** $y(t) = 2[u(t + 3) - u(t - 1)]$ e $E_\infty = 4$
- **E)** $y(t) = 2[u(t + 3) + u(t - 1)]$ e $E_\infty = \infty$

> [!success]- Conferir Apenas o Gabarito (S1-Q1)
> **Alternativa C** ($E_\infty = 16$).

> [!example]- Ver Resolução Passo a Passo e Análise (S1-Q1)
> 1. **Integrar os impulsos** ($\int_{-\infty}^t \delta(\tau - t_0)\,d\tau = u(t - t_0)$):
>    $$y(t) = 2u(t + 3) - 2u(t - 1) = \begin{cases} 2, & -3 \le t < 1 \\ 0, & \text{caso contrário} \end{cases}$$
> 2. **Calcular a energia total $E_\infty$** (atenção: elevar a amplitude $2$ ao quadrado $\implies 2^2 = 4$, largura $1 - (-3) = 4$):
>    $$E_\infty = \int_{-3}^{1} 2^2\,dt = \int_{-3}^{1} 4\,dt = 4\cdot\big(1 - (-3)\big) = 4\cdot 4 = \mathbf{16}$$
> - **A) Incorreta:** esqueceu de elevar a amplitude $2$ ao quadrado ($2\cdot 4 = 8$).
> - **B) Incorreta:** trocou os sinais dos deslocamentos nos degraus.
> - **C) Correta:** degraus exatos e $E_\infty = 16$.
> - **D) Incorreta:** calculou apenas a largura ($4$) ignorando a altura $2$.
> - **E) Incorreta:** somou os degraus em vez de subtrair.

---

- [ ] **S1 — Questão 2 (2,5 pts | Unidade 2 — Convolução Discreta Exponencial $\times$ Degrau)**  
Um SLIT discreto possui resposta ao impulso $h[n] = u[n + 1]$ e recebe a entrada $x[n] = \left(\dfrac{1}{2}\right)^n u[n - 3]$. Determine a expressão analítica completa de $y[n] = x[n] \ast h[n]$.
- **A)** $y[n] = \dfrac{1}{8}\left(1 - \left(\dfrac{1}{2}\right)^{n-1}\right)u[n - 2]$
- **B)** $y[n] = \dfrac{1}{4}\left(1 - \left(\dfrac{1}{2}\right)^{n-1}\right)u[n - 2]$
- **C)** $y[n] = \dfrac{1}{4}\left(1 - \left(\dfrac{1}{2}\right)^{n}\right)u[n - 3]$
- **D)** $y[n] = \dfrac{1}{4}\left(1 - \left(\dfrac{1}{2}\right)^{n+1}\right)u[n - 2]$
- **E)** $y[n] = \dfrac{1}{2}\left(1 - \left(\dfrac{1}{2}\right)^{n-1}\right)u[n - 3]$

> [!success]- Conferir Apenas o Gabarito (S1-Q2)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S1-Q2)
> 1. **Limites da soma de convolução** $y[n] = \sum_k (1/2)^k u[k - 3] u[n - k + 1]$:
>    - $k - 3 \ge 0 \implies \mathbf{k \ge 3}$
>    - $n - k + 1 \ge 0 \implies \mathbf{k \le n + 1}$
>    - Sobreposição existe quando $3 \le n + 1 \iff \mathbf{n \ge 2}$ (degrau **$u[n - 2]$**).
> 2. **PG finita de $k = 3$ até $n + 1$:** primeiro termo $(1/2)^3 = \frac{1}{8}$, quantidade de termos $M = (n + 1) - 3 + 1 = \mathbf{n - 1}$, razão $r = \frac{1}{2}$:
>    $$y[n] = \frac{1}{8}\cdot\frac{1 - (1/2)^{n-1}}{1 - 1/2}\,u[n - 2] = \frac{1}{8}\cdot 2\left(1 - \left(\frac{1}{2}\right)^{n-1}\right)u[n - 2] = \frac{1}{4}\left(1 - \left(\frac{1}{2}\right)^{n-1}\right)u[n - 2]$$
> - **A) Incorreta:** esqueceu de dividir por $1 - \frac{1}{2} = \frac{1}{2}$ (que dobra $\frac{1}{8}$ para $\frac{1}{4}$).
> - **B) Correta:** todos os fatores e suporte exatos (teste em $n = 2$: $y[2] = \frac{1}{4}(1 - \frac{1}{2}) = \frac{1}{8} = x[3]h[-1]$!).
> - **C) e E) Incorretas:** erram o suporte ($u[n - 3]$) e/ou expoente/coeficiente.
> - **D) Incorreta:** conta $n + 1$ termos em vez de $n - 1$.

---

- [ ] **S1 — Questão 3 (2,5 pts | Unidade 3 — Pulso Retangular CTFT vs. CTFS)**  
Um pulso retangular contínuo $x(t) = 1$ para $-T/2 \le t \le T/2$ ($0$ fora), com Transformada de Fourier $X(j\omega) = \dfrac{2\sin(\omega T/2)}{\omega}$, é tornado periódico com período $T_0 = 2\text{ s}$ e largura $T = 0{,}4\text{ s}$ (logo $\omega_0 = \pi\text{ rad/s}$). Sobre os coeficientes $a_k$ da Série Exponencial de Fourier desse sinal periódico, assinale a alternativa **correta**:
- **A)** $a_0 = 0{,}4$, $a_k = X(jk\pi)$ e o primeiro nulo espectral ocorre em $k = \pm 5$.
- **B)** $a_0 = 0{,}2$, $a_k = \dfrac{\sin(k\pi/5)}{k\pi}$ e todos os coeficientes $a_k$ não nulos possuem fase $\angle a_k = 0\text{ rad}$.
- **C)** $a_0 = 0{,}2$, $a_k = \dfrac{1}{2}X(jk\pi)$ e o primeiro nulo espectral ocorre em $k = \pm 2$.
- **D)** $a_0 = 0{,}2$, $a_k = \dfrac{1}{2}X(jk\pi) = \dfrac{\sin(k\pi/5)}{k\pi}$, o primeiro nulo ocorre em $k = \pm 5$ e o coeficiente $a_6$ possui fase $\pm\pi\text{ rad}$.
- **E)** Se reduzirmos $T$ para $0{,}2\text{ s}$ mantendo $T_0 = 2\text{ s}$, o primeiro nulo desloca-se para $k = \pm 2$ (espectro mais estreito).

> [!success]- Conferir Apenas o Gabarito (S1-Q3)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S1-Q3)
> 1. **Componente DC:** $a_0 = \dfrac{T}{T_0} = \dfrac{0{,}4}{2} = \mathbf{0{,}2}$.
> 2. **Relação com a CTFT:** $a_k = \dfrac{1}{T_0}X(jk\omega_0) = \dfrac{1}{2}\cdot\dfrac{2\sin(k\pi\cdot 0{,}4/2)}{k\pi} = \dfrac{\sin(0{,}2k\pi)}{k\pi} = \mathbf{\dfrac{\sin(k\pi/5)}{k\pi}}$.
> 3. **Primeiro nulo ($k > 0$):** $\dfrac{k\pi}{5} = \pi \implies \mathbf{k = \pm 5}$.
> 4. **Fase de $a_6$:** para $k = 6$, $\sin(6\pi/5) = \sin(216^\circ) < 0$, logo $a_6 < 0 \implies \mathbf{\angle a_6 = \pm\pi\text{ rad}}$.
> - **A) Incorreta:** esqueceu de dividir por $T_0 = 2$.
> - **B) Incorreta:** esquece que $a_k$ fica negativo em lóbulos secundários ($\angle a_k = \pm\pi$).
> - **C) Incorreta:** erra o primeiro nulo ($k = \pm 5$, não $\pm 2$).
> - **D) Correta:** todos os valores e a fase de $a_6$ estão exatos.
> - **E) Incorreta:** reduzir $T$ pela metade ($0{,}2\text{ s}$) **dobra** o índice do primeiro nulo para $k = \pm 10$ (espectro mais largo!).

---

- [ ] **S1 — Questão 4 (2,5 pts | Unidade 3 — DTFT de Filtro FIR Atrasado)**  
Um SLIT discreto possui resposta ao impulso $h[n] = u[n - 2] - u[n - 6]$ (vale $1$ para $2 \le n \le 5$ e $0$ fora). Para $\Omega \ne 2\pi k$ ($k \in \mathbb{Z}$), determine a expressão simplificada de $H(e^{j\Omega})$:
- **A)** $H(e^{j\Omega}) = e^{-j\frac{7}{2}\Omega}\,\dfrac{\sin(2\Omega)}{\sin(\Omega/2)}$
- **B)** $H(e^{j\Omega}) = e^{-j\frac{3}{2}\Omega}\,\dfrac{\sin(2\Omega)}{\sin(\Omega/2)}$
- **C)** $H(e^{j\Omega}) = e^{-j\frac{7}{2}\Omega}\,\dfrac{\sin(5\Omega/2)}{\sin(\Omega/2)}$
- **D)** $H(e^{j\Omega}) = e^{+j\frac{7}{2}\Omega}\,\dfrac{\sin(2\Omega)}{\sin(\Omega/2)}$
- **E)** $H(e^{j\Omega}) = e^{-j3\Omega}\,\dfrac{\sin(2\Omega)}{\sin(\Omega/2)}$

> [!success]- Conferir Apenas o Gabarito (S1-Q4)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S1-Q4)
> 1. **Aplicar a PG geral** ($a = 2$, $b = 5$, $N = 5 - 2 + 1 = 4$ termos, primeiro termo $e^{-j2\Omega}$):
>    $$H(e^{j\Omega}) = \sum_{n=2}^{5} (e^{-j\Omega})^n = e^{-j2\Omega}\cdot\frac{1 - e^{-j4\Omega}}{1 - e^{-j\Omega}}$$
> 2. **Macete da metade do expoente:**
>    $$H(e^{j\Omega}) = e^{-j2\Omega}\cdot\frac{e^{-j2\Omega}\cdot 2j\sin(2\Omega)}{e^{-j\Omega/2}\cdot 2j\sin(\Omega/2)} = e^{-j2\Omega}\cdot e^{-j\frac{3}{2}\Omega}\frac{\sin(2\Omega)}{\sin(\Omega/2)} = e^{-j\frac{7}{2}\Omega}\frac{\sin(2\Omega)}{\sin(\Omega/2)}$$
> - **A) Correta:** atraso médio de $\{2, 3, 4, 5\}$ é $\frac{2 + 5}{2} = \frac{7}{2}$ e $N = 4 \implies \sin(4\Omega/2) = \sin(2\Omega)$.
> - **B) Incorreta:** esqueceu o primeiro termo $e^{-j2\Omega}$ (calculou para $0 \le n \le 3$).
> - **C) Incorreta:** contou $N = 5$ termos em vez de $4$.
> - **D) Incorreta:** sinal errado na fase exponencial.
> - **E) Incorreta:** erro na soma dos expoentes ($-2 - \frac{3}{2} = -\frac{7}{2}$, não $-3$).

---

# Simulado 2 — Demonstrações & Passos Intermediários

- [ ] **S2 — Questão 1 (2,5 pts | Unidade 1 — Periodicidade em Tempo Discreto)**  
Analise a periodicidade dos três sinais discretos abaixo:
- **(I)** $x_1[n] = \cos\!\left(\dfrac{3\pi}{4}n\right)$
- **(II)** $x_2[n] = \cos(3n)$
- **(III)** $x_3[n] = \displaystyle\sum_{k=-\infty}^{+\infty} \big\{\delta[n - 6k] + 2\delta[n - 2 - 6k]\big\}$

Assinale a alternativa **correta**:
- **A)** Todos os três sinais são periódicos, com períodos $N_1 = 8$, $N_2 = 2\pi/3$ e $N_3 = 6$.
- **B)** Apenas (I) e (III) são periódicos, com períodos fundamentais $N_1 = 4$ e $N_3 = 6$.
- **C)** Apenas (III) é periódico, com período fundamental $N_3 = 6$.
- **D)** Apenas (I) e (III) são periódicos, com períodos fundamentais $N_1 = 8$ e $N_3 = 2$.
- **E)** Apenas (I) e (III) são periódicos, com períodos fundamentais $N_1 = 8$ e $N_3 = 6$.

> [!success]- Conferir Apenas o Gabarito (S2-Q1)
> **Alternativa E**.

> [!example]- Ver Resolução Passo a Passo e Análise (S2-Q1)
> - **(I)** Para $\cos(\Omega_0 n)$ ser periódico, $\dfrac{\Omega_0}{2\pi}$ precisa ser racional: $\dfrac{3\pi/4}{2\pi} = \dfrac{3}{8} = \dfrac{m}{N}$ (fração irredutível!) $\implies$ **periódico** com **$N_1 = 8$** (para $N = 4$, $\frac{3\pi}{4}\cdot 4 = 3\pi$, que não é múltiplo de $2\pi$!).
> - **(II)** $\dfrac{\Omega_0}{2\pi} = \dfrac{3}{2\pi}$, que é **irracional** $\implies$ **NÃO é periódico**! (Em tempo discreto, período $N$ tem que ser **inteiro**!)
> - **(III)** O bloco $\{1, 0, 2, 0, 0, 0\}$ repete a cada $6$ amostras ($x_3[n+6] = x_3[n]$ via $m = k - 1$) $\implies$ **periódico** com **$N_3 = 6$**.
> - **A) Incorreta:** $2\pi/3$ não é inteiro, logo $x_2[n]$ é aperiódico.
> - **B) Incorreta:** $N_1 = 8$, não $4$ ($\cos(3\pi) = -1 \ne \cos(0) = 1$).
> - **C) e D) Incorretas:** erram periodicidade de (I) ou o período de (III).
> - **E) Correta:** apenas (I) ($N_1 = 8$) e (III) ($N_3 = 6$) são periódicos.

---

- [ ] **S2 — Questão 2 (2,5 pts | Unidade 2 — Causalidade e Estabilidade BIBO em Tempo Discreto)**  
Considere o SLIT discreto com resposta ao impulso $h[n] = 3^n\,u[-n - 1]$. Assinale a alternativa **correta**:
- **A)** O sistema é não causal e instável, pois $h[n] \ne 0$ para $n \le -1$ e a base $3 > 1$ faz a soma divergir.
- **B)** O sistema é não causal e estável BIBO, pois $h[n] \ne 0$ para $n \le -1$ e $\displaystyle\sum_{n=-\infty}^{+\infty} \lvert h[n]\rvert = \dfrac{1}{2} < \infty$.
- **C)** O sistema é causal e estável BIBO, pois $h[n] = 0$ para todo $n \ge 0$ e $\displaystyle\sum_{n=-\infty}^{-1} 3^n = \dfrac{1}{2}$.
- **D)** O sistema é não causal e estável BIBO, com $\displaystyle\sum_{n=-\infty}^{+\infty} \lvert h[n]\rvert = \dfrac{3}{2} < \infty$.
- **E)** O sistema é causal e instável, pois $u[-n - 1]$ existe apenas para índices negativos.

> [!success]- Conferir Apenas o Gabarito (S2-Q2)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S2-Q2)
> 1. **Suporte:** $u[-n - 1] = 1 \iff -n - 1 \ge 0 \iff \mathbf{n \le -1}$. Como $h[n] \ne 0$ para $n < 0$, o sistema é **não causal**.
> 2. **Estabilidade BIBO** (troque $m = -n$, então $m$ vai de $1$ até $+\infty$, e $3^n = 3^{-m} = (1/3)^m$!):
>    $$\sum_{n=-\infty}^{+\infty} \lvert h[n]\rvert = \sum_{n=-\infty}^{-1} 3^n = \sum_{m=1}^{+\infty} \left(\frac{1}{3}\right)^m = \frac{1/3}{1 - 1/3} = \frac{1/3}{2/3} = \mathbf{\frac{1}{2}} < \infty$$
>    Logo, o sistema é **estável BIBO**!
> - **A) Incorreta:** cai na pegadinha da base $3 > 1$ sem perceber que $n$ é negativo ($3^{-1}, 3^{-2}, \dots$ decai!).
> - **B) Correta:** não causal e estável com soma exata $\frac{1}{2}$.
> - **C) e E) Incorretas:** confundem anticausal com causal.
> - **D) Incorreta:** inclui indevidamente o termo $n = 0$ ($1 + \frac{1}{2} = \frac{3}{2}$), mas $u[-0-1] = u[-1] = 0$!

---

- [ ] **S2 — Questão 3 (2,5 pts | Unidade 3 — Série Compacta sob Reversão Temporal)**  
Um sinal contínuo, periódico e real $\tilde{x}(t)$ com frequência fundamental $\omega_0$ possui Série Exponencial $\tilde{x}(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$ (com $a_{-k} = a_k^*$ e $a_k = \lvert a_k\rvert e^{j\theta_k}$) e forma trigonométrica compacta $\tilde{x}(t) = A_0 + \sum_{k=1}^{\infty} A_k\cos(k\omega_0 t + \theta_k)$. Considere o sinal revertido no tempo $\tilde{y}(t) = \tilde{x}(-t)$, com coeficientes exponenciais $b_k$ e forma compacta $\tilde{y}(t) = B_0 + \sum_{k=1}^{\infty} B_k\cos(k\omega_0 t + \phi_k)$. Assinale a alternativa **correta**:
- **A)** $b_k = -a_k$, logo $B_0 = -A_0$, $B_k = A_k$ e $\phi_k = \theta_k + \pi$.
- **B)** $b_k = a_k e^{-jk\omega_0}$, logo $B_0 = A_0$, $B_k = A_k$ e $\phi_k = \theta_k - k\omega_0$.
- **C)** A simetria conjugada $b_{-k} = b_k^*$ deixa de valer caso $\tilde{x}(t)$ não seja par.
- **D)** $b_k = a_{-k} = a_k^{\ast}$, mantendo $b_{-k} = b_k^{\ast}$ válida, com $B_0 = A_0$, $B_k = A_k$ e $\phi_k = -\theta_k$ para todo $k \ge 1$.
- **E)** $b_k = a_{-k}$, o que inverte o sinal das amplitudes ($B_k = -A_k$) e mantém a fase $\phi_k = \theta_k$.

> [!success]- Conferir Apenas o Gabarito (S2-Q3)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S2-Q3)
> 1. **Pela série exponencial:** $\tilde{y}(t) = \tilde{x}(-t) = \sum_{k=-\infty}^{\infty} a_k e^{-jk\omega_0 t}$. Fazendo $m = -k$: $\tilde{y}(t) = \sum_{m=-\infty}^{\infty} a_{-m} e^{+jm\omega_0 t} \implies \mathbf{b_k = a_{-k}}$. Como $\tilde{x}(t)$ é real, $a_{-k} = a_k^* = \lvert a_k\rvert e^{-j\theta_k}$!
> 2. Logo: $B_0 = b_0 = a_0 = A_0$, $B_k = 2\lvert b_k\rvert = 2\lvert a_k\rvert = A_k$ e $\phi_k = \measuredangle(a_k^*) = \mathbf{-\theta_k}$.
> 3. **Conferência em 1 linha nos cossenos:** $\cos(k\omega_0(-t) + \theta_k) = \cos(-(k\omega_0 t - \theta_k)) = \cos(k\omega_0 t - \theta_k)$ (pois $\cos(-\alpha) = \cos(\alpha)$)!
> - **A), B), C), E) Incorretas:** erram a relação $b_k = a_{-k} = a_k^*$, confundem reversão com deslocamento, ou esquecem que $B_k = 2\lvert b_k\rvert \ge 0$.
> - **D) Correta:** todos os resultados exatos.

---

- [ ] **S2 — Questão 4 (2,5 pts | Unidade 3 — Demonstração da Convolução na CTFT)**  
Na demonstração da propriedade da convolução para a Transformada de Fourier de Tempo Contínuo (CTFT), $y(t) = x(t) \ast h(t) \implies Y(j\omega) = X(j\omega)H(j\omega)$, parte-se de $Y(j\omega) = \int_{-\infty}^{\infty}\left(\int_{-\infty}^{\infty} x(\tau)h(t - \tau)\,d\tau\right)e^{-j\omega t}\,dt$. Invertendo a ordem das integrais (para sinais absolutamente integráveis) e realizando a mudança de variável $m = t - \tau$, qual é a expressão obtida **imediatamente antes** de fatorar o termo independente de $m$ para fora da integral interna?
- **A)** $Y(j\omega) = \displaystyle\int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(m - \tau)\,e^{-j\omega m}\,dm\right)d\tau$
- **B)** $Y(j\omega) = \displaystyle\int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(m)\,e^{-j\omega(m - \tau)}\,dm\right)d\tau$
- **C)** $Y(j\omega) = \displaystyle\int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(m)\,e^{-j\omega(m + \tau)}\,dm\right)d\tau$
- **D)** $Y(j\omega) = \displaystyle\int_{-\infty}^{\infty} x(\tau)\left(\int_{-\tau}^{\infty} h(m)\,e^{-j\omega(m + \tau)}\,dm\right)d\tau$
- **E)** $Y(j\omega) = \displaystyle\int_{-\infty}^{\infty} h(m)\left(\int_{-\infty}^{\infty} x(\tau)\,e^{-j\omega(m - \tau)}\,d\tau\right)dm$

> [!success]- Conferir Apenas o Gabarito (S2-Q4)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S2-Q4)
> 1. **Inverter a ordem e puxar $x(\tau)$:** $Y(j\omega) = \int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(t - \tau)\,e^{-j\omega t}\,dt\right)d\tau$.
> 2. **Mudança de variável $m = t - \tau$:** isolando $t$, temos **$t = m + \tau$** e **$dt = dm$**. Para $\tau$ fixo, quando $t \in (-\infty, +\infty)$, $m \in (-\infty, +\infty)$:
>    $$Y(j\omega) = \int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(m)\,e^{-j\omega(m + \tau)}\,dm\right)d\tau$$
> - **A) Incorreta:** não substituiu $t - \tau = m$ dentro de $h$.
> - **B) e E) Incorretas:** erram o sinal ao isolar $t$ ($m - \tau$ em vez de $m + \tau$).
> - **C) Correta:** limites $(-\infty, +\infty)$, $h(m)$ e expoente exato $e^{-j\omega(m + \tau)}$.
> - **D) Incorreta:** erra o limite inferior da integral interna ($-\tau$ em vez de $-\infty$).

---

# Simulado 3 — Foco U1 + Convolução Contínua

- [ ] **S3 — Questão 1 (2,5 pts | Unidade 1 — Soma de Impulsos $\to u[Mn - n_0]$)**  
Considere o sinal discreto $x[n] = 1 - \displaystyle\sum_{k=4}^{+\infty} \delta[n - 1 - k]$. Escrevendo $x[n]$ na forma $x[n] = u[Mn - n_0]$, determine os valores de $M$ e $n_0$:
- **A)** $M = -1$ e $n_0 = -4$
- **B)** $M = -1$ e $n_0 = +4$
- **C)** $M = +1$ e $n_0 = +4$
- **D)** $M = -1$ e $n_0 = -5$
- **E)** $M = +1$ e $n_0 = -5$

> [!success]- Conferir Apenas o Gabarito (S3-Q1)
> **Alternativa A** ($M = -1$ e $n_0 = -4$).

> [!example]- Ver Resolução Passo a Passo e Análise (S3-Q1)
> 1. **Avaliar o somatório:** $\delta[n - 1 - k] = 1 \iff k = n - 1$. Como $k \ge 4$, a soma vale $1$ quando $n - 1 \ge 4 \iff \mathbf{n \ge 5}$, e vale $0$ para $n \le 4$.
> 2. **Subtrair de $1$:** $x[n] = 1$ para $n \le 4$ e $x[n] = 0$ para $n \ge 5$.
> 3. **Reescrever como degrau invertido:** $n \le 4 \iff -n + 4 \ge 0$, logo $x[n] = u[-n + 4]$.
>    Comparando $-n + 4$ com $Mn - n_0$: **$M = -1$** e $-n_0 = +4 \implies \mathbf{n_0 = -4}$!
> - **A) Correta:** $u[(-1)n - (-4)] = u[-n + 4]$, vale $1$ para $n \le 4$.
> - **B) Incorreta:** pegadinha de sinal ($u[-n - 4]$ vale $1$ para $n \le -4$).
> - **C), D), E) Incorretas:** erram o sinal de $M$ ou o deslocamento da borda ($n = 4$ vs $n = 5$).

---

- [ ] **S3 — Questão 2 (2,5 pts | Unidade 1 — Potência Média e Valor RMS)**  
Considere o sinal contínuo periódico $x(t) = 3 + 4\cos(10\pi t) + 4\sin(30\pi t)$. Determine sua potência média $P_\infty$ e o seu valor RMS $x_{\text{RMS}}$:
- **A)** $P_\infty = 41$ e $x_{\text{RMS}} = \sqrt{41}$
- **B)** $P_\infty = 20{,}5$ e $x_{\text{RMS}} = \sqrt{20{,}5}$
- **C)** $P_\infty = 17$ e $x_{\text{RMS}} = \sqrt{17}$
- **D)** $P_\infty = 25$ e $x_{\text{RMS}} = 5$
- **E)** $P_\infty = 75{,}0$ e $x_{\text{RMS}} = 3 + 4\sqrt{2}$

> [!success]- Conferir Apenas o Gabarito (S3-Q2)
> **Alternativa D** ($P_\infty = 25$ e $x_{\text{RMS}} = 5$).

> [!example]- Ver Resolução Passo a Passo e Análise (S3-Q2)
> Como as frequências ($0$, $10\pi$ e $30\pi$) são distintas, os termos são **ortogonais** em um período ($T_0 = \frac{2\pi}{10\pi} = 0{,}2\text{ s}$) e as potências se somam (atenção: constante DC entra como $A_0^2$, e cada senoide entra como $\frac{A_k^2}{2}$!):
> $$P_\infty = 3^2 + \frac{4^2}{2} + \frac{4^2}{2} = 9 + 8 + 8 = \mathbf{25} \implies x_{\text{RMS}} = \sqrt{P_\infty} = \sqrt{25} = \mathbf{5}$$
> - **A) Incorreta:** esqueceu o divisor $2$ nas senoides ($9 + 16 + 16 = 41$).
> - **B) Incorreta:** dividiu o termo DC $3^2$ por $2$ indevidamente!
> - **C) Incorreta:** omitiu um dos termos senoidais ($9 + 8 = 17$).
> - **D) Correta:** $P_\infty = 25$ e $x_{\text{RMS}} = 5$.
> - **E) Incorreta:** somou valores RMS linearmente em vez de somar potências (quadrados).

---

- [ ] **S3 — Questão 3 (2,5 pts | Unidade 2 — Convolução Contínua Pulso $\times$ Exponencial)**  
Um SLIT contínuo tem resposta ao impulso $h(t) = e^{-t}u(t)$ e entrada $x(t) = 1$ para $0 < t < 2$ ($0$ fora). Determine $y(t) = x(t) \ast h(t)$ em todos os intervalos de $t$:
- **A)** $y(t) = \begin{cases} 0, & t \le 0 \\ 1 - e^{-t}, & 0 < t \le 2 \\ 1 - e^{-2}, & t > 2 \end{cases}$
- **B)** $y(t) = \begin{cases} 0, & t \le 0 \\ 1 - e^{-t}, & 0 < t \le 2 \\ e^{-(t-2)} - e^{-t}, & t > 2 \end{cases}$
- **C)** $y(t) = \begin{cases} 0, & t \le 0 \\ e^{-t} - 1, & 0 < t \le 2 \\ e^{-t} - e^{-(t-2)}, & t > 2 \end{cases}$
- **D)** $y(t) = \begin{cases} 0, & t \le 0 \\ 1 - e^{-t}, & 0 < t \le 2 \\ e^{-(t-2)}, & t > 2 \end{cases}$
- **E)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t > 2 \\ 1 - e^{-t}, & 0 < t \le 2 \end{cases}$

> [!success]- Conferir Apenas o Gabarito (S3-Q3)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S3-Q3)
> Montando $y(t) = \int_{-\infty}^{+\infty} x(\tau)h(t - \tau)\,d\tau$, exigimos $0 < \tau < 2$ e $t - \tau \ge 0 \iff \tau \le t$:
> - **$t \le 0$:** sem sobreposição $\implies y(t) = 0$.
> - **$0 < t \le 2$:** $\int_{0}^{t} e^{-(t-\tau)}\,d\tau = e^{-t}\big[e^{\tau}\big]_{0}^{t} = e^{-t}(e^t - 1) = \mathbf{1 - e^{-t}}$.
> - **$t > 2$:** $\int_{0}^{2} e^{-(t-\tau)}\,d\tau = e^{-t}\big[e^{\tau}\big]_{0}^{2} = e^{-t}(e^2 - 1) = \mathbf{e^{-(t-2)} - e^{-t}}$.
> *(Conferência em $t = 2$: $e^0 - e^{-2} = 1 - e^{-2}$, contínua! Para $t \to \infty$, $y(t) \to 0$!)*
> - **A) Incorreta:** não decai para zero quando $t \to \infty$.
> - **B) Correta:** contínua em $t = 0$ e $t = 2$, positiva e decaindo a zero para $t > 2$.
> - **C) Incorreta:** sinal invertido (daria saída negativa para entrada e $h$ positivas!).
> - **D) e E) Incorretas:** descontínuas em $t = 2$!

---

- [ ] **S3 — Questão 4 (2,5 pts | Unidade 3 — Série de Fourier via Euler e MDC)**  
Para o sinal contínuo periódico $x(t) = 1 + 2\cos\!\left(\dfrac{3\pi}{2}t\right) + 6\sin\!\left(\dfrac{5\pi}{2}t\right)$, determine a frequência fundamental $\omega_0$ e todos os coeficientes não nulos $a_k$ da Série Exponencial de Fourier:
- **A)** $\omega_0 = \dfrac{\pi}{2}\text{ rad/s}$; $\;a_0 = 1$, $a_{\pm 3} = 1$, $a_5 = +3j$, $a_{-5} = -3j$
- **B)** $\omega_0 = \dfrac{15\pi}{2}\text{ rad/s}$; $\;a_0 = 1$, $a_{\pm 3} = 1$, $a_5 = -3j$, $a_{-5} = +3j$
- **C)** $\omega_0 = \dfrac{\pi}{2}\text{ rad/s}$; $\;a_0 = 1$, $a_{\pm 3} = 2$, $a_5 = -6j$, $a_{-5} = +6j$
- **D)** $\omega_0 = \pi\text{ rad/s}$; $\;a_0 = 1$, $a_{\pm 3} = 1$, $a_5 = -3j$, $a_{-5} = +3j$
- **E)** $\omega_0 = \dfrac{\pi}{2}\text{ rad/s}$; $\;a_0 = 1$, $a_{\pm 3} = 1$, $a_5 = -3j$, $a_{-5} = +3j$

> [!success]- Conferir Apenas o Gabarito (S3-Q4)
> **Alternativa E**.

> [!example]- Ver Resolução Passo a Passo e Análise (S3-Q4)
> 1. **MDC para $\omega_0$:** frequências $\frac{3\pi}{2}$ e $\frac{5\pi}{2}$ (constante $1$ não entra!). $\text{MDC}(3, 5) = 1 \implies \omega_0 = \dfrac{\pi}{2}\text{ rad/s}$. Logo $\frac{3\pi}{2} = 3\omega_0$ e $\frac{5\pi}{2} = 5\omega_0$.
> 2. **Euler:**
>    $$x(t) = 1 + 2\left(\frac{e^{j3\omega_0 t} + e^{-j3\omega_0 t}}{2}\right) + 6\left(\frac{e^{j5\omega_0 t} - e^{-j5\omega_0 t}}{2j}\right) = 1 + e^{j3\omega_0 t} + e^{-j3\omega_0 t} - 3j\,e^{j5\omega_0 t} + 3j\,e^{-j5\omega_0 t}$$
>    *(Lembrando: $\frac{6}{2j} = \frac{3}{j} = -3j$!)*
> - **A) Incorreta:** errou o sinal de $\frac{1}{j} = -j$ em $a_{\pm 5}$.
> - **B) Incorreta:** usou MMC em vez de MDC!
> - **C) Incorreta:** esqueceu o denominador $2$ das fórmulas de Euler.
> - **D) Incorreta:** $\omega_0 = \pi$ não divide $\frac{3\pi}{2}$ de forma inteira!
> - **E) Correta:** todos os coeficientes e $\omega_0$ exatos.

---

# Simulado 4 — SLITs, Interconexões & Cosseno

- [ ] **S4 — Questão 1 (2,5 pts | Unidade 1 — Propriedades de $y(t) = x(2t)$)**  
Considere o sistema contínuo de compressão temporal definido por $y(t) = x(2t)$. Assinale a alternativa que classifica **corretamente** suas propriedades:
- **A)** Linear, invariante no tempo, causal e estável BIBO.
- **B)** Linear, variante no tempo, causal e estável BIBO.
- **C)** Linear, variante no tempo, não causal e estável BIBO.
- **D)** Não linear, variante no tempo, não causal e estável BIBO.
- **E)** Linear, variante no tempo, não causal e instável BIBO.

> [!success]- Conferir Apenas o Gabarito (S4-Q1)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S4-Q1)
> - **Linearidade (SIM):** $a x_1(2t) + b x_2(2t) = a y_1(t) + b y_2(t)$.
> - **Invariância no tempo (NÃO):** para $x_1(t) = x(t - t_0)$, a saída é $y_1(t) = x_1(2t) = x(2t - t_0)$, mas a saída atrasada é $y(t - t_0) = x\big(2(t - t_0)\big) = x(2t - 2t_0) \ne y_1(t)$.
> - **Causalidade (NÃO):** para $t = 1$, $y(1) = x(2)$ depende de um instante **futuro** ($2 > 1$)!
> - **Estabilidade BIBO (SIM):** se $\lvert x(t)\rvert \le M$ para todo $t$, então $\lvert y(t)\rvert = \lvert x(2t)\rvert \le M$ para todo $t$.
> - **A), B), D), E) Incorretas:** falham em pelo menos uma das 4 propriedades. **C) Correta!**

---

- [ ] **S4 — Questão 2 (2,5 pts | Unidade 2 — Convolução Discreta Finita)**  
Um SLIT discreto possui entrada $x[n] = 1$ para $0 \le n \le 4$ ($0$ fora) e resposta ao impulso $h[n] = a^n$ para $0 \le n \le 4$ ($0$ fora), com $a > 1$. Determine $y[n] = x[n] \ast h[n]$ em todos os intervalos:
- **A)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 8 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 4 \\ \dfrac{a^5 - a^{n-4}}{a - 1}, & 4 < n \le 8 \end{cases}$
- **B)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 8 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 4 \\ \dfrac{a^5 - a^{n-5}}{a - 1}, & 4 < n \le 8 \end{cases}$
- **C)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 7 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 4 \\ \dfrac{a^4 - a^{n-4}}{a - 1}, & 4 < n \le 7 \end{cases}$
- **D)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 8 \\ \dfrac{a^n - 1}{a - 1}, & 0 \le n \le 4 \\ \dfrac{a^5 - a^{n-4}}{a - 1}, & 4 < n \le 8 \end{cases}$
- **E)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 8 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 4 \\ \dfrac{a^5 - a^{n-3}}{a - 1}, & 4 < n \le 8 \end{cases}$

> [!success]- Conferir Apenas o Gabarito (S4-Q2)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S4-Q2)
> Sobreposição de $0 \le k \le 4$ com $n - 4 \le k \le n$ (suporte total $0 \le n \le 8$):
> - $0 \le n \le 4$: $\sum_{k=0}^{n} a^k = \dfrac{a^{n+1} - 1}{a - 1}$.
> - $4 < n \le 8$: $\sum_{k=n-4}^{4} a^k = \dfrac{a^{4+1} - a^{n-4}}{a - 1} = \dfrac{a^5 - a^{n-4}}{a - 1}$.
> *(Teste na borda $n = 8$: $\frac{a^5 - a^4}{a - 1} = a^4 = h[4]x[4]$!)*
> - **A) Correta.** **B)** dá $a^3 + a^4$ em $n=8$; **C)** corta em $n=7$; **D)** zera em $n=0$; **E)** fica negativo em $n=8$.

---

- [ ] **S4 — Questão 3 (2,5 pts | Unidade 2 — Interconexão Série-Paralelo de SLITs)**  
Um sistema composto discreto é formado pela ligação em **série (cascata)** de $h_1[n] = \delta[n] - \delta[n - 1]$ com a associação em **paralelo** de $h_2[n] = u[n]$ e $h_3[n] = \delta[n - 2]$. Determine a resposta ao impulso equivalente $h_{\text{eq}}[n]$ e classifique o sistema composto quanto à causalidade e estabilidade BIBO:
- **A)** $h_{\text{eq}}[n] = u[n] + \delta[n - 2] - \delta[n - 3]$; causal e instável BIBO.
- **B)** $h_{\text{eq}}[n] = \delta[n] + \delta[n - 2] - \delta[n - 3]$; não causal e estável BIBO.
- **C)** $h_{\text{eq}}[n] = \delta[n] - \delta[n - 1] + u[n] + \delta[n - 2]$; causal e instável BIBO.
- **D)** $h_{\text{eq}}[n] = \delta[n] + \delta[n - 2] - \delta[n - 3]$; causal e estável BIBO.
- **E)** $h_{\text{eq}}[n] = \delta[n] - \delta[n - 2] + \delta[n - 3]$; causal e estável BIBO.

> [!success]- Conferir Apenas o Gabarito (S4-Q3)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S4-Q3)
> 1. **Paralelo (soma):** $h_p[n] = h_2[n] + h_3[n] = u[n] + \delta[n - 2]$.
> 2. **Série (convolução + propriedade distributiva):**
>    $$h_{\text{eq}}[n] = h_1[n] \ast h_p[n] = \big(\delta[n] - \delta[n - 1]\big) \ast \big(u[n] + \delta[n - 2]\big)$$
>    $$= \underbrace{\big(u[n] - u[n - 1]\big)}_{=\,\delta[n]} + \big(\delta[n - 2] - \delta[n - 3]\big) = \mathbf{\delta[n] + \delta[n - 2] - \delta[n - 3]}$$
> 3. **Propriedades:** $h_{\text{eq}}[n] = 0$ para $n < 0 \implies$ **causal**; e $\sum \lvert h_{\text{eq}}[n]\rvert = 1 + 1 + 1 = 3 < \infty \implies$ **estável BIBO**! *(O diferenciador cancelou a instabilidade do degrau $u[n]$!)*
> - **A) e C) Incorretas:** não simplificaram $u[n] - u[n-1] = \delta[n]$ (ou somaram em vez de convoluir na série).
> - **B) e E) Incorretas:** erram causalidade ou sinais dos impulsos. **D) Correta!**

---

- [ ] **S4 — Questão 4 (2,5 pts | Unidade 3 — EDO + Entrada Cosseno em SLIT Real)**  
Um SLIT contínuo causal é descrito pela equação diferencial $\dfrac{dy(t)}{dt} + 2y(t) = 2x(t)$. Aplicando a entrada $x(t) = \cos(2t)$, a saída assume a forma $y(t) = A\,x(t - t_0)$. Determine os valores de $A$ e $t_0$:
- **A)** $A = \dfrac{1}{\sqrt{2}}$ e $t_0 = \dfrac{\pi}{4}\text{ s}$
- **B)** $A = \dfrac{1}{\sqrt{2}}$ e $t_0 = \dfrac{\pi}{8}\text{ s}$
- **C)** $A = \sqrt{2}$ e $t_0 = \dfrac{\pi}{8}\text{ s}$
- **D)** $A = \dfrac{1}{\sqrt{2}}$ e $t_0 = -\dfrac{\pi}{8}\text{ s}$
- **E)** $A = \dfrac{1}{2}$ e $t_0 = \dfrac{\pi}{4}\text{ s}$

> [!success]- Conferir Apenas o Gabarito (S4-Q4)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S4-Q4)
> 1. **Achar $H(j\omega)$ pela autofunção** ($\frac{d}{dt} \to j\omega$): $(j\omega + 2)H(j\omega) = 2 \implies H(j\omega) = \dfrac{2}{2 + j\omega}$.
> 2. **Avaliar na frequência da entrada $\omega_0 = 2\text{ rad/s}$:**
>    $$H(j2) = \frac{2}{2 + 2j} = \frac{1}{1 + j} = \frac{1}{\sqrt{2}\,e^{+j\pi/4}} = \frac{1}{\sqrt{2}}\,e^{-j\pi/4}$$
> 3. **Obter $A$ e $t_0$** (lembre de dividir a fase por $\omega_0 = 2$!):
>    $$A = \lvert H(j2)\rvert = \frac{1}{\sqrt{2}}, \qquad t_0 = -\frac{\measuredangle H(j2)}{\omega_0} = -\frac{-\pi/4}{2} = \mathbf{+\frac{\pi}{8}\text{ s}}$$
>    *(Conferência: $y(t) = \frac{1}{\sqrt{2}}\cos(2t - \frac{\pi}{4}) = \frac{1}{\sqrt{2}}\cos\!\big(2(t - \frac{\pi}{8})\big)$!)*
> - **A) Incorreta:** esqueceu de dividir $-\pi/4$ por $\omega_0 = 2$!
> - **B) Correta.** **C)** inverteu $\sqrt{2}$; **D)** errou o sinal de $t_0$; **E)** errou módulo e atraso.

---

# Simulado 5 — Simulado Final Boss (Mix Completo)

- [ ] **S5 — Questão 1 (2,5 pts | Unidade 1 — Propriedades do Acumulador Discreto)**  
Considere o sistema acumulador discreto definido por $y[n] = \displaystyle\sum_{k=-\infty}^{n} x[k]$. Assinale a alternativa **correta** sobre suas propriedades:
- **A)** Sem memória, causal, linear, invariante no tempo e instável BIBO.
- **B)** Com memória, causal, linear, invariante no tempo e instável BIBO.
- **C)** Com memória, causal, linear, invariante no tempo e estável BIBO.
- **D)** Com memória, não causal, linear, invariante no tempo e instável BIBO.
- **E)** Com memória, causal, linear, variante no tempo e instável BIBO.

> [!success]- Conferir Apenas o Gabarito (S5-Q1)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S5-Q1)
> - **Memória:** depende de todos os instantes passados $k \le n$ $\implies$ **com memória**.
> - **Causalidade:** usa apenas $k \le n$ (passado e presente, nunca $k > n$) $\implies$ **causal**.
> - **Linearidade e Invariância no tempo:** o acumulador é o SLIT clássico com resposta ao impulso $h[n] = u[n]$ $\implies$ **linear e invariante no tempo**.
> - **Estabilidade BIBO:** para a entrada limitada $x[n] = u[n]$ ($\lvert x[n]\rvert \le 1$), a saída é $y[n] = (n + 1)u[n] \to \infty$ (e $\sum \lvert h[n]\rvert = \sum_{n=0}^{\infty} 1 = \infty$) $\implies$ **instável BIBO**.
> - **B) Correta!** Todas as demais falham em memória, causalidade, invariância ou estabilidade.

---

- [ ] **S5 — Questão 2 (2,5 pts | Unidade 2 — Convolução Contínua de Dois Pulsos)**  
Um SLIT contínuo possui entrada $x(t) = 2$ para $0 < t < T$ ($0$ fora) e resposta ao impulso $h(t) = 1$ para $0 < t < 3T$ ($0$ fora), com $T > 0$. Determine $y(t) = x(t) \ast h(t)$ em todos os intervalos:
- **A)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 4T \\ t, & 0 < t \le T \\ T, & T < t \le 3T \\ 4T - t, & 3T < t < 4T \end{cases}$
- **B)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 3T \\ 2t, & 0 < t \le T \\ 2T, & T < t \le 2T \\ 6T - 2t, & 2T < t < 3T \end{cases}$
- **C)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 4T \\ 2t, & 0 < t \le T \\ 2T, & T < t \le 3T \\ 6T - 2t, & 3T < t < 4T \end{cases}$
- **D)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 4T \\ 2t, & 0 < t \le T \\ 2Tt, & T < t \le 3T \\ 8T - 2t, & 3T < t < 4T \end{cases}$
- **E)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 4T \\ 2t, & 0 < t \le T \\ 2T, & T < t \le 3T \\ 8T - 2t, & 3T < t < 4T \end{cases}$

> [!success]- Conferir Apenas o Gabarito (S5-Q2)
> **Alternativa E**.

> [!example]- Ver Resolução Passo a Passo e Análise (S5-Q2)
> Sobreposição de $0 < \tau < T$ (altura $2$) com $t - 3T < \tau < t$ (altura $1$); suporte total $(0, T + 3T) = (0, 4T)$:
> - $0 < t \le T$: $\int_{0}^{t} 2\,d\tau = \mathbf{2t}$.
> - $T < t \le 3T$: $\int_{0}^{T} 2\,d\tau = \mathbf{2T}$ (patamar constante!).
> - $3T < t < 4T$: $\int_{t-3T}^{T} 2\,d\tau = 2\big(T - (t - 3T)\big) = 2(4T - t) = \mathbf{8T - 2t}$.
> *(Continuidade: em $t = 3T$, $8T - 6T = 2T$; em $t = 4T$, $8T - 8T = 0$!)*
> - **A)** esqueceu o fator $2$; **B)** errou o suporte ($3T$); **C)** não zera em $t = 4T$; **D)** errou o patamar central. **E) Correta!**

---

- [ ] **S5 — Questão 3 (2,5 pts | Unidade 3 — DTFT Poucas Amostras + Saída Periódica)**  
Um SLIT discreto possui resposta ao impulso $h[-1] = 1$, $h[0] = 2$, $h[1] = 1$ ($0$ fora). Quando aplicamos na entrada um sinal periódico $x[n]$ de período $N = 4$ com coeficientes da Série de Fourier Discreta $a_0 = 1$, $a_1 = a_3 = \dfrac{1}{2}$ e $a_2 = 1$, quais são $H(e^{j\Omega})$ e os coeficientes $b_k$ ($k = 0, 1, 2, 3$) da saída $y[n]$?
- **A)** $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$; $\;b_0 = 4$, $b_1 = 1$, $b_2 = 0$, $b_3 = 1$
- **B)** $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$; $\;b_0 = 4$, $b_1 = 2$, $b_2 = 0$, $b_3 = 2$
- **C)** $H(e^{j\Omega}) = 2 + 2j\sin(\Omega)$; $\;b_0 = 2$, $b_1 = 1 + j$, $b_2 = 2$, $b_3 = 1 - j$
- **D)** $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$; $\;b_0 = 4$, $b_1 = 1$, $b_2 = 4$, $b_3 = 1$
- **E)** $H(e^{j\Omega}) = 2 + \cos(\Omega)$; $\;b_0 = 3$, $b_1 = 1$, $b_2 = 1$, $b_3 = 1$

> [!success]- Conferir Apenas o Gabarito (S5-Q3)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S5-Q3)
> 1. **DTFT (3 amostras, sem PG!):** $H(e^{j\Omega}) = e^{+j\Omega} + 2 + e^{-j\Omega} = \mathbf{2 + 2\cos(\Omega)}$.
> 2. **Frequência fundamental da entrada:** $\Omega_0 = \dfrac{2\pi}{4} = \dfrac{\pi}{2}$.
> 3. **Saída ($b_k = a_k\cdot H(e^{jk\pi/2})$):**
>    - $k = 0$ ($\Omega = 0$): $H = 2 + 2(1) = 4 \implies b_0 = 1\cdot 4 = \mathbf{4}$.
>    - $k = 1$ ($\Omega = \frac{\pi}{2}$): $H = 2 + 2(0) = 2 \implies b_1 = \frac{1}{2}\cdot 2 = \mathbf{1}$.
>    - $k = 2$ ($\Omega = \pi$): $H = 2 + 2(-1) = 0 \implies b_2 = 1\cdot 0 = \mathbf{0}$ (o filtro apaga $\Omega = \pi$!).
>    - $k = 3$ ($\Omega = \frac{3\pi}{2}$): $H = 2 + 2(0) = 2 \implies b_3 = \frac{1}{2}\cdot 2 = \mathbf{1}$.
> - **A) Correta.** **B)** esqueceu de multiplicar $b_1, b_3$ por $a_1 = a_3 = \frac{1}{2}$; **C)** usou seno em vez de cosseno; **D)** errou $\cos(\pi) = -1$; **E)** esqueceu o $2$ de Euler.

---

- [ ] **S5 — Questão 4 (2,5 pts | Híbrida U2 + U3 — Gráficos de Magnitude e Fase de Filtro FIR)**  
Considere o filtro FIR discreto $h[n] = 1$ para $0 \le n \le 7$ ($N = 8$, $0$ fora), cuja resposta em frequência para $\Omega \ne 2\pi k$ é $H(e^{j\Omega}) = e^{-j\frac{7}{2}\Omega}\,\dfrac{\sin(4\Omega)}{\sin(\Omega/2)}$. Analisando os gráficos de magnitude $\lvert H(e^{j\Omega})\rvert$ e fase $\measuredangle H(e^{j\Omega})$ no intervalo fundamental $[-\pi, +\pi]$, assinale a alternativa **correta**:
- **A)** O espectro não é periódico em $\Omega$, possui pico de altura $8$ em $\Omega = 0$ e zeros apenas em $\Omega = \pm\dfrac{\pi}{4}$.
- **B)** A magnitude possui pico $8$ em $\Omega = 0$, zeros em $\Omega = \pm\dfrac{\pi}{4}, \pm\dfrac{\pi}{2}, \pm\dfrac{3\pi}{4}, \pm\pi$ e fase contínua e sem saltos dada por $-\dfrac{7}{2}\Omega$ em todo $[-\pi, +\pi]$.
- **C)** O espectro é periódico de período $2\pi$, tem pico $8$ em $\Omega = 0$, zera em $\Omega = \pm\dfrac{\pi}{4}, \pm\dfrac{\pi}{2}, \pm\dfrac{3\pi}{4}, \pm\pi$, e a fase possui inclinação $-\dfrac{7}{2}$ no lóbulo central $\left(-\dfrac{\pi}{4}, +\dfrac{\pi}{4}\right)$ com saltos de $\pm\pi$ nos cruzamentos por zero.
- **D)** O filtro tem caráter passa-altas (ganho máximo em $\Omega = \pm\pi$) e atraso de grupo constante igual a $4$ amostras.
- **E)** A magnitude assume valores negativos no intervalo $\left(\dfrac{\pi}{4}, \dfrac{\pi}{2}\right)$ e a fase é constante igual a $0$ em todo o lóbulo central.

> [!success]- Conferir Apenas o Gabarito (S5-Q4)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S5-Q4)
> 1. **Periodicidade e pico:** toda DTFT é periódica em $2\pi$; em $\Omega = 0$, $H(e^{j0}) = \sum_{n=0}^{7} 1 = N = \mathbf{8}$ (filtro passa-baixas!).
> 2. **Zeros em $[-\pi, \pi]$ ($\Omega \ne 0$):** $\sin(4\Omega) = 0 \iff 4\Omega = m\pi \iff \Omega = \dfrac{m\pi}{4} \implies \mathbf{\pm\dfrac{\pi}{4}, \pm\dfrac{\pi}{2}, \pm\dfrac{3\pi}{4}, \pm\pi}$.
> 3. **Fase:** a exponencial $e^{-j\frac{7}{2}\Omega}$ gera inclinação $-\dfrac{N-1}{2} = -\dfrac{7}{2}$ (atraso constante de $3{,}5$ amostras), e a fração real $\frac{\sin(4\Omega)}{\sin(\Omega/2)}$ troca de sinal em cada zero, gerando **saltos de $\pm\pi$**!
> - **A) Incorreta:** DTFT é sempre periódica em $2\pi$ e há zeros em todos os múltiplos de $\frac{\pi}{4}$.
> - **B) Incorreta:** esqueceu os saltos de $\pm\pi$ da fase quando $\frac{\sin(4\Omega)}{\sin(\Omega/2)}$ fica negativa.
> - **C) Correta:** todos os elementos de magnitude, zeros, periodicidade e fase estão exatos!
> - **D) Incorreta:** é passa-baixas (em $\Omega = \pm\pi$ zera!) e o atraso é $\frac{N-1}{2} = 3{,}5$, não $4$.
> - **E) Incorreta:** magnitude nunca é negativa ($\ge 0$ sempre) e a fase não é $0$ (tem reta $-\frac{7}{2}\Omega$).
