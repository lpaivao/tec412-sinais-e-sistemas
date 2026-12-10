---
title: "Unidade 3 — Resolução Completa da 3ª Lista de Exercícios (Agrupada por Blocos)"
disciplina: "TEC 412 - Sinais e Sistemas"
professor: "Prof. Dr. Edgar Silva Júnior"
unidade: 3
referencia: "3ª Lista de Exercícios (Q1–Q8, incluindo Q8 nova), Oppenheim & Willsky (2ª ed.) e 3ª Prova Antiga"
tags:
  - sinais-e-sistemas
  - tec412
  - unidade-3
  - fourier
  - lista-3
  - resolucao
  - prova-3
status: em-pratica
---

# 3ª Lista de Exercícios Completa — Prática & Resolução por Blocos (TEC 412)

> [!info] Como resolver a 3ª Lista inteira antes da prova (no modelo da Lista Fácil!)
> Todas as **8 questões oficiais da 3ª Lista** (incluindo os **4 exercícios do Oppenheim da Q5** e a **Questão 8 nova** acrescentada pelo professor!) estão organizadas abaixo **por blocos de técnica**, indo do mais mecânico até as demonstrações e gráficos mais pesados.
>
> - **Regra de ouro (sem spoiler!):** tente resolver cada questão no papel usando apenas a **Caixa de Ferramentas** do bloco.
>   1. Terminou? Abra primeiro **`Conferir Apenas o Gabarito Final`** (`-`).
>   2. Travou ou não bateu? Abra **`Ver Resolução Passo a Passo`** (`-`), escrita em câmera lenta sem pular conta.
> - Vá marcando os checkboxes (`- [ ]`) à medida que fechar cada questão **sem consulta**!
> - Materiais de apoio: [[Lista_Treino_Facil_Obsidian|Lista de Treino Mecânico (Q1–Q25)]] e [[Aula_Preparacao_Unidade3_Fourier_Obsidian|Guia Completo da Unidade 3]].

---

## Mapa Geral da 3ª Lista (Por Blocos)

| Bloco | Questões Oficiais da 3ª Lista | O que você treina | Peso / Alerta de Prova |
| :--- | :--- | :--- | :--- |
| [[#Bloco 1 — Achar Frequência Fundamental e Coeficientes via Euler (Sem Integral!)\|Bloco 1]] | **Q5 (Ex. 3.3)** | MDC para $\omega_0$ + abrir $\cos$/$\operatorname{sen}$ por Euler | Rápida e mecânica (aquecimento!) |
| [[#Bloco 2 — Converter Coeficientes em Soma de Cossenos\|Bloco 2]] | **Q5 (Ex. 3.1)** e **Q5 (Ex. 3.21)** | Forma polar + $A_k = 2\lvert a_k\rvert$ e $\phi_k = \measuredangle a_k$ | Clássica de série de Fourier |
| [[#Bloco 3 — Demonstrações Obrigatórias (Foco Máximo de Prova!)\|Bloco 3]] | **Q4** e **Q8 (NOVA!)** | Provar série real em cossenos + provar $Y = X\cdot H$ na DTFT | **Q4 = 4,5 pts na Prova Antiga** + **Q8 falada em sala!** |
| [[#Bloco 4 — Integrais Diretas de Série e Transformada de Fourier (Tempo Contínuo)\|Bloco 4]] | **Q5 (Ex. 3.4)** e **Q3** | Integral por partes (onda quadrada) + pulso $\Pi(t/T)$ (CTFT, CTFS, gráficos e conclusões) | **Q3 = 5,5 pts na Prova Antiga!** |
| [[#Bloco 5 — Resposta em Frequência Discreta (Poucas Amostras e PG + Gráficos)\|Bloco 5]] | **Q6 (Ex. 3.38)** e **Q2** | Somatório discreto (5 amostras) + PG finita + metade do expoente + gráficos | Filtro média móvel ($N$ genérico!) |
| [[#Bloco 6 — Sistema LIT Real com Entrada Cosseno (Ganho e Atraso)\|Bloco 6]] | **Q7 (Ex. 6.1)** | Propriedade de autofunção + $h(t)$ real $\implies A = \lvert H\rvert$ e $t_0 = -\measuredangle H/\omega_0$ | Demonstração curta e limpa |
| [[#Bloco Bônus — Questão 1 (Material de Sala de Aula)\|Bloco Bônus]] | **Q1** | Pares e propriedades clássicas de aula (CTFT, DTFT, Parseval) | Blindagem contra surpresas |

---

# Bloco 1 — Achar Frequência Fundamental e Coeficientes via Euler (Sem Integral!)

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 1)
> - **Frequência fundamental $\omega_0$ com várias frequências:** coloque todas no **mesmo denominador** e faça:
>   $$\omega_0 = \frac{\text{MDC}(\text{numeradores})}{\text{denominador comum}}\,\pi$$
>   *(Atenção: constante DC solta, como $+2$, tem frequência $0$ e **não entra** no MDC!)*
> - **Euler (abrir $\cos$ e $\operatorname{sen}$):**
>   $$\cos\theta = \frac{1}{2}e^{j\theta} + \frac{1}{2}e^{-j\theta} \qquad\text{e}\qquad \operatorname{sen}\theta = \frac{1}{2j}e^{j\theta} - \frac{1}{2j}e^{-j\theta} = \left(-\frac{j}{2}\right)e^{j\theta} + \left(+\frac{j}{2}\right)e^{-j\theta}$$
> - **Leitura dos coeficientes:** compare diretamente com $x(t) = \displaystyle\sum_{k=-\infty}^{+\infty} a_k\,e^{jk\omega_0 t}$ (o que multiplica $e^{jk\omega_0 t}$ é exatamente $a_k$!).

---

- [x] **Lista 3 — Questão 5 (Oppenheim Ex. 3.3)**  
Para o sinal periódico de tempo contínuo:
$$x(t) = 2 + \cos\!\left(\frac{2\pi}{3}t\right) + 4\operatorname{sen}\!\left(\frac{5\pi}{3}t\right)$$
determine a frequência fundamental $\omega_0$ e os coeficientes da Série de Fourier $a_k$ tais que $x(t) = \displaystyle\sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$.

> [!success]- Conferir Apenas o Gabarito Final (Q5 — Ex. 3.3)
> - $\omega_0 = \dfrac{\pi}{3}\text{ rad/s}$ (período $T_0 = 6\text{ s}$)
> - $a_0 = 2$
> - $a_2 = \dfrac{1}{2}$ e $a_{-2} = \dfrac{1}{2}$
> - $a_5 = \dfrac{2}{j} = -2j$ e $a_{-5} = -\dfrac{2}{j} = +2j$
> - $a_k = 0$ para todos os demais valores de $k$.

> [!example]- Ver Resolução Passo a Passo (Q5 — Ex. 3.3)
> 1. **Achar a frequência fundamental $\omega_0$:**
>    - O termo constante $2$ ($= 2\,e^{j0t}$) é a componente DC ($k = 0$) e **não entra no MDC**.
>    - As frequências presentes nos termos oscilatórios são $\dfrac{2\pi}{3}$ e $\dfrac{5\pi}{3}$ (já estão no mesmo denominador $3$!).
>    - Como $\text{MDC}(2, 5) = 1$:
>      $$\omega_0 = \frac{\text{MDC}(2, 5)}{3}\pi = \frac{\pi}{3}\text{ rad/s} \qquad \left(\text{logo } T_0 = \frac{2\pi}{\pi/3} = 6\text{ s}\right)$$
>    - Conferindo os múltiplos $k$:
>      - $\dfrac{2\pi}{3} = \mathbf{2}\cdot\dfrac{\pi}{3} = 2\omega_0 \implies k = \pm 2$
>      - $\dfrac{5\pi}{3} = \mathbf{5}\cdot\dfrac{\pi}{3} = 5\omega_0 \implies k = \pm 5$
> 2. **Abrir $\cos$ e $\operatorname{sen}$ usando Euler:**
>    - $\cos\!\left(\dfrac{2\pi}{3}t\right) = \dfrac{1}{2}e^{j2\omega_0 t} + \dfrac{1}{2}e^{-j2\omega_0 t}$
>    - $4\operatorname{sen}\!\left(\dfrac{5\pi}{3}t\right) = 4\left(\dfrac{1}{2j}e^{j5\omega_0 t} - \dfrac{1}{2j}e^{-j5\omega_0 t}\right) = \dfrac{2}{j}e^{j5\omega_0 t} - \dfrac{2}{j}e^{-j5\omega_0 t}$
>    - Lembrando que $\dfrac{1}{j} = -j$, temos $\dfrac{2}{j} = -2j$ e $-\dfrac{2}{j} = +2j$:
>      $$4\operatorname{sen}\!\left(\frac{5\pi}{3}t\right) = (-2j)\,e^{j5\omega_0 t} + (+2j)\,e^{-j5\omega_0 t}$$
> 3. **Montar $x(t)$ completo e comparar termo a termo com $\displaystyle\sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$:**
>    $$x(t) = \mathbf{2}\,e^{j0\omega_0 t} + \mathbf{\frac{1}{2}}\,e^{j2\omega_0 t} + \mathbf{\frac{1}{2}}\,e^{-j2\omega_0 t} + \mathbf{(-2j)}\,e^{j5\omega_0 t} + \mathbf{(+2j)}\,e^{-j5\omega_0 t}$$
>    Lendo quem multiplica cada exponencial:
>    - **$a_0 = 2$**
>    - **$a_2 = \dfrac{1}{2}$** e **$a_{-2} = \dfrac{1}{2}$**
>    - **$a_5 = -2j$** e **$a_{-5} = +2j$**
>    - **$a_k = 0$** para todos os demais $k$.
> 4. **Conferência rápida de sinal real ($a_{-k} = a_k^*$):** $a_{-2} = \frac{1}{2} = a_2^*$ e $a_{-5} = +2j = (-2j)^* = a_5^*$. Bateu 100%!

---

# Bloco 2 — Converter Coeficientes em Soma de Cossenos

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 2)
> - **Passo 0 — Achar $\omega_0$:** $\omega_0 = \dfrac{2\pi}{T}$.
> - **Tradução da notação do conjugado:** quando a questão diz $a_k = a_{-k}^* = z$, significa:
>   - $a_k = z$
>   - $a_{-k} = z^*$ (troca o sinal do $j$! Ex.: se $a_3 = +4j$, então $a_{-3} = -4j$!)
> - **Rosa dos Ventos (forma polar rápida $r\,e^{j\phi}$):**
>   $$+A = A\,e^{j0}, \qquad +Aj = A\,e^{+j\pi/2}, \qquad -A = A\,e^{\pm j\pi}, \qquad -Aj = A\,e^{-j\pi/2}$$
> - **Fórmula de ouro para sinal real ($a_{-k} = a_k^*$):** olhe só os $k \ge 1$ não nulos e aplique:
>   $$x(t) = a_0 + \sum_{k \ge 1} \underbrace{2\lvert a_k\rvert}_{A_k}\cos\!\big(\underbrace{k\omega_0}_{\omega_k}t + \underbrace{\measuredangle a_k}_{\phi_k}\big)$$
>   *(Nunca esqueça o fator **$2$** em $A_k = 2\lvert a_k\rvert$, porque os pares $+k$ e $-k$ se juntam!)*

---

- [x] **Lista 3 — Questão 5 (Oppenheim Ex. 3.1)**  
Um sinal periódico de tempo contínuo $x(t)$ tem valor real e período fundamental $T = 8$. Os coeficientes diferentes de zero da Série de Fourier de $x(t)$ são:
$$a_1 = a_{-1} = 2, \qquad a_3 = a_{-3}^* = 4j$$
Expresse $x(t)$ na forma $x(t) = \displaystyle\sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$.

> [!success]- Conferir Apenas o Gabarito Final (Q5 — Ex. 3.1)
> $$x(t) = 4\cos\!\left(\frac{\pi}{4}t\right) + 8\cos\!\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)$$
> *(Também válido como $4\cos\!\left(\frac{\pi}{4}t\right) - 8\operatorname{sen}\!\left(\frac{3\pi}{4}t\right)$, mas o enunciado pede na forma de cossenos!)*

> [!example]- Ver Resolução Passo a Passo (Q5 — Ex. 3.1)
> 1. **Frequência fundamental:**
>    $$\omega_0 = \frac{2\pi}{T} = \frac{2\pi}{8} = \frac{\pi}{4}\text{ rad/s}$$
> 2. **Traduzir todos os coeficientes não nulos** ($a_0 = 0$):
>    - Par $k = \pm 1$: $a_1 = 2$ e $a_{-1} = 2$ *(real positivo $\implies \lvert a_1\rvert = 2$, $\phi_1 = 0$)*.
>    - Par $k = \pm 3$: como $a_3 = a_{-3}^* = 4j$, temos $a_3 = +4j = 4\,e^{+j\pi/2}$ e $a_{-3} = (4j)^* = -4j = 4\,e^{-j\pi/2}$ (logo $\lvert a_3\rvert = 4$ e $\phi_3 = +\dfrac{\pi}{2}$).
> 3. **Aplicar $A_k = 2\lvert a_k\rvert$, $\omega_k = k\omega_0$, $\phi_k = \measuredangle a_k$** *(ou abrir diretamente na síntese e fechar por Euler)*:
>    - **Par $k = 1$:** $A_1 = 2\cdot 2 = 4$, $\;\omega_1 = 1\cdot\frac{\pi}{4} = \frac{\pi}{4}$, $\;\phi_1 = 0$:
>      $$2e^{j\frac{\pi}{4}t} + 2e^{-j\frac{\pi}{4}t} = 2\left(2\cos\!\left(\frac{\pi}{4}t\right)\right) = 4\cos\!\left(\frac{\pi}{4}t\right)$$
>    - **Par $k = 3$:** $A_3 = 2\cdot 4 = 8$, $\;\omega_3 = 3\cdot\frac{\pi}{4} = \frac{3\pi}{4}$, $\;\phi_3 = +\frac{\pi}{2}$:
>      $$4e^{j\pi/2}e^{j\frac{3\pi}{4}t} + 4e^{-j\pi/2}e^{-j\frac{3\pi}{4}t} = 4\left(e^{j\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)} + e^{-j\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)}\right) = 8\cos\!\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)$$
> 4. **Somar tudo (resposta final no formato pedido):**
>    $$x(t) = 4\cos\!\left(\frac{\pi}{4}t\right) + 8\cos\!\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)$$

---

- [ ] **Lista 3 — Questão 5 (Oppenheim Ex. 3.21)**  
Um sinal periódico de tempo contínuo $x(t)$ é real e tem período fundamental $T = 8$. Os coeficientes da Série de Fourier diferentes de zero para $x(t)$ são:
$$a_1 = a_{-1}^* = j, \qquad a_5 = a_{-5} = 2$$
Expresse $x(t)$ na forma $x(t) = \displaystyle\sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$.

> [!success]- Conferir Apenas o Gabarito Final (Q5 — Ex. 3.21)
> $$x(t) = 2\cos\!\left(\frac{\pi}{4}t + \frac{\pi}{2}\right) + 4\cos\!\left(\frac{5\pi}{4}t\right)$$

> [!example]- Ver Resolução Passo a Passo (Q5 — Ex. 3.21)
> 1. **Frequência fundamental:**
>    $$\omega_0 = \frac{2\pi}{T} = \frac{2\pi}{8} = \frac{\pi}{4}\text{ rad/s}$$
> 2. **Traduzir os coeficientes não nulos** ($a_0 = 0$):
>    - Par $k = \pm 1$: $a_1 = +j = 1\,e^{+j\pi/2}$ e $a_{-1} = j^* = -j = 1\,e^{-j\pi/2}$ (módulo $\lvert a_1\rvert = 1$, fase $\phi_1 = +\dfrac{\pi}{2}$).
>    - Par $k = \pm 5$: $a_5 = 2 = 2\,e^{j0}$ e $a_{-5} = 2 = 2\,e^{j0}$ *(módulo $\lvert a_5\rvert = 2$, fase $\phi_5 = 0$)*.
> 3. **Montar cada termo na forma $2\lvert a_k\rvert\cos(k\omega_0 t + \phi_k)$:**
>    - **Par $k = \pm 1$ (em câmera lenta — por que o $-\frac{\pi}{2}$ de $a_{-1}$ vira $+\frac{\pi}{2}$ no cosseno final!):**
>      A fase de $a_1$ é $+\frac{\pi}{2}$ e a fase de $a_{-1}$ **realmente é $-\frac{\pi}{2}$**! Mas $k = +1$ e $k = -1$ **se fundem num único cosseno** — ao colocar $-j$ em evidência no 2º termo, o sinal de menos sai para fora e deixa $+\frac{\pi}{2}$ igual ao 1º termo:
>      $$e^{+j\frac{\pi}{2}}e^{+j\frac{\pi}{4}t} + e^{-j\frac{\pi}{2}}e^{-j\frac{\pi}{4}t} = e^{+j\frac{\pi}{4}t + j\frac{\pi}{2}} + e^{-j\frac{\pi}{4}t - j\frac{\pi}{2}} = e^{+j\left(\frac{\pi}{4}t + \frac{\pi}{2}\right)} + e^{-j\left(\frac{\pi}{4}t + \frac{\pi}{2}\right)} = 2\cos\!\left(\frac{\pi}{4}t + \frac{\pi}{2}\right)$$
>      *(Por isso no atalho $2\lvert a_k\rvert\cos(k\omega_0 t + \phi_k)$ você usa sempre a fase $\phi_k$ do índice **positivo** $k = +1$: $A_1 = 2\cdot 1 = 2$, $\omega_1 = \frac{\pi}{4}$, $\phi_1 = +\frac{\pi}{2}$ — o $k = -1$ já está embutido no fator $2$!)*
>    - **Par $k = \pm 5$:** $A_5 = 2\cdot 2 = 4$, $\;\omega_5 = 5\cdot\frac{\pi}{4} = \frac{5\pi}{4}$, $\;\phi_5 = 0$:
>      $$2e^{j\frac{5\pi}{4}t} + 2e^{-j\frac{5\pi}{4}t} = 4\cos\!\left(\frac{5\pi}{4}t\right)$$
> 4. **Somar os dois termos:**
>    $$x(t) = 2\cos\!\left(\frac{\pi}{4}t + \frac{\pi}{2}\right) + 4\cos\!\left(\frac{5\pi}{4}t\right)$$

---

# Bloco 3 — Demonstrações Obrigatórias (Foco Máximo de Prova!)

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 3)
> Estas são as **2 demonstrações ("Mostre que...")** oficiais da 3ª Lista — memorize o **esqueleto de passos** de cada uma para reproduzir no papel sem travar!
> - **Esqueleto da Q4 (6 passos — valeu 4,5 pts na Prova Antiga!):**
>   1. Escrever a síntese $x(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$
>   2. Tomar o conjugado $x^*(t)$ (como $x(t)$ é real, $x^*(t) = x(t)$)
>   3. Trocar $m = -k$ e renomear $m \to k$ $\implies \boxed{a_{-k} = a_k^*}$ (e para $k=0$: $a_0 \in \mathbb{R}$)
>   4. Quebrar o somatório em $k = 0$ + pares $(+k, -k)$ para $k \ge 1$
>   5. Passar para polar $a_k = \lvert a_k\rvert e^{j\theta_k}$ e $a_{-k} = a_k^* = \lvert a_k\rvert e^{-j\theta_k}$
>   6. Juntar os expoentes e fechar por Euler em $2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$!
> - **Esqueleto da Q8 (5 passos — NOVA, falada em sala!):**
>   1. Definição DTFT: $Y(e^{j\Omega}) = \sum_n y[n]e^{-j\Omega n}$
>   2. Substituir convolução: $y[n] = \sum_k x[k]h[n-k]$
>   3. Trocar a ordem dos $\sum$ e puxar $x[k]$ para fora do $\sum_n$
>   4. Trocar $m = n - k$ ($n = m + k$, limites continuam $-\infty$ a $+\infty$)
>   5. Quebrar $e^{-j\Omega(m+k)} = e^{-j\Omega m}e^{-j\Omega k}$ e separar em $X(e^{j\Omega})\cdot H(e^{j\Omega})$!

---

- [ ] **Lista 3 — Questão 4 (Prova Antiga Q1 — 4,5 pontos!)**  
Mostre, usando Série de Fourier, que um sinal de tempo contínuo periódico e real pode ser representado como uma somatória ponderada e harmonicamente relacionada de cossenos e da componente DC.

> [!success]- Conferir Apenas a Fórmula Final a Chegar (Q4)
> $$x(t) = a_0 + \sum_{k=1}^{+\infty} A_k \cos(k\omega_0 t + \theta_k), \qquad \text{com } a_0 \in \mathbb{R},\;\; A_k = 2\lvert a_k\rvert \ge 0,\;\; \theta_k = \measuredangle a_k$$

> [!example]- Ver Resolução Passo a Passo Completa (Q4 — 6 Passos Sem Pular Nada!)
> 1. **Partir da equação de síntese da Série de Fourier** (para um sinal periódico contínuo $x(t)$ de período $T_0$ e frequência fundamental $\omega_0 = \frac{2\pi}{T_0}$):
>    $$x(t) = \sum_{k=-\infty}^{+\infty} a_k\,e^{jk\omega_0 t}$$
> 2. **Usar a hipótese de que $x(t)$ é REAL ($x(t) = x^*(t)$):**
>    Tirando o complexo conjugado de ambos os lados (trocando o sinal de todos os $j$):
>    $$x^*(t) = \sum_{k=-\infty}^{+\infty} a_k^*\,e^{-jk\omega_0 t}$$
> 3. **Provar a simetria conjugada $a_{-k} = a_k^*$ (troca de índice $m = -k$):**
>    - Fazemos a substituição **$m = -k$** (logo $k = -m$ e $-jk\omega_0 t = +jm\omega_0 t$).
>    - **Por que os limites continuam de $-\infty$ até $+\infty$?** Porque num somatório a ordem dos termos não altera a soma: quando $k$ percorre todos os inteiros, $m = -k$ percorre os **mesmos** inteiros em ordem reversa!
>    $$x^*(t) = \sum_{m=-\infty}^{+\infty} a_{-m}^*\,e^{+jm\omega_0 t}$$
>    - Como $m$ é uma **variável muda** de somatório (igual ao contador `i` de um laço `for`), podemos renomear $m \to k$ para comparar diretamente com $x(t)$:
>    $$x^*(t) = \sum_{k=-\infty}^{+\infty} a_{-k}^*\,e^{+jk\omega_0 t}$$
>    - Como $x(t) = x^*(t)$ e agora **ambos** os somatórios multiplicam a mesma exponencial positiva $e^{+jk\omega_0 t}$, igualamos os coeficientes de cada $k$:
>      $$\boxed{a_k = a_{-k}^* \iff a_{-k} = a_k^*}$$
>    - **Caso $k = 0$ (componente DC):** $a_0 = a_0^* \implies$ a parte imaginária de $a_0$ é nula, logo **$a_0 \in \mathbb{R}$** (componente DC real!).
> 4. **Separar o termo $k = 0$ e agrupar os pares simétricos $(+k, -k)$:**
>    $$x(t) = a_0 + \sum_{k=1}^{+\infty}\Big(a_k\,e^{jk\omega_0 t} + a_{-k}\,e^{-jk\omega_0 t}\Big)$$
>    Substituindo $a_{-k} = a_k^*$:
>    $$x(t) = a_0 + \sum_{k=1}^{+\infty}\Big(a_k\,e^{jk\omega_0 t} + a_k^*\,e^{-jk\omega_0 t}\Big)$$
> 5. **Escrever $a_k$ e $a_k^*$ na forma polar:**
>    Sendo $a_k = \lvert a_k\rvert e^{j\theta_k}$ (com $\theta_k = \measuredangle a_k$), seu conjugado tem o **mesmo módulo** e **ângulo oposto**: $a_k^* = \lvert a_k\rvert e^{-j\theta_k}$. Substituindo dentro do somatório:
>    $$a_k\,e^{jk\omega_0 t} + a_k^*\,e^{-jk\omega_0 t} = \lvert a_k\rvert e^{j\theta_k}e^{jk\omega_0 t} + \lvert a_k\rvert e^{-j\theta_k}e^{-jk\omega_0 t}$$
>    Colocando $\lvert a_k\rvert$ em evidência e somando os expoentes:
>    $$= \lvert a_k\rvert\Big(e^{+j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\Big)$$
> 6. **Fechar em cosseno usando Euler ($e^{j\alpha} + e^{-j\alpha} = 2\cos\alpha$):**
>    $$= \lvert a_k\rvert \cdot 2\cos(k\omega_0 t + \theta_k) = 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$$
>    Definindo o peso real $A_k = 2\lvert a_k\rvert \ge 0$, concluímos:
>    $$\boxed{x(t) = \underbrace{a_0}_{\text{componente DC real}} + \sum_{k=1}^{+\infty} \underbrace{A_k}_{\text{peso } 2\lvert a_k\rvert} \cos\!\big(\underbrace{k\omega_0}_{\text{harmônicas}} t + \theta_k\big)} \qquad \text{(C.Q.D.)}$$

---

- [ ] **Lista 3 — Questão 8 (NOVA — Acrescentada pelo Professor!)**  
Mostre que a resposta de um sistema dada pela convolução, $y[n] = x[n] \ast h[n]$, equivale ao produto das respectivas Transformadas de Fourier de Tempo Discreto (DTFT):
$$Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$$

> [!success]- Conferir Apenas o Esqueleto Final (Q8)
> 1. $Y(e^{j\Omega}) = \sum_n y[n]e^{-j\Omega n}$
> 2. $y[n] = \sum_k x[k]h[n-k]$
> 3. Inverter somatórios e puxar $x[k]$: $\sum_k x[k]\left(\sum_n h[n-k]e^{-j\Omega n}\right)$
> 4. Trocar $m = n - k$ ($n = m + k$, limites $-\infty$ a $+\infty$)
> 5. Quebrar $e^{-j\Omega(m+k)} = e^{-j\Omega m}e^{-j\Omega k}$ e separar em $X(e^{j\Omega})\cdot H(e^{j\Omega})$.

> [!example]- Ver Resolução Passo a Passo em Câmera Lenta (Q8 — 5 Passos + Bônus Contínuo!)
> 1. **Escrever a definição da DTFT da saída $y[n]$:**
>    $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} y[n]\,e^{-j\Omega n}$$
> 2. **Substituir $y[n]$ pela definição da soma de convolução** ($y[n] = x[n] \ast h[n] = \sum_{k=-\infty}^{+\infty} x[k]\,h[n-k]$):
>    $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty}\left(\sum_{k=-\infty}^{+\infty} x[k]\,h[n-k]\right)e^{-j\Omega n}$$
> 3. **Trocar a ordem dos somatórios e puxar $x[k]$ para fora do somatório em $n$:**
>    Como no somatório de dentro a única variável que muda é **$n$**, o termo $x[k]$ **não depende de $n$** (é constante para esse somatório!), então sai para fora:
>    $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{n=-\infty}^{+\infty} h[n-k]\,e^{-j\Omega n}\right)$$
> 4. **Fazer a troca de variável $m = n - k$ no somatório interno:**
>    - Definimos **$m = n - k$** para deixar $h[m]$ limpinho.
>    - Isolando $n$: **$n = m + k$**.
>    - **Limites:** com $k$ fixo, quando $n$ percorre todos os inteiros de $-\infty$ até $+\infty$, $m = n - k$ também percorre todos os inteiros de $-\infty$ até $+\infty$.
>    $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega(m+k)}\right)$$
> 5. **Quebrar a exponencial e separar os dois somatórios:**
>    Pela regra de potências ($e^{A+B} = e^A\cdot e^B$), temos $e^{-j\Omega(m+k)} = e^{-j\Omega m}\cdot e^{-j\Omega k}$. Como **$e^{-j\Omega k}$ não depende de $m$**, ele sai para fora do somatório em $m$ e se junta a $x[k]$:
>    $$Y(e^{j\Omega}) = \underbrace{\left(\sum_{k=-\infty}^{+\infty} x[k]\,e^{-j\Omega k}\right)}_{=\,X(e^{j\Omega})}\cdot\underbrace{\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega m}\right)}_{=\,H(e^{j\Omega})} = X(e^{j\Omega})\cdot H(e^{j\Omega}) \qquad \text{(C.Q.D.)}$$
>    *(A letra do contador — $n$, $k$ ou $m$ — é apenas variável muda de somatório; logo os dois parênteses são exatamente as definições de $X(e^{j\Omega})$ e $H(e^{j\Omega})$!)*
> - **Bônus de blindagem (se cair a versão Tempo Contínuo — CTFT):** $y(t) = x(t) \ast h(t) \implies Y(j\omega) = X(j\omega)\cdot H(j\omega)$ usa os **mesmos 5 passos**, trocando $\sum \to \int$, $n \to t$, $k \to \tau$, $m = t - \tau$ ($t = m + \tau$, $dt = dm$) e $\Omega \to \omega$!

---

# Bloco 4 — Integrais Diretas de Série e Transformada de Fourier (Tempo Contínuo)

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 4)
> - **CTFT (Transformada — sinal aperiódico, SEM $\frac{1}{T_0}$):** $X(j\omega) = \displaystyle\int_{-\infty}^{+\infty} x(t)\,e^{-j\omega t}\,dt$.
> - **CTFS (Série — sinal periódico, COM $\frac{1}{T_0}$):** $a_k = \dfrac{1}{T_0}\displaystyle\int_{T_0} x(t)\,e^{-jk\omega_0 t}\,dt$, onde $\omega_0 = \dfrac{2\pi}{T_0}$.
> - **Ponte mágica (conferência na prova!):** se $x_p(t)$ repete o pulso $x(t)$ a cada $T_0$ ($T_0 > T$), então $\boxed{a_k = \dfrac{1}{T_0}\,X(jk\omega_0)}$!
> - **Alarme do zero ($\omega = 0$ ou $k = 0$):** sempre que $\omega$ ou $k$ aparecer no denominador, calcule $\omega = 0$ / $k = 0$ **separado** na integral original ($e^{0} = 1$)!
> - **Voltas completas e meias-voltas (para $k$ inteiro):** $\boxed{e^{\pm j2k\pi} = 1}$ e $\boxed{e^{\pm jk\pi} = (-1)^k}$.

---

- [ ] **Lista 3 — Questão 5 (Oppenheim Ex. 3.4)**  
Use a equação de análise da Série de Fourier $a_k = \dfrac{1}{T}\displaystyle\int_T x(t)\,e^{-jk\omega_0 t}\,dt$ para calcular os coeficientes $a_k$ do sinal periódico de tempo contínuo com frequência fundamental $\omega_0 = \pi$:
$$x(t) = \begin{cases} 1{,}5, & 0 \le t < 1 \\ -1{,}5, & 1 \le t < 2 \end{cases}$$

> [!success]- Conferir Apenas o Gabarito Final (Q5 — Ex. 3.4)
> $$a_k = \frac{3\big(1 - (-1)^k\big)}{j2k\pi} = \begin{cases} 0, & k \text{ par (incluindo } a_0 = 0\text{)} \\[4pt] \dfrac{3}{jk\pi} = -\dfrac{3j}{k\pi}, & k \text{ ímpar} \end{cases}$$

> [!example]- Ver Resolução Passo a Passo em Câmera Lenta (Q5 — Ex. 3.4)
> 1. **Período fundamental:** como $\omega_0 = \pi$, temos $T = \dfrac{2\pi}{\omega_0} = \dfrac{2\pi}{\pi} = 2\text{ s}$ (confere com o intervalo $[0, 2)$!).
> 2. **Caso $k = 0$ ($a_0$ — valor médio):** sempre somamos os dois trechos ($[0, 1]$ com $+1{,}5$ e $[1, 2]$ com $-1{,}5$):
>    $$a_0 = \frac{1}{2}\left(\int_{0}^{1} 1{,}5\,dt + \int_{1}^{2} (-1{,}5)\,dt\right) = \frac{1}{2}\big(1{,}5(1 - 0) - 1{,}5(2 - 1)\big) = \frac{1}{2}(1{,}5 - 1{,}5) = 0$$
> 3. **Caso $k \ne 0$ — Montar a integral nos 2 trechos** *(note que $1{,}5 = \frac{3}{2}$, o que facilita as contas sem decimais!)*:
>    $$a_k = \frac{1}{2}\left(\int_{0}^{1} \frac{3}{2}\,e^{-jk\pi t}\,dt + \int_{1}^{2} \left(-\frac{3}{2}\right)e^{-jk\pi t}\,dt\right)$$
>    Puxando a constante $\frac{3}{2}$ para fora junto com $\frac{1}{2}$ ($\frac{1}{2}\cdot\frac{3}{2} = \frac{3}{4}$) e puxando o sinal $-$ da segunda integral:
>    $$a_k = \frac{3}{4}\left(\int_{0}^{1} e^{-jk\pi t}\,dt - \int_{1}^{2} e^{-jk\pi t}\,dt\right)$$
> 4. **Integrar com $\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$** (constante $c = -jk\pi$):
>    $$a_k = \frac{3}{4}\left(\left[\frac{e^{-jk\pi t}}{-jk\pi}\right]_{0}^{1} - \left[\frac{e^{-jk\pi t}}{-jk\pi}\right]_{1}^{2}\right)$$
> 5. **Puxar o denominador comum $-jk\pi$ para fora junto com o $4$** ($4\cdot(-jk\pi) = -j4k\pi$):
>    $$a_k = \frac{3}{-j4k\pi}\left(\Big[e^{-jk\pi t}\Big]_{0}^{1} - \Big[e^{-jk\pi t}\Big]_{1}^{2}\right)$$
> 6. **Substituir $(\text{limite superior}) - (\text{limite inferior})$ em cada colchete:**
>    - 1º colchete ($t = 1$ menos $t = 0$): $\left(e^{-jk\pi} - e^{0}\right) = \left(e^{-jk\pi} - 1\right)$.
>    - 2º colchete ($t = 2$ menos $t = 1$): $\left(e^{-j2k\pi} - e^{-jk\pi}\right)$.
>    $$a_k = \frac{3}{-j4k\pi}\Big[\left(e^{-jk\pi} - 1\right) - \left(e^{-j2k\pi} - e^{-jk\pi}\right)\Big]$$
> 7. **Avaliar na Rosa dos Ventos** ($e^{-j2k\pi} = 1$ e $e^{-jk\pi} = (-1)^k$) e distribuir o sinal de menos do 2º parêntese:
>    $$a_k = \frac{3}{-j4k\pi}\Big[\big((-1)^k - 1\big) - \big(1 - (-1)^k\big)\Big] = \frac{3}{-j4k\pi}\Big[(-1)^k - 1 - 1 + (-1)^k\Big] = \frac{3\cdot 2\big((-1)^k - 1\big)}{-j4k\pi}$$
> 8. **Simplificar $\frac{2}{4} = \frac{1}{2}$ e multiplicar em cima e embaixo por $-1$** *(tira o menos de baixo e inverte em cima)*:
>    $$a_k = \frac{3\big((-1)^k - 1\big)}{-j2k\pi} = \frac{3\big(1 - (-1)^k\big)}{j2k\pi}$$
> 9. **Separar $k$ par e $k$ ímpar:**
>    - **$k$ par:** $(-1)^k = +1 \implies 1 - 1 = 0 \implies \mathbf{a_k = 0}$ *(incluindo $a_0 = 0$)*.
>    - **$k$ ímpar:** $(-1)^k = -1 \implies 1 - (-1) = 2 \implies a_k = \dfrac{3\cdot 2}{j2k\pi} = \mathbf{\dfrac{3}{jk\pi} = -\dfrac{3j}{k\pi}}$ *(usando $\frac{1}{j} = -j$)*.

---

- [ ] **Lista 3 — Questão 3 (Prova Antiga Q2 — 5,5 pontos!)**  
Calcule a **Transformada de Fourier** e a **Série de Fourier** de tempo contínuo para o pulso retangular $\Pi(t/T)$ (que vale $1$ para $-\dfrac{T}{2} < t < +\dfrac{T}{2}$ e $0$ fora). Para o cálculo da Série de Fourier, imagine que este pulso é tornado periódico com período **$T_0 = 1\text{ s}$** onde **$T_0 > T$**. Construa os **gráficos de magnitude e fase** de ambos (da série e da transformada) e **conclua a respeito**.

> [!success]- Conferir Apenas o Gabarito Final (Q3 — Prova Q2)
> - **CTFT (pulso único):**
>   $$X(j\omega) = \begin{cases} T, & \omega = 0 \\[4pt] \dfrac{2\operatorname{sen}(\omega T/2)}{\omega} = T\dfrac{\operatorname{sen}(\omega T/2)}{\omega T/2}, & \omega \ne 0 \end{cases}$$
>   - **Zeros:** $\omega = \pm\dfrac{2\pi m}{T}$ ($m = 1, 2, 3, \dots$). **Pico em $\omega = 0$:** altura $T$.
>   - **Fase:** $0$ onde $X(j\omega) > 0$ (ex.: $\lvert\omega\rvert < \frac{2\pi}{T}$) e $\pm\pi$ onde $X(j\omega) < 0$ (alterna a cada zero!).
> - **CTFS (periódico com $T_0 = 1\text{ s} \implies \omega_0 = 2\pi\text{ rad/s}$):**
>   $$a_k = \begin{cases} \dfrac{T}{T_0} = T, & k = 0 \\[6pt] \dfrac{\operatorname{sen}(k\pi T/T_0)}{k\pi} = \dfrac{\operatorname{sen}(k\pi T)}{k\pi}, & k \ne 0 \end{cases}$$
>   - **Relação mágica:** $a_k = \dfrac{1}{T_0}X(jk\omega_0) = X(j2\pi k)$ *(como $T_0 = 1$, as hastes $a_k$ encostam exatamente na curva $X(j\omega)$ nos múltiplos de $2\pi$!)*.
> - **Gráficos e Conclusões:** ver gabarito gráfico abaixo e também no [[#Laboratório Vivo Desmos (Lista 3 — Q3 e Q2)|Laboratório Vivo Desmos]] no final!

> [!example]- Ver Resolução Passo a Passo Completa (Q3 — Prova Q2)
> ### PARTE A — Transformada de Fourier $X(j\omega)$ (Pulso Único)
> 1. **Definição da CTFT** (como $x(t) = 1$ só em $[-T/2, +T/2]$ e $0$ fora):
>    $$X(j\omega) = \int_{-\infty}^{+\infty} x(t)\,e^{-j\omega t}\,dt = \int_{-T/2}^{+T/2} 1\cdot e^{-j\omega t}\,dt$$
> 2. **Caso especial $\omega = 0$** *(obrigatório, pois no passo 3 dividimos por $-j\omega$!)*:
>    $$X(j0) = \int_{-T/2}^{+T/2} 1\,dt = \Big[\,t\,\Big]_{-T/2}^{+T/2} = \frac{T}{2} - \left(-\frac{T}{2}\right) = T$$
> 3. **Caso $\omega \ne 0$ (integrando com $\int e^{ct}\,dt = \frac{e^{ct}}{c}$, aqui $c = -j\omega$):**
>    $$X(j\omega) = \left[\frac{e^{-j\omega t}}{-j\omega}\right]_{-T/2}^{+T/2} = \frac{e^{-j\omega T/2} - e^{+j\omega T/2}}{-j\omega}$$
> 4. **Sumir com o sinal de menos do denominador** (multiplicando em cima e embaixo por $-1$ — inverte a subtração em cima para o formato de Euler!):
>    $$X(j\omega) = \frac{e^{+j\omega T/2} - e^{-j\omega T/2}}{j\omega}$$
> 5. **Aplicar Euler ($e^{+j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta$) e cortar $j$ com $j$:**
>    $$X(j\omega) = \frac{2j\operatorname{sen}(\omega T/2)}{j\omega} = \frac{2\operatorname{sen}(\omega T/2)}{\omega} = T\cdot\frac{\operatorname{sen}(\omega T/2)}{\omega T/2}$$
> 6. **Magnitude, Zeros e Fase de $X(j\omega)$:**
>    - **Magnitude:** $\lvert X(j\omega)\rvert = \left\lvert\dfrac{2\operatorname{sen}(\omega T/2)}{\omega}\right\rvert$ (pico $T$ em $\omega = 0$; rebater para cima todos os lóbulos negativos!).
>    - **Zeros ($\omega \ne 0$):** $\operatorname{sen}(\omega T/2) = 0 \iff \dfrac{\omega T}{2} = m\pi \iff \mathbf{\omega = \dfrac{2\pi m}{T}}$ ($m = \pm 1, \pm 2, \dots$).
>    - **Fase:** como $X(j\omega)$ é **real puro**, vale **$0$** onde $X(j\omega) > 0$ (no lóbulo central $-\frac{2\pi}{T} < \omega < +\frac{2\pi}{T}$, e alternando!) e **$\pm\pi$** onde $X(j\omega) < 0$ (salto de $\pi$ em cada zero!).
>
> ### PARTE B — Série de Fourier $a_k$ (Pulso Periódico com $T_0 = 1\text{ s}$, $T_0 > T$)
> 1. **Frequência fundamental:** $\omega_0 = \dfrac{2\pi}{T_0}$. Para $T_0 = 1\text{ s}$, temos **$\omega_0 = 2\pi\text{ rad/s}$**.
> 2. **Caso $k = 0$ ($a_0$ — valor médio):**
>    $$a_0 = \frac{1}{T_0}\int_{-T/2}^{+T/2} 1\,dt = \frac{T}{T_0} \xrightarrow{T_0 = 1} \mathbf{a_0 = T}$$
> 3. **Caso $k \ne 0$ (mesma integral de análise da Q13b, agora com $T$ e $T_0$):**
>    $$a_k = \frac{1}{T_0}\int_{-T/2}^{+T/2} e^{-jk\omega_0 t}\,dt = \frac{1}{T_0}\left[\frac{e^{-jk\omega_0 t}}{-jk\omega_0}\right]_{-T/2}^{+T/2} = \frac{1}{T_0}\cdot\frac{e^{+jk\omega_0 T/2} - e^{-jk\omega_0 T/2}}{jk\omega_0}$$
>    Aplicando Euler ($2j\operatorname{sen}$) e cortando $j$:
>    $$a_k = \frac{1}{T_0}\cdot\frac{2\operatorname{sen}(k\omega_0 T/2)}{k\omega_0}$$
>    Substituindo $\omega_0 = \dfrac{2\pi}{T_0}$ (note que $T_0\cdot\omega_0 = 2\pi$ e $\frac{\omega_0 T}{2} = \frac{\pi T}{T_0}$!):
>    $$a_k = \frac{2\operatorname{sen}(k\pi T/T_0)}{2k\pi} = \frac{\operatorname{sen}(k\pi T/T_0)}{k\pi} \xrightarrow{T_0 = 1} \mathbf{a_k = \frac{\operatorname{sen}(k\pi T)}{k\pi}}$$
> 4. **Conferência instantânea pelo macete $a_k = \dfrac{1}{T_0}X(jk\omega_0)$:**
>    $$\frac{1}{T_0}X(jk\omega_0) = \frac{1}{T_0}\cdot\frac{2\operatorname{sen}(k\omega_0 T/2)}{k\omega_0} = \frac{\operatorname{sen}(k\pi T/T_0)}{k\pi} \quad \text{(Bateu 100\%!)}$$
>
> ### PARTE C — Gráficos de Gabarito (ilustrados com $T = 0{,}25\text{ s}$ e $T_0 = 1\text{ s}$)
> ![[lista3_q3_pulso_ctft_vs_ctfs.png]]
>
> ### PARTE D — As 4 Conclusões Obrigatórias (Escreva Isso na Prova!)
> 1. **Dualidade Tempo $\times$ Frequência (Contínuo vs. Discreto):** o sinal **aperiódico** tem espectro **contínuo** ($X(j\omega)$ para todo $\omega \in \mathbb{R}$); ao torná-lo **periódico** no tempo, seu espectro torna-se **discreto** (hastes $a_k$ apenas nas harmônicas $\omega = k\omega_0 = 2\pi k$).
> 2. **Envoltória / Amostragem no Espectro:** os coeficientes da série são exatamente amostras da transformada escaladas por $\frac{1}{T_0}$: $a_k = \frac{1}{T_0}X(jk\omega_0)$. Como $T_0 = 1\text{ s}$, a envoltória de $\lvert a_k\rvert$ coincide com a própria curva $\lvert X(j\omega)\rvert$.
> 3. **Relação Inversa de Largura ($T$ vs. $2\pi/T$):** quanto **mais estreito** o pulso $T$ no tempo, **mais largo** é o lóbulo principal na frequência ($[-2\pi/T, +2\pi/T]$) — e vice-versa (sinal mais rápido no tempo exige mais largura de banda!).
> 4. **Efeito do Período $T_0$ e Simetria:** aumentar $T_0$ aproxima as hastes ($\omega_0 = 2\pi/T_0$ diminui), fazendo o espectro discreto convergir para a envoltória contínua no limite $T_0 \to \infty$. Como o pulso é **real e par**, tanto $X(j\omega)$ quanto $a_k$ são **reais e pares** (magnitude par, fase apenas $0$ ou $\pm\pi$).

---

# Bloco 5 — Resposta em Frequência Discreta (Poucas Amostras e PG + Gráficos)

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 5)
> - **Definição (DTFT de $h[n]$ = Resposta em Frequência):** $H(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{+\infty} h[n]\,e^{-j\Omega n}$ *(lembre: $H(e^{j\Omega})$ e $H(e^{j\omega})$ são a mesma coisa! E quando $n < 0$, $-j\Omega n$ fica **positivo**!)*
> - **Poucas amostras (Q6 / Ex. 3.38):** **NÃO use PG!** Abra termo a termo e junte os pares simétricos:
>   $$e^{j\theta} + e^{-j\theta} = 2\cos\theta, \qquad e^{j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta, \qquad e^{-j\theta} - e^{j\theta} = -2j\operatorname{sen}\theta$$
> - **Muitas amostras / $N$ genérico (Q2):**
>   - **Caso $\Omega = 0$ (e múltiplos de $2\pi$):** volte ao somatório original ($e^0 = 1$) e some as amostras: $H(e^{j0}) = \sum h[n]$.
>   - **Caso $\Omega \ne 2\pi m$:** PG finita $\displaystyle\sum_{n=0}^{N-1} r^n = \dfrac{1 - r^N}{1 - r}$ + **Macete da Metade do Expoente**:
>     $$1 - e^{-j\theta} = e^{-j\theta/2}\cdot 2j\operatorname{sen}\!\left(\frac{\theta}{2}\right)$$
> - **Periodicidade:** toda DTFT é **periódica em $\Omega$ com período $2\pi$** — basta analisar/desenhar em $[-\pi, +\pi]$ e repetir!

---

- [ ] **Lista 3 — Questão 6 (Oppenheim Ex. 3.38)**  
Considere um sistema LIT de tempo discreto com resposta ao impulso:
$$h[n] = \begin{cases} 1, & 0 \le n \le 2 \\ -1, & -2 \le n \le -1 \\ 0, & \text{caso contrário} \end{cases}$$
- **Pedido da lista:** Calcular a resposta em frequência $H(e^{j\Omega})$ (ou $H(e^{j\omega})$) desse sistema.
- **Bônus (complemento do livro original):** Dado que a entrada é $x[n] = \displaystyle\sum_{k=-\infty}^{+\infty} \delta[n - 4k]$, determine os coeficientes da Série de Fourier $b_k$ da saída $y[n]$.

> [!success]- Conferir Apenas o Gabarito Final (Q6 — Ex. 3.38)
> - **Pedido da lista:** $H(e^{j\Omega}) = 1 - 2j\big[\operatorname{sen}(\Omega) + \operatorname{sen}(2\Omega)\big]$
> - **Bônus do livro ($N = 4$, $\Omega_0 = \frac{\pi}{2}$):** $b_0 = \dfrac{1}{4}$, $\;b_1 = \dfrac{1}{4} - \dfrac{1}{2}j$, $\;b_2 = \dfrac{1}{4}$, $\;b_3 = \dfrac{1}{4} + \dfrac{1}{2}j$ *(periódico com $b_{k+4} = b_k$)*.

> [!example]- Ver Resolução Passo a Passo Completa (Q6 — Ex. 3.38)
> ### Parte Principal (Pedido da 3ª Lista — 5 Amostras, SEM PG!)
> 1. **Listar as 5 amostras não nulas explicitamente:**
>    - $h[-2] = -1$, $\;h[-1] = -1$, $\;h[0] = +1$, $\;h[1] = +1$, $\;h[2] = +1$.
> 2. **Abrir o somatório $H(e^{j\Omega}) = \displaystyle\sum_{n=-2}^{2} h[n]\,e^{-j\Omega n}$ termo a termo** *(cuidado com $-j\Omega(-2) = +j2\Omega$ e $-j\Omega(-1) = +j\Omega$!)*:
>    $$H(e^{j\Omega}) = (-1)e^{+j2\Omega} + (-1)e^{+j\Omega} + (1)e^{0} + (1)e^{-j\Omega} + (1)e^{-j2\Omega}$$
>    $$H(e^{j\Omega}) = -e^{j2\Omega} - e^{j\Omega} + 1 + e^{-j\Omega} + e^{-j2\Omega}$$
> 3. **Agrupar os pares simétricos** ($\pm\Omega$ juntos, $\pm 2\Omega$ juntos, e o $1$ sozinho na frente):
>    $$H(e^{j\Omega}) = 1 + \left(e^{-j\Omega} - e^{+j\Omega}\right) + \left(e^{-j2\Omega} - e^{+j2\Omega}\right)$$
> 4. **Aplicar o seno invertido ($e^{-j\theta} - e^{+j\theta} = -2j\operatorname{sen}\theta$):**
>    $$H(e^{j\Omega}) = 1 - 2j\operatorname{sen}(\Omega) - 2j\operatorname{sen}(2\Omega) = \mathbf{1 - 2j\big[\operatorname{sen}(\Omega) + \operatorname{sen}(2\Omega)\big]}$$
>
> ### Bônus (Complemento do Livro Original — Entrada $x[n] = \sum_k \delta[n - 4k]$)
> 1. **Período e frequência da entrada:** o trem de impulsos vale $1$ a cada $4$ amostras ($\dots, -4, 0, 4, 8, \dots$), logo **$N = 4$** e **$\Omega_0 = \dfrac{2\pi}{4} = \dfrac{\pi}{2}$**.
> 2. **Coeficientes $a_k$ da entrada (DTFS em 1 período $n = 0, 1, 2, 3$):** só $x[0] = 1$ sobrevive ($x[1]=x[2]=x[3]=0$):
>    $$a_k = \frac{1}{4}\sum_{n=0}^{3} x[n]\,e^{-jk(\pi/2)n} = \frac{1}{4}\cdot 1\cdot e^{0} = \frac{1}{4} \quad (\text{para todo } k)$$
> 3. **Coeficientes $b_k$ da saída ($b_k = a_k\cdot H(e^{jk\Omega_0}) = \frac{1}{4}H(e^{jk\pi/2})$):** avaliando para $k = 0, 1, 2, 3$:
>    - **$k = 0$ ($\Omega = 0$):** $H(e^{j0}) = 1 - 2j[0 + 0] = 1 \implies \mathbf{b_0 = \dfrac{1}{4}}$
>    - **$k = 1$ ($\Omega = \frac{\pi}{2}$):** $H(e^{j\pi/2}) = 1 - 2j[\operatorname{sen}(\frac{\pi}{2}) + \operatorname{sen}(\pi)] = 1 - 2j[1 + 0] = 1 - 2j \implies \mathbf{b_1 = \dfrac{1}{4} - \dfrac{1}{2}j}$
>    - **$k = 2$ ($\Omega = \pi$):** $H(e^{j\pi}) = 1 - 2j[0 + 0] = 1 \implies \mathbf{b_2 = \dfrac{1}{4}}$
>    - **$k = 3$ ($\Omega = \frac{3\pi}{2}$):** $H(e^{j3\pi/2}) = 1 - 2j[-1 + 0] = 1 + 2j \implies \mathbf{b_3 = \dfrac{1}{4} + \dfrac{1}{2}j}$
>    *(E repete periodicamente com período $N = 4$: $b_{k+4} = b_k$!)*

---

- [ ] **Lista 3 — Questão 2 (Filtro FIR de $N$ Amostras Iguais + Gráficos + Conclusão)**  
Calcular a resposta em frequência $H(e^{j\Omega})$ do sistema cuja resposta impulsiva é dada por:
$$h[n] = \begin{cases} 1, & 0 \le n \le N - 1 \\ 0, & \text{caso contrário} \end{cases}$$
Construa os **gráficos de magnitude e fase** de $H(e^{j\Omega})$ em função de $\Omega$, e **conclua a respeito**.

> [!success]- Conferir Apenas o Gabarito Final (Q2)
> $$H(e^{j\Omega}) = \begin{cases} N, & \Omega = 2\pi m \;\;(m \in \mathbb{Z}) \\[6pt] e^{-j\frac{N-1}{2}\Omega}\,\dfrac{\operatorname{sen}(\Omega N/2)}{\operatorname{sen}(\Omega/2)}, & \Omega \ne 2\pi m \end{cases}$$
> - **Magnitude:** $\lvert H(e^{j\Omega})\rvert = \left\lvert\dfrac{\operatorname{sen}(\Omega N/2)}{\operatorname{sen}(\Omega/2)}\right\rvert$, pico **$N$** em $\Omega = 0, \pm 2\pi, \dots$, zeros em **$\Omega = \dfrac{2\pi m}{N}$** ($m$ não múltiplo de $N$).
> - **Fase:** reta de inclinação **$-\dfrac{N-1}{2}$** com **saltos de $\pi$** em cada zero (onde $\frac{\operatorname{sen}(\Omega N/2)}{\operatorname{sen}(\Omega/2)}$ troca de sinal).
> - **Gráficos e Conclusões:** ver gabarito gráfico abaixo e também no [[#Laboratório Vivo Desmos (Lista 3 — Q3 e Q2)|Laboratório Vivo Desmos]] no final!

> [!example]- Ver Resolução Passo a Passo Completa (Q2)
> ### PARTE A — Cálculo Algébrico de $H(e^{j\Omega})$
> 1. **Montar o somatório da DTFT** ($h[n] = 1$ para $n = 0, 1, \dots, N - 1$):
>    $$H(e^{j\Omega}) = \sum_{n=0}^{N-1} 1\cdot e^{-j\Omega n} = \sum_{n=0}^{N-1} \left(e^{-j\Omega}\right)^n$$
>    Isso é uma **PG finita** de $N$ termos, primeiro termo $1$ e razão $r = e^{-j\Omega}$.
> 2. **Caso especial $r = 1$ ($\Omega = 0, \pm 2\pi, \pm 4\pi, \dots$):**
>    A fórmula da PG dividiria por zero ($1 - 1 = 0$), então voltamos ao somatório original (onde $e^{-j(2\pi m)n} = 1$):
>    $$H(e^{j0}) = \sum_{n=0}^{N-1} 1 = \mathbf{N}$$
> 3. **Caso geral $\Omega \ne 2\pi m$ ($r \ne 1$) — Aplicar a soma da PG finita:**
>    $$H(e^{j\Omega}) = \frac{1 - r^N}{1 - r} = \frac{1 - e^{-j\Omega N}}{1 - e^{-j\Omega}}$$
> 4. **Aplicar o macete da Metade do Expoente** ($1 - e^{-j\theta} = e^{-j\theta/2}\cdot 2j\operatorname{sen}(\theta/2)$) em cima ($\theta = \Omega N$) e embaixo ($\theta = \Omega$):
>    - Em cima: $1 - e^{-j\Omega N} = e^{-j\frac{\Omega N}{2}}\left(e^{+j\frac{\Omega N}{2}} - e^{-j\frac{\Omega N}{2}}\right) = e^{-j\frac{\Omega N}{2}}\cdot 2j\operatorname{sen}\!\left(\dfrac{\Omega N}{2}\right)$
>    - Embaixo: $1 - e^{-j\Omega} = e^{-j\frac{\Omega}{2}}\left(e^{+j\frac{\Omega}{2}} - e^{-j\frac{\Omega}{2}}\right) = e^{-j\frac{\Omega}{2}}\cdot 2j\operatorname{sen}\!\left(\dfrac{\Omega}{2}\right)$
> 5. **Dividir em cima por embaixo** (corta $2j$ com $2j$ e subtrai os expoentes $-\frac{\Omega N}{2} - \left(-\frac{\Omega}{2}\right) = -\frac{N - 1}{2}\Omega$):
>    $$H(e^{j\Omega}) = \frac{e^{-j\frac{\Omega N}{2}}\cdot 2j\operatorname{sen}(\Omega N/2)}{e^{-j\frac{\Omega}{2}}\cdot 2j\operatorname{sen}(\Omega/2)} = \mathbf{e^{-j\frac{N-1}{2}\Omega}\,\frac{\operatorname{sen}(\Omega N/2)}{\operatorname{sen}(\Omega/2)}}$$
>
> ### PARTE B — Magnitude, Zeros e Fase
> - **Magnitude** (lembrando que $\left\lvert e^{-j\frac{N-1}{2}\Omega}\right\rvert = 1$ sempre!):
>   $$\lvert H(e^{j\Omega})\rvert = \left\lvert\frac{\operatorname{sen}(\Omega N/2)}{\operatorname{sen}(\Omega/2)}\right\rvert$$
> - **Zeros em $[-\pi, \pi]$** ($\Omega \ne 0$): o numerador zera quando $\dfrac{\Omega N}{2} = m\pi \implies \mathbf{\Omega = \dfrac{2\pi m}{N}}$ ($m \in \mathbb{Z}$, não múltiplo de $N$).
> - **Fase:** a exponencial contribui com a reta $-\dfrac{N-1}{2}\Omega$, e a fração real $\dfrac{\operatorname{sen}(\Omega N/2)}{\operatorname{sen}(\Omega/2)}$ contribui com **$0$** onde é positiva e com **salto de $\pm\pi$** onde é negativa!
>
> ### PARTE C — Gráficos de Gabarito (ilustrados com $N = 5$)
> ![[lista3_q2_filtro_N5.png]]
>
> ### PARTE D — As 4 Conclusões Obrigatórias (Escreva Isso na Prova!)
> 1. **Caráter Passa-Baixas (Filtro de Média Móvel sem $\frac{1}{N}$):** o ganho é máximo nas frequências baixas ($\Omega \approx 0$, pico $N$) e cai nas frequências altas ($\Omega \approx \pm\pi$), atenuando variações rápidas.
> 2. **Periodicidade em $2\pi$:** por ser um sistema de tempo discreto, $H(e^{j\Omega})$ repete-se identicamente a cada $2\pi$ (basta caracterizá-lo no intervalo principal $[-\pi, +\pi]$).
> 3. **Fase Linear Generalizada (Sem Distorção de Fase!):** dentro de cada lóbulo, a fase é uma reta de inclinação $-\dfrac{N-1}{2}$, o que corresponde a um **atraso constante de $\dfrac{N-1}{2}$ amostras** (com saltos de $\pi$ nas trocas de sinal do seno).
> 4. **Compromisso ao Aumentar $N$:** quanto **maior o $N$**, mais estreito fica o lóbulo principal ($\frac{2\pi}{N}$ diminui $\implies$ filtro mais seletivo e maior ganho DC $N$), porém o **atraso $\frac{N-1}{2}$ também aumenta**!

---

# Bloco 6 — Sistema LIT Real com Entrada Cosseno (Ganho e Atraso)

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 6)
> - **Propriedade de autofunção:** $e^{j\omega t} \xrightarrow{\;\text{LIT}\;} H(j\omega)\,e^{j\omega t}$.
> - **Simetria conjugada ($h(t)$ real):** $H(-j\omega_0) = H^*(j\omega_0) \implies$ **mesmo módulo** $\lvert H(-j\omega_0)\rvert = \lvert H(j\omega_0)\rvert$ e **fase oposta** $\measuredangle H(-j\omega_0) = -\measuredangle H(j\omega_0)$.
> - **Comparação para achar $A$ e $t_0$:** compare $y(t) = \lvert H(j\omega_0)\rvert\cos\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$ com $A\,x(t - t_0) = A\cos\big(\omega_0(t - t_0) + \phi_0\big) = A\cos(\omega_0 t + \phi_0 - \omega_0 t_0)$!

---

- [ ] **Lista 3 — Questão 7 (Oppenheim Ex. 6.1)**  
Considere um sistema LIT de tempo contínuo com resposta em frequência $H(j\omega) = \lvert H(j\omega)\rvert e^{j\measuredangle H(j\omega)}$ e resposta ao impulso **real** $h(t)$. Suponha que apliquemos uma entrada:
$$x(t) = \cos(\omega_0 t + \phi_0)$$
a esse sistema. Pode-se mostrar que a saída resultante tem a forma $y(t) = A\,x(t - t_0)$, em que $A$ é um número real não negativo (fator de escala de amplitude) e $t_0$ é um atraso de tempo.
- **(a)** Expresse $A$ em termos de $\lvert H(j\omega_0)\rvert$.
- **(b)** Expresse $t_0$ em termos de $\measuredangle H(j\omega_0)$.

> [!success]- Conferir Apenas o Gabarito Final (Q7 — Ex. 6.1)
> - **(a)** $\boxed{A = \lvert H(j\omega_0)\rvert}$
> - **(b)** $\boxed{t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}}$ *(mais geralmente, $-\dfrac{\measuredangle H(j\omega_0) + 2\pi m}{\omega_0}$, $m \in \mathbb{Z}$; valor principal com $m = 0$)*.

> [!example]- Ver Resolução Passo a Passo em Câmera Lenta (Q7 — Ex. 6.1)
> 1. **Abrir a entrada $x(t)$ usando Euler:**
>    $$x(t) = \cos(\omega_0 t + \phi_0) = \frac{1}{2}e^{j(\omega_0 t + \phi_0)} + \frac{1}{2}e^{-j(\omega_0 t + \phi_0)} = \frac{1}{2}e^{j\phi_0}\,e^{j\omega_0 t} + \frac{1}{2}e^{-j\phi_0}\,e^{-j\omega_0 t}$$
> 2. **Aplicar a propriedade de autofunção** ($e^{j\omega t} \to H(j\omega)e^{j\omega t}$) em cada uma das duas exponenciais (na primeira $\omega = +\omega_0$; na segunda $\omega = -\omega_0$):
>    $$y(t) = \frac{1}{2}e^{j\phi_0}\,H(j\omega_0)\,e^{j\omega_0 t} + \frac{1}{2}e^{-j\phi_0}\,H(-j\omega_0)\,e^{-j\omega_0 t}$$
> 3. **Pausa para preparar $H(j\omega_0)$ e $H(-j\omega_0)$ na forma polar (usando que $h(t)$ é REAL):**
>    Como $h(t)$ é real, $H(-j\omega_0) = H^*(j\omega_0)$ (pois $\int h(t)e^{+j\omega_0 t}dt = \big(\int h(t)e^{-j\omega_0 t}dt\big)^*$), logo:
>    - **Mesmo módulo:** $\lvert H(-j\omega_0)\rvert = \lvert H(j\omega_0)\rvert$
>    - **Fase oposta:** $\measuredangle H(-j\omega_0) = -\measuredangle H(j\omega_0)$
>    Assim:
>    $$H(j\omega_0) = \lvert H(j\omega_0)\rvert\,e^{+j\measuredangle H(j\omega_0)} \qquad\text{e}\qquad H(-j\omega_0) = \lvert H(j\omega_0)\rvert\,e^{-j\measuredangle H(j\omega_0)}$$
> 4. **Substituir de volta em $y(t)$ e fechar em cosseno (veja o $\frac{1}{2}$ cortando com o $2$ de Euler!):**
>    $$y(t) = \frac{1}{2}e^{j\phi_0}\Big(\lvert H(j\omega_0)\rvert\,e^{+j\measuredangle H(j\omega_0)}\Big)e^{j\omega_0 t} + \frac{1}{2}e^{-j\phi_0}\Big(\lvert H(j\omega_0)\rvert\,e^{-j\measuredangle H(j\omega_0)}\Big)e^{-j\omega_0 t}$$
>    Somando os expoentes de cada lado e colocando $\frac{1}{2}\lvert H(j\omega_0)\rvert$ em evidência:
>    $$y(t) = \frac{1}{2}\lvert H(j\omega_0)\rvert\Big[\,e^{+j(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0))} + e^{-j(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0))}\,\Big]$$
>    Aplicando Euler ($e^{+j\theta} + e^{-j\theta} = 2\cos\theta$) e cortando $\frac{1}{2}\cdot 2 = 1$:
>    $$y(t) = \frac{1}{2}\lvert H(j\omega_0)\rvert\cdot 2\cos\!\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big) = \lvert H(j\omega_0)\rvert\cos\!\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$$
> 5. **Comparar termo a termo com o formato pedido $A\,x(t - t_0)$:**
>    Escrevendo $A\,x(t - t_0)$ explicitamente (distributiva no $\omega_0$!):
>    $$A\,x(t - t_0) = A\cos\!\big(\omega_0(t - t_0) + \phi_0\big) = A\cos(\omega_0 t + \phi_0 \underbrace{-\,\omega_0 t_0}_{\text{fase do atraso}})$$
>    Igualando com $y(t) = \lvert H(j\omega_0)\rvert\cos(\omega_0 t + \phi_0 \underbrace{+\,\measuredangle H(j\omega_0)}_{\text{fase do sistema}})$:
>    - **(a)** Na frente do cosseno: $\boxed{A = \lvert H(j\omega_0)\rvert}$
>    - **(b)** Dentro do cosseno: $-\omega_0 t_0 = \measuredangle H(j\omega_0) \implies \boxed{t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}}$

---

# Bloco Bônus — Questão 1 (Material de Sala de Aula)

> [!tip] Mini-Cola da Questão 1 ("Qualquer questão relativa ao material apresentado em sala de aula")
> Além de todas as questões acima, tenha na ponta da língua estes pares e propriedades clássicos de sala:
>
> | Sinal / Operação no Tempo | Transformada na Frequência | Observação Rápida |
> | :--- | :--- | :--- |
> | $\delta(t)$ e $\delta(t - t_0)$ | $1$ e $e^{-j\omega t_0}$ | Impulso atrasado ganha fase linear $-\omega t_0$ |
> | $e^{-at}u(t)$ ($a > 0$) | $\dfrac{1}{a + j\omega}$ | Módulo $\dfrac{1}{\sqrt{a^2 + \omega^2}}$, fase $-\operatorname{arctg}(\omega/a)$ |
> | $a^n u[n]$ ($\lvert a\rvert < 1$) | $\dfrac{1}{1 - a e^{-j\Omega}}$ | Soma de PG infinita: $\sum_{n=0}^{\infty} r^n = \frac{1}{1 - r}$ |
> | $e^{j\omega_0 t}$ | $2\pi\,\delta(\omega - \omega_0)$ | Um impulso na frequência $\omega_0$ |
> | $\cos(\omega_0 t)$ | $\pi\big[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\big]$ | Dois impulsos simétricos em $\pm\omega_0$ |
> | Deslocamento $x(t - t_0)$ / $x[n - n_0]$ | $e^{-j\omega t_0}X(j\omega)$ / $e^{-j\Omega n_0}X(e^{j\Omega})$ | Não muda o módulo! Só soma fase linear |
> | Derivada $\dfrac{dx(t)}{dt}$ | $j\omega\,X(j\omega)$ | Base para achar $H(j\omega)$ direto da EDO |
> | Convolução $x \ast h$ | $X \cdot H$ | Provado na **Questão 8** (DTFT e CTFT)! |
> | Relação de Parseval (Série) | $\dfrac{1}{T_0}\displaystyle\int_{T_0} \lvert x(t)\rvert^2\,dt = \sum_{k=-\infty}^{+\infty} \lvert a_k\rvert^2$ | Potência média no tempo = soma dos módulos ao quadrado |

---

# Laboratório Vivo Desmos (Lista 3 — Q3 e Q2)

> [!tip] Interativo no Obsidian!
> Altere **`T=0.25`** na Q3 ou **`N=5`** na Q2 dentro dos blocos abaixo para ver os zeros, a largura do lóbulo principal e o pico mudarem em tempo real!

### Lista 3 — Q3: Magnitude $\lvert X(j\omega)\rvert$ do Pulso $\Pi(t/T)$ (edite `T`!)
```desmos-graph
width=680; height=270;
left=-16*pi; right=16*pi; bottom=-0.04; top=0.35;
xAxisLabel=w (rad/s); yAxisLabel=Magnitude CTFT;
---
T=0.25|hidden
y=\frac{2\sin(x T / 2)}{x}|#888888|dashed
y=\operatorname{abs}\left(\frac{2\sin(x T / 2)}{x}\right)|#1f5aa6
(0, T)|#1f5aa6|label:Pico T
(2\pi/T, 0)|black|label:2pi/T
(-2\pi/T, 0)|black|label:-2pi/T
```

**Fase $\measuredangle X(j\omega)$ do Pulso $\Pi(t/T)$** (para $T = 0{,}25\text{ s}$, zeros em $\pm 8\pi, \pm 16\pi$):
```desmos-graph
width=680; height=230;
left=-16*pi; right=16*pi; bottom=-3.8; top=3.8;
xAxisLabel=w (rad/s); yAxisLabel=Fase CTFT (rad);
---
p=\pi|hidden
y=0|-8p<x<8p|#c0392b
y=-\pi|8p<x<16p|#c0392b
y=\pi|-16p<x<-8p|#c0392b
x=8\pi|-p<=y<=0|#c0392b|dotted
x=-8\pi|0<=y<=p|#c0392b|dotted
```

### Lista 3 — Q2: Magnitude $\lvert H(e^{j\Omega})\rvert$ da Soma de PG (edite `N`!)
```desmos-graph
width=680; height=270;
left=-2*pi; right=2*pi; bottom=-0.4; top=6.0;
xAxisLabel=Omega (rad); yAxisLabel=Magnitude DTFT;
---
N=5|hidden
y=\operatorname{abs}\left(\frac{\sin(N x / 2)}{\sin(x / 2)}\right)|#1f5aa6
(0, N)|#1f5aa6|label:Pico N
(2\pi, N)|#1f5aa6
(-2\pi, N)|#1f5aa6
(2\pi/N, 0)|black|label:2pi/N
(-2\pi/N, 0)|black|label:-2pi/N
x=-\pi|-0.4<=y<=6.0|#888888|dotted
x=\pi|-0.4<=y<=6.0|#888888|dotted
```

**Fase Principal $\measuredangle H(e^{j\Omega})$ para $N = 5$** (inclinação $-\frac{N-1}{2} = -2$, saltos de $\pi$ nos zeros $\pm\frac{2\pi}{5}, \pm\frac{4\pi}{5}$):
```desmos-graph
width=680; height=260;
left=-pi; right=pi; bottom=-3.6; top=3.6;
xAxisLabel=Omega (rad); yAxisLabel=Fase DTFT (rad);
---
p=\pi|hidden
y=-2x-2\pi|-p<x<-4p/5|#c0392b
y=-2x-\pi|-4p/5<x<-2p/5|#c0392b
y=-2x|-2p/5<x<2p/5|#c0392b
y=-2x+\pi|2p/5<x<4p/5|#c0392b
y=-2x+2\pi|4p/5<x<p|#c0392b
x=-4\pi/5|-2p/5<=y<=3p/5|#c0392b|dotted
x=-2\pi/5|-p/5<=y<=4p/5|#c0392b|dotted
x=2\pi/5|-4p/5<=y<=p/5|#c0392b|dotted
x=4\pi/5|-3p/5<=y<=2p/5|#c0392b|dotted
```
