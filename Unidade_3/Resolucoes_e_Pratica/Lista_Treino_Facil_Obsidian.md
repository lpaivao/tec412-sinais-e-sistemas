---
title: "Unidade 3 — Lista de Treino Mecânico (25 Questões de Livro + Gráficos)"
disciplina: "TEC 412 - Sinais e Sistemas"
professor: "Prof. Dr. Edgar Silva Júnior"
unidade: 3
referencia: "Oppenheim & Willsky (2ª ed.) e Haykin & Van Veen (2ª ed.)"
tags:
  - sinais-e-sistemas
  - tec412
  - unidade-3
  - fourier
  - lista-treino
  - exercicios
status: em-pratica
---

# Lista de Treino Mecânico — Unidade 3 (TEC 412)

> [!info] Como usar esta nota no Obsidian (sem olhar o gabarito!)
> Todas as 25 questões abaixo são **curtas, diretas e tiradas dos livros-texto** (*Oppenheim 2ª ed.* e *Haykin 2ª ed.*), pensadas para você ganhar **automatismo mecânico** nas fórmulas e no **esboço de gráficos de Magnitude e Fase** antes de encarar a 3ª Lista e a 3ª Prova Antiga.
>
> - Embaixo de cada questão há **duas caixas recolhidas** (`-`):
>   1. **`Conferir Apenas o Gabarito Final`**: clique primeiro **só nela** depois de terminar sua conta no papel.
>   2. **`Ver Resolução Passo a Passo`**: abra **apenas se travar** ou se o gabarito não bater.
> - Vá marcando os checkboxes (`- [ ]`) à medida que acertar cada questão sem consulta!
> - Guia teórico de apoio: [[Aula_Preparacao_Unidade3_Fourier_Obsidian|Aula Completa e Guia de Sobrevivência — Unidade 3]].

---

## Mapa de Destravamento (Treino $\longrightarrow$ Lista 3 e Prova)

| Bloco | Foco Mecânico | Destrava sem olhar gabarito |
| :--- | :--- | :--- |
| [[#Bloco 1 — Achar Frequência Fundamental e Coeficientes via Euler (Sem Integral!)\|Bloco 1 (Q1–Q4)]] | Abrir $\operatorname{sen}$/$\cos$ por Euler + achar $\omega_0$ pelo MDC | **Lista 3 — Q5** (*Oppenheim Ex. 3.3*) |
| [[#Bloco 2 — Converter Coeficientes em Soma de Cossenos\|Bloco 2 (Q5–Q7)]] | Forma polar + $A_k = 2\lvert a_k\rvert$ e $\phi_k = \measuredangle a_k$ | **Lista 3 — Q5** (*Oppenheim Exs. 3.1 e 3.21*) |
| [[#Bloco 3 — Simetria Conjugada e Peças da Demonstração\|Bloco 3 (Q8–Q10)]] | Provar $a_{-k}=a_k^*$ + fechar par conjugado em cosseno | **Prova Antiga — Q1 (4,5 pts)** e **Lista 3 — Q4** |
| [[#Bloco 4 — Integrais Diretas de Transformada e Série de Fourier\|Bloco 4 (Q11–Q14)]] | Integrar $e^{-j\alpha t}$, tratar $\alpha = 0$, pulso e onda quadrada | **Prova Antiga — Q2 (5,5 pts)**, **Lista 3 — Q3** e **Ex. 3.4** |
| [[#Bloco 5 — Resposta em Frequência Discreta (Poucas Amostras e PG)\|Bloco 5 (Q15–Q17)]] | Abrir soma em $\cos$/$\operatorname{sen}$ + PG finita e metade do expoente | **Lista 3 — Q2** e **Lista 3 — Q6** (*Ex. 3.38*) |
| [[#Bloco 6 — Sistemas LIT com Entrada Senoidal e Periódica\|Bloco 6 (Q18–Q20B)]] | Autofunção, ganho $A = \lvert H\rvert$, atraso $t_0$ e **demonstração da convolução na DTFT** | **Lista 3 — Q7** (*Ex. 6.1*) e **Lista 3 — Q8 (NOVA!)** |
| [[#Bloco 7 — Esboço Mecânico de Gráficos de Magnitude e Fase\|Bloco 7 (Q21–Q25)]] | **Desenhar Magnitude e Fase** (hastes, rebatimento e saltos de $\pi$) | **Prova Antiga — Q2 / Lista 3 — Q3** e **Lista 3 — Q2** |

---

# Bloco 1 — Achar Frequência Fundamental e Coeficientes via Euler (Sem Integral!)

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 1)
> - $\omega_0 = \dfrac{2\pi}{T_0}$ $\quad$ (para várias frequências no mesmo denominador: $\omega_0 = \dfrac{\text{MDC}(\text{numeradores})}{\text{denominador comum}}\pi$).
> - $\cos\theta = \dfrac{1}{2}e^{j\theta} + \dfrac{1}{2}e^{-j\theta}$
> - $\operatorname{sen}\theta = \dfrac{1}{2j}e^{j\theta} - \dfrac{1}{2j}e^{-j\theta} = \left(-\dfrac{j}{2}\right)e^{j\theta} + \left(+\dfrac{j}{2}\right)e^{-j\theta}$ $\quad$ *(lembre sempre: $\frac{1}{j} = -j$!)*
> - Compare direto com $\displaystyle\sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$.

---

- [x] **Questão 1** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.3, pág. 113)*  
Considere o sinal periódico contínuo $x(t) = \operatorname{sen}(\omega_0 t)$, cuja frequência fundamental é $\omega_0$. Sem calcular nenhuma integral, expanda $x(t)$ usando Euler e determine todos os coeficientes da Série de Fourier $a_k$.

> [!success]- Conferir Apenas o Gabarito Final (Q1)
> $$a_1 = \frac{1}{2j} = -\frac{j}{2}, \qquad a_{-1} = -\frac{1}{2j} = +\frac{j}{2}, \qquad a_k = 0 \text{ para } k \ne \pm 1$$

> [!example]- Ver Resolução Passo a Passo Detalhada (Q1 — Ordem 1 → 2 → 3)
> *Nota:* A Série de Fourier tem duas equações: a de **Síntese** ($x(t) = \sum a_k e^{jk\omega_0 t}$) e a de **Análise** (integral). Quando o sinal já vem com $\operatorname{sen}$ ou $\cos$, usamos a **Equação de Síntese** igualada com **Euler** (pela unicidade da série, isso dá o mesmo resultado da integral em 2 linhas!):
>
> **1º Passo — Escreva a Equação de Síntese da Série de Fourier aberta (onde queremos chegar):**
> $$x(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t} = \dots + a_{-2}e^{-j2\omega_0 t} + a_{-1}e^{-j\omega_0 t} + a_0 + a_1 e^{j\omega_0 t} + a_2 e^{j2\omega_0 t} + \dots \quad (1)$$
>
> **2º Passo — Traduza o $x(t)$ do enunciado para exponenciais via Euler ($\operatorname{sen}\theta = \frac{e^{j\theta}-e^{-j\theta}}{2j}$ e $\frac{1}{2j} = -\frac{j}{2}$):**
> $$x(t) = \operatorname{sen}(\omega_0 t) = \frac{e^{j\omega_0 t} - e^{-j\omega_0 t}}{2j} = \left(+\frac{j}{2}\right)e^{-j\omega_0 t} + \left(-\frac{j}{2}\right)e^{j\omega_0 t} \quad (2)$$
>
> **3º Passo — Coloque (1) em cima de (2) e iguale termo a termo:**
> $$\begin{aligned}
> x(t) &= \dots + 0 + \mathbf{a_{-1}}\,e^{-j\omega_0 t} + \mathbf{a_0} + \;\mathbf{a_1}\,e^{j\omega_0 t} + 0 + \dots &&\longleftarrow \text{Série de Fourier (1)} \\
> x(t) &= \dots + 0 + \left(\mathbf{+\frac{j}{2}}\right)e^{-j\omega_0 t} + \,\mathbf{0}\; + \left(\mathbf{-\frac{j}{2}}\right)e^{j\omega_0 t} + 0 + \dots &&\longleftarrow \text{Nosso sinal via Euler (2)}
> \end{aligned}$$
> Lendo verticalmente: $\mathbf{a_1 = -\dfrac{j}{2}}$ *(ou $\frac{1}{2j}$)*, $\;\mathbf{a_{-1} = +\dfrac{j}{2}}$ *(ou $-\frac{1}{2j}$)*, e $\mathbf{a_k = 0}$ para todo $k \ne \pm 1$.

---

- [x] **Questão 2** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.25(a,b), pág. 152)*  
Considere os sinais contínuos abaixo, ambos com período fundamental $T_0 = \dfrac{1}{2}$:
- **(a)** $x(t) = \cos(4\pi t)$
- **(b)** $y(t) = \operatorname{sen}(4\pi t)$

Determine $\omega_0$ e os coeficientes da Série de Fourier de $x(t)$ e de $y(t)$.

> [!success]- Conferir Apenas o Gabarito Final (Q2)
> $\omega_0 = 4\pi\text{ rad/s}$.
> - **(a)** $a_1 = a_{-1} = \dfrac{1}{2}$ (e $a_k = 0$ para $k \ne \pm 1$).
> - **(b)** $b_1 = -\dfrac{j}{2}$, $b_{-1} = +\dfrac{j}{2}$ (e $b_k = 0$ para $k \ne \pm 1$).

> [!example]- Ver Resolução Passo a Passo (Q2)
> 1. Frequência fundamental: $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{1/2} = 4\pi\text{ rad/s}$.
> 2. **(a)** $x(t) = \cos(\omega_0 t) = \frac{1}{2}e^{j\omega_0 t} + \frac{1}{2}e^{-j\omega_0 t} \implies a_1 = a_{-1} = \frac{1}{2}$ (demais $0$).
> 3. **(b)** $y(t) = \operatorname{sen}(\omega_0 t) = -\frac{j}{2}e^{j\omega_0 t} + \frac{j}{2}e^{-j\omega_0 t} \implies b_1 = -\frac{j}{2}, \; b_{-1} = +\frac{j}{2}$ (demais $0$).

---

- [x] **Questão 3** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.4, pág. 113)*  
Seja o sinal periódico de frequência fundamental $\omega_0$:
$$x(t) = 1 + \operatorname{sen}(\omega_0 t) + 2\cos(\omega_0 t) + \cos\left(2\omega_0 t + \frac{\pi}{4}\right)$$
Expanda cada parcela em exponenciais complexas, agrupe os termos de mesma frequência $k\omega_0$ e determine todos os coeficientes $a_k$.

> [!success]- Conferir Apenas o Gabarito Final (Q3)
> $$a_0 = 1, \quad a_1 = 1 - \frac{j}{2}, \quad a_{-1} = 1 + \frac{j}{2}, \quad a_2 = \frac{1}{2}e^{j\pi/4} = \frac{\sqrt{2}}{4}(1+j), \quad a_{-2} = \frac{1}{2}e^{-j\pi/4} = \frac{\sqrt{2}}{4}(1-j)$$
> (e $a_k = 0$ para $\lvert k\rvert > 2$).

> [!example]- Ver Resolução Passo a Passo (Q3)
> Abrindo cada parcela com Euler:
> - $1 = 1\cdot e^{j0\omega_0 t}$
> - $\operatorname{sen}(\omega_0 t) = -\frac{j}{2}e^{j\omega_0 t} + \frac{j}{2}e^{-j\omega_0 t}$
> - $2\cos(\omega_0 t) = 2\left(\frac{1}{2}e^{j\omega_0 t} + \frac{1}{2}e^{-j\omega_0 t}\right) = e^{j\omega_0 t} + e^{-j\omega_0 t}$
> - $\cos\left(2\omega_0 t + \frac{\pi}{4}\right) = \left(\frac{1}{2}e^{j\pi/4}\right)e^{j2\omega_0 t} + \left(\frac{1}{2}e^{-j\pi/4}\right)e^{-j2\omega_0 t}$
>
> Agrupando os termos de mesmo índice $k$:
> $$x(t) = 1 + \left(1 - \frac{j}{2}\right)e^{j\omega_0 t} + \left(1 + \frac{j}{2}\right)e^{-j\omega_0 t} + \left(\frac{1}{2}e^{j\pi/4}\right)e^{j2\omega_0 t} + \left(\frac{1}{2}e^{-j\pi/4}\right)e^{-j2\omega_0 t}$$
> Basta ler cada coeficiente na frente de $e^{jk\omega_0 t}$!

---

- [x] **Questão 4** *(Haykin & Van Veen 2ª ed., Cap. 3, Prob. 3.50(a), pág. 253)*  
Para o sinal contínuo periódico $x(t) = \operatorname{sen}(3\pi t) + \cos(4\pi t)$, determine a frequência fundamental $\omega_0$, o período fundamental $T_0$ e todos os coeficientes da Série de Fourier $a_k$.

> [!success]- Conferir Apenas o Gabarito Final (Q4)
> $\omega_0 = \pi\text{ rad/s}$, $\; T_0 = 2\text{ s}$; $\quad a_3 = -\dfrac{j}{2}, \; a_{-3} = +\dfrac{j}{2}, \; a_4 = a_{-4} = \dfrac{1}{2}$, e $a_k = 0$ para os demais $k$.

> [!example]- Ver Resolução Passo a Passo (Q4)
> 1. Frequências presentes: $3\pi$ e $4\pi$. Como $\text{MDC}(3, 4) = 1$, temos $\omega_0 = \pi\text{ rad/s}$ e $T_0 = \frac{2\pi}{\pi} = 2\text{ s}$.
> 2. Abrindo por Euler em função de $\omega_0 = \pi$:
>    $$x(t) = -\frac{j}{2}e^{j(3)\omega_0 t} + \frac{j}{2}e^{j(-3)\omega_0 t} + \frac{1}{2}e^{j(4)\omega_0 t} + \frac{1}{2}e^{j(-4)\omega_0 t}$$
> 3. Logo: $a_3 = -\frac{j}{2}$, $a_{-3} = +\frac{j}{2}$, $a_4 = a_{-4} = \frac{1}{2}$ e demais $a_k = 0$.

> [!important] Hora do Teste Sem Consulta!
> Vá agora resolver o **Ex. 3.3 da 3ª Lista (Questão 5)** numa folha em branco!

---

# Bloco 2 — Converter Coeficientes em Soma de Cossenos

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 2)
> - Rosa dos Ventos ($A > 0$): $+A = A e^{j0}$, $\;-A = A e^{j\pi}$, $\;+Aj = A e^{j\pi/2}$, $\;-Aj = A e^{-j\pi/2}$.
> - Para sinal real, olhe só os **$k \ge 1$** não nulos e aplique:
>   $$x(t) = a_0 + \sum_{k=1}^{\infty} \underbrace{2\lvert a_k\rvert}_{A_k}\cos\big(\underbrace{k\omega_0}_{\omega_k}t + \underbrace{\measuredangle a_k}_{\phi_k}\big)$$

---

- [x] **Questão 5** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.2, pág. 110)*  
Um sinal periódico real $x(t)$ possui frequência fundamental $\omega_0 = 2\pi$ e coeficientes não nulos:
$$a_0 = 1, \qquad a_1 = a_{-1} = \frac{1}{4}, \qquad a_2 = a_{-2} = \frac{1}{2}, \qquad a_3 = a_{-3} = \frac{1}{3}$$
Expresse $x(t)$ como soma da componente DC com cossenos harmonicamente relacionados.

> [!success]- Conferir Apenas o Gabarito Final (Q5)
> $$x(t) = 1 + \frac{1}{2}\cos(2\pi t) + \cos(4\pi t) + \frac{2}{3}\cos(6\pi t)$$

> [!example]- Ver Resolução Passo a Passo (Q5)
> Como todos os $a_k$ para $k \ge 1$ são reais e positivos ($\phi_k = 0$), basta multiplicar cada módulo por $2$:
> - $k = 0 \implies a_0 = 1$
> - $k = 1 \implies 2\left(\frac{1}{4}\right)\cos(2\pi t) = \frac{1}{2}\cos(2\pi t)$
> - $k = 2 \implies 2\left(\frac{1}{2}\right)\cos(4\pi t) = \cos(4\pi t)$
> - $k = 3 \implies 2\left(\frac{1}{3}\right)\cos(6\pi t) = \frac{2}{3}\cos(6\pi t)$

---

- [x] **Questão 6** *(Haykin & Van Veen 2ª ed., Cap. 3, Prob. 3.51(a), pág. 253)*  
Um sinal periódico real $x(t)$ tem frequência fundamental $\omega_0 = 2\pi$ e coeficientes não nulos:
$$a_1 = j, \qquad a_{-1} = -j, \qquad a_3 = a_{-3} = 1$$
Expresse $x(t)$ na forma $\displaystyle\sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$ (e escreva também em termos de seno e cosseno).

> [!success]- Conferir Apenas o Gabarito Final (Q6)
> $$x(t) = 2\cos\left(2\pi t + \frac{\pi}{2}\right) + 2\cos(6\pi t) = -2\operatorname{sen}(2\pi t) + 2\cos(6\pi t)$$

> [!example]- Ver Resolução Passo a Passo (Q6)
> Escrevemos primeiro os termos não nulos da Série de Fourier ($\omega_0 = 2\pi$):
> $$x(t) = \left(a_1 e^{j2\pi t} + a_{-1} e^{-j2\pi t}\right) + \left(a_3 e^{j6\pi t} + a_{-3} e^{-j6\pi t}\right)$$
> - **Par $k = 1$ (linha por linha):**
>   1. Substituímos $a_1 = j$ e $a_{-1} = -j$: $\;j\,e^{j2\pi t} + (-j)\,e^{-j2\pi t}$.
>   2. Trocamos $+j = e^{+j\pi/2}$ e $-j = e^{-j\pi/2}$ (Rosa dos Ventos):
>      $$e^{j\pi/2}\cdot e^{j2\pi t} + e^{-j\pi/2}\cdot e^{-j2\pi t}$$
>   3. Somamos os expoentes de mesma base ($e^A\cdot e^B = e^{A+B}$), colocando $+j$ em evidência no 1º termo e $-j$ em evidência no 2º:
>      $$e^{j2\pi t + j\pi/2} + e^{-j2\pi t - j\pi/2} = e^{+j\left(2\pi t + \frac{\pi}{2}\right)} + e^{-j\left(2\pi t + \frac{\pi}{2}\right)}$$
>   4. Aplicamos Euler ($e^{+j\alpha} + e^{-j\alpha} = 2\cos\alpha$):
>      $$= 2\cos\left(2\pi t + \frac{\pi}{2}\right)$$
> - **Par $k = 3$:** $a_3 = a_{-3} = 1$:
>   $$1\cdot e^{j6\pi t} + 1\cdot e^{-j6\pi t} = 2\cos(6\pi t)$$
>
> Somando os dois pares: $x(t) = 2\cos\left(2\pi t + \frac{\pi}{2}\right) + 2\cos(6\pi t) = -2\operatorname{sen}(2\pi t) + 2\cos(6\pi t)$.

---

- [x] **Questão 7** *(Haykin & Van Veen 2ª ed., Cap. 3, Prob. 3.51(d), pág. 254)*  
Um sinal contínuo periódico real $x(t)$ possui período fundamental $T_0 = 2$ e coeficientes não nulos dados na forma polar:
$$a_3 = a_{-3}^* = e^{-j\pi/4}, \qquad a_4 = a_{-4}^* = 2e^{j\pi/4}$$
Determine $\omega_0$ e expresse $x(t)$ na forma $\displaystyle\sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$.

> [!success]- Conferir Apenas o Gabarito Final (Q7)
> $$\omega_0 = \pi\text{ rad/s}; \qquad x(t) = 2\cos\left(3\pi t - \frac{\pi}{4}\right) + 4\cos\left(4\pi t + \frac{\pi}{4}\right)$$

> [!example]- Ver Resolução Passo a Passo (Q7 — 2 Jeitos + Aviso Anti-Erro!)
> 1. **Frequência fundamental:** $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{2} = \pi\text{ rad/s}$.
> 2. **Tradução da notação $a_k = a_{-k}^* = \text{valor}$:** o asterisco `*` significa *"troque o sinal do $j$"*. Então o enunciado está te dando os dois pares de uma vez:
>    - $a_3 = e^{-j\pi/4}$ e $a_{-3} = e^{+j\pi/4}$
>    - $a_4 = 2e^{+j\pi/4}$ e $a_{-4} = 2e^{-j\pi/4}$
>
> > [!warning] Cuidado! Nunca some $a_3 + a_{-3}$ sozinhos fora da série!
> > Na série temos $a_3 e^{+j3\pi t} + a_{-3} e^{-j3\pi t}$ — cada coeficiente está grudado numa exponencial diferente (igual $5x + 3y$, onde não podemos somar $5+3$). Escolha um dos dois jeitos abaixo:
>
> - **Jeito 1 — Atalho Direto ($2\lvert a_k\rvert\cos(k\omega_0 t + \phi_k)$, olhando só o $a_k$ positivo):**
>   - $k = 3$: $a_3 = 1\cdot e^{-j\pi/4} \implies \lvert a_3\rvert = 1$, $\phi_3 = -\frac{\pi}{4} \implies 2(1)\cos\!\left(3\pi t - \frac{\pi}{4}\right)$.
>   - $k = 4$: $a_4 = 2\cdot e^{+j\pi/4} \implies \lvert a_4\rvert = 2$, $\phi_4 = +\frac{\pi}{4} \implies 2(2)\cos\!\left(4\pi t + \frac{\pi}{4}\right) = 4\cos\!\left(4\pi t + \frac{\pi}{4}\right)$.
> - **Jeito 2 — Abrindo na Série primeiro (e aplicando Euler só no final):**
>   - **Par $k = 3$:**
>     $$e^{-j\pi/4}\cdot e^{+j3\pi t} + e^{+j\pi/4}\cdot e^{-j3\pi t} = e^{+j\left(3\pi t - \frac{\pi}{4}\right)} + e^{-j\left(3\pi t - \frac{\pi}{4}\right)} = 2\cos\!\left(3\pi t - \frac{\pi}{4}\right)$$
>   - **Par $k = 4$:**
>     $$2e^{+j\pi/4}\cdot e^{+j4\pi t} + 2e^{-j\pi/4}\cdot e^{-j4\pi t} = 2\left(e^{+j\left(4\pi t + \frac{\pi}{4}\right)} + e^{-j\left(4\pi t + \frac{\pi}{4}\right)}\right) = 4\cos\!\left(4\pi t + \frac{\pi}{4}\right)$$
>
> 3. **Resposta final:** $x(t) = 2\cos\left(3\pi t - \dfrac{\pi}{4}\right) + 4\cos\left(4\pi t + \dfrac{\pi}{4}\right)$.

> [!important] Hora do Teste Sem Consulta!
> Vá agora resolver os **Exs. 3.1 e 3.21 da 3ª Lista (Questão 5)** numa folha em branco!

---

# Bloco 3 — Simetria Conjugada e Peças da Demonstração

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 3)
> - **Sinal real** ($x = x^*$) $\implies \boxed{a_{-k} = a_k^*}$ e $a_0 \in \mathbb{R}$. Se também for **ímpar**, $a_0 = 0$.
> - **Sinal discreto de período $N$:** $\boxed{a_{k + qN} = a_k}$, onde achamos $q$ e $k$ direto pela fórmula:
>   $$q = \left\lfloor \frac{\text{índice}}{N} \right\rfloor \quad \text{(parte inteira da divisão)} \qquad \text{e} \qquad k = \text{índice} - q\cdot N$$
>   *(onde **$N$** = período fundamental, **$q$** = nº inteiro de voltas completas e **$k$** = índice reduzido entre $0$ e $N - 1$).*
> - **Conjugado de exponencial:** $(a_k e^{+jk\omega_0 t})^* = a_k^* e^{-jk\omega_0 t}$ (troca o sinal do $j$ em cada peça).

> [!info]- Overview Teórico — Como funciona a parada antes de resolver (leia primeiro!)
> **1. Por que no tempo DISCRETO os coeficientes $a_k$ se repetem a cada $N$?**
> No discreto, $n$ só pode ser **inteiro** e $\Omega_0 = \frac{2\pi}{N}$. Ao trocar $k$ por $k + N$ na exponencial:
> $$e^{j(k+N)\frac{2\pi}{N}n} = e^{jk\frac{2\pi}{N}n}\cdot \underbrace{e^{j2\pi n}}_{=\,1\text{ (voltas inteiras!)}}$$
> Ou seja, a harmônica $k+N$ gera exatamente os **mesmos pontos** que a harmônica $k$ — só existem $N$ frequências distintas no tempo discreto; depois a "roda" completa a volta e repete tudo ($\implies a_{k+N} = a_k$). *(No contínuo $t$ não é inteiro, então $e^{j2\pi t} \ne 1$ e os $a_k$ nunca se repetem!)*
>
> **2. Por que todo sinal REAL obedece a $a_{-k} = a_k^*$ (simetria conjugada)?**
> Pense em duas setinhas girando em sentidos opostos: $a_k e^{+jk\omega_0 t}$ (anti-horário) e $a_{-k} e^{-jk\omega_0 t}$ (horário). A soma das duas só fica **100% no eixo real (horizontal, sem sobrar $j$ vertical)** se uma for o espelho exato da outra: mesmo tamanho ($\lvert a_{-k}\rvert = \lvert a_k\rvert$) e ângulo oposto ($\theta_{-k} = -\theta_k$) — que é a própria definição de conjugado ($a_{-k} = a_k^*$). E como $a_0$ não gira nem tem par negativo, ele precisa ser real sozinho ($a_0 = a_0^*$).
>
> **3. Por que um sinal REAL e ÍMPAR tem $a_0 = 0$ e coeficientes imaginários puros?**
> Como $a_0$ é a média em um período e num sinal ímpar cada $+v$ cancela um $-v$ do outro lado, a média dá $a_0 = 0$. Além disso, um sinal real ímpar só se constrói com **senos** (cossenos são pares), e todo seno aberto por Euler carrega $j$ ($\pm\frac{j}{2}$), por isso seus $a_k$ são imaginários puros (como $j, 2j, 3j$ na Q8!).
>
> **4. Como isso amarra as questões do Bloco 3 (Prova Antiga Q1 — 4,5 pts):**
> - **Q8:** treina usar essas 3 propriedades (média nula de sinal ímpar, periodicidade $a_{k \pm mN} = a_k$ e espelho $a_{-k} = a_k^*$).
> - **Q9 (1ª metade da Prova Q1):** prova algebricamente $a_{-k} = a_k^*$ a partir de $x^*(t) = x(t)$ usando a troca de índice $m = -k$ (como o somatório percorre todos os inteiros de $-\infty$ a $+\infty$, inverter o sinal do índice percorre os mesmos inteiros de trás para frente).
> - **Q10 (2ª metade da Prova Q1):** usa $a_{-k} = a_k^*$ para "dobrar" a série ao meio em torno de $k = 0$, fundindo cada par $(+k, -k)$ no cosseno real $2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$.

---

- [x] **Questão 8** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.10, pág. 150 — Gabarito Oficial pág. 554)*  
Seja $x[n]$ um sinal discreto periódico **real e ímpar**, com período fundamental $N = 7$ e coeficientes de Fourier $a_k$. Dado que $a_{15} = j$, $a_{16} = 2j$ e $a_{17} = 3j$, determine $a_0$, $a_{-1}$, $a_{-2}$ e $a_{-3}$.

> [!success]- Conferir Apenas o Gabarito Final (Q8)
> $$a_0 = 0, \qquad a_{-1} = -j, \qquad a_{-2} = -2j, \qquad a_{-3} = -3j$$

> [!example]- Ver Resolução Passo a Passo Detalhada (Q8)
> 1. **Achar $a_0$ (pelo fato de $x[n]$ ser ímpar):**
>    Em um período simétrico de $N = 7$ amostras ($n = -3, -2, -1, 0, 1, 2, 3$), a componente DC é a média:
>    $$a_0 = \frac{1}{7}\Big(x[-3] + x[-2] + x[-1] + x[0] + x[1] + x[2] + x[3]\Big)$$
>    Como $x[n]$ é **ímpar** ($x[-n] = -x[n]$ e $x[0] = 0$), cada par oposto se cancela ($x[-1]+x[1]=0$, $x[-2]+x[2]=0$, $x[-3]+x[3]=0$). Logo:
>    $$a_0 = 0$$
> 2. **Reduzir os índices $15, 16, 17$ pela fórmula $a_{k + qN} = a_k$ (com $N = 7$, $q = \lfloor \text{índice}/7 \rfloor$ e $k = \text{índice} - q\cdot 7$):**
>    - Para $a_{15} = j$: $\; q = \lfloor 15/7 \rfloor = 2 \implies k = 15 - 2\cdot 7 = \mathbf{1} \implies a_1 = a_{15} = j$
>    - Para $a_{16} = 2j$: $\; q = \lfloor 16/7 \rfloor = 2 \implies k = 16 - 2\cdot 7 = \mathbf{2} \implies a_2 = a_{16} = 2j$
>    - Para $a_{17} = 3j$: $\; q = \lfloor 17/7 \rfloor = 2 \implies k = 17 - 2\cdot 7 = \mathbf{3} \implies a_3 = a_{17} = 3j$
> 3. **Achar os negativos $a_{-1}, a_{-2}, a_{-3}$ (pelo fato de $x[n]$ ser real):**
>    Como $x[n]$ é real, vale o espelho conjugado $a_{-k} = a_k^*$ (troca o sinal do $j$):
>    - $a_{-1} = a_1^* = (+j)^* = -j$
>    - $a_{-2} = a_2^* = (+2j)^* = -2j$
>    - $a_{-3} = a_3^* = (+3j)^* = -3j$
>    *(Conferência extra: por $x[n]$ ser ímpar, também vale $a_{-k} = -a_k$, dando os mesmos $-j, -2j, -3j$!)*

---

- [x] **Questão 9** *(Oppenheim 2ª ed., Cap. 3, Seção 3.3, Eq. 3.29, pág. 110 — 1ª Metade da Q1 da Prova)*  
Seja $x(t) = \displaystyle\sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$ um sinal contínuo periódico **real**. Partindo de $x(t) = x^*(t)$:
- **(a)** Aplique o conjugado no somatório e faça a substituição de índice $m = -k$ para provar em 4 linhas que $a_{-k} = a_k^*$.
- **(b)** Faça $k = 0$ nessa igualdade para explicar por que a componente DC $a_0$ é real.

> [!success]- Conferir Apenas o Gabarito Final (Q9)
> - **(a)** $x^*(t) = \sum_{k=-\infty}^{\infty} a_k^* e^{-jk\omega_0 t} \xrightarrow{m=-k} \sum_{m=-\infty}^{\infty} a_{-m}^* e^{jm\omega_0 t} = x(t) \implies a_k = a_{-k}^* \iff a_{-k} = a_k^*$.
> - **(b)** Para $k = 0$, $a_0 = a_0^* \implies \text{Im}\{a_0\} = 0 \implies a_0 \in \mathbb{R}$.

> [!example]- Ver Resolução Passo a Passo Detalhada (Q9)
> 1. **Tirar o conjugado da série original $x(t) = \sum_{k=-\infty}^{+\infty} a_k e^{+jk\omega_0 t}$:**
>    $$x^*(t) = \left(\sum_{k=-\infty}^{+\infty} a_k e^{+jk\omega_0 t}\right)^* = \sum_{k=-\infty}^{+\infty} a_k^* e^{-jk\omega_0 t}$$
>    *(Atenção: aqui o expoente ficou **negativo** $-jk\omega_0 t$, diferente do $+jk\omega_0 t$ de $x(t)$ — por isso ainda NÃO dá para comparar os dois diretamente!)*
>
> 2. **Fazer a troca de índice $m = -k$ (ou seja, $k = -m$) — justamente para voltar o expoente para POSITIVO:**
>    - No expoente: $-j\cdot(\mathbf{-m})\omega_0 t = \mathbf{+jm\omega_0 t}$ *(menos com menos dá mais!)*.
>    - No coeficiente: $a_k^*$ vira $a_{-m}^*$.
>    - **Por que os limites continuam de $-\infty$ a $+\infty$?** Na substituição, $k=-\infty \implies m=+\infty$ e $k=+\infty \implies m=-\infty$ (eles se invertem mesmo!). Porém, diferente de uma integral (que tem $d\tau = -du$), um **somatório** é apenas uma soma de números: somar de $+\infty$ descendo até $-\infty$ dá exatamente o mesmo resultado que somar de $-\infty$ subindo até $+\infty$, sem ganhar nenhum sinal de menos! Logo:
>      $$x^*(t) = \sum_{m=-\infty}^{+\infty} a_{-m}^* e^{+jm\omega_0 t}$$
>
> 3. **Renomear a variável muda do somatório ($m \to k$):**
>    Importante: isso **não** significa dizer "$m = k$"! Pense em programação: $m$ é apenas a variável local de um loop `for` dentro do somatório. O sinal de menos do $m = -k$ já ficou gravado em $a_{-m}^*$ e $+jm\omega_0 t$. Trocar o nome do contador de $m$ para $k$ não muda a soma e serve só para comparar visualmente com $x(t)$ usando a mesma letra:
>
>    $$x^*(t) = \sum_{k=-\infty}^{+\infty} a_{-k}^* e^{+jk\omega_0 t}$$
>
> 4. **Igualar $x(t) = x^*(t)$ termo a termo (pois $x(t)$ é real!):**
>    Como $x(t)$ não tem $j$, temos $x(t) = x^*(t)$. Colocando uma série em cima da outra (agora **ambas com expoente positivo $e^{+jk\omega_0 t}$!**):
>    $$\begin{aligned}
>    x(t)  &= \sum_{k=-\infty}^{+\infty} \mathbf{a_k}\,e^{+jk\omega_0 t} \\
>    x^*(t) &= \sum_{k=-\infty}^{+\infty} \mathbf{a_{-k}^*}\,e^{+jk\omega_0 t}
>    \end{aligned}$$
>    Pela unicidade da Série de Fourier (igual igualar coeficientes de dois polinômios idênticos), quem multiplica $e^{+jk\omega_0 t}$ em cima tem que ser igual a quem multiplica embaixo:
>    $$a_k = a_{-k}^*$$
>    Tirando o conjugado dos dois lados — e lembrando que o duplo conjugado cancela, $(z^*)^* = z$:
>    $$a_k^* = (a_{-k}^*)^* \implies \boxed{a_{-k} = a_k^*}$$
>
> 5. **Item (b) — Caso $k = 0$:** substituindo $k = 0$, obtemos $a_0 = a_0^*$. Como o único número complexo igual ao seu próprio conjugado não tem parte imaginária ($\text{Im}\{a_0\} = 0$), concluímos que **$a_0$ é obrigatoriamente real**.

---

- [x] **Questão 10** *(Oppenheim 2ª ed., Cap. 3, Seção 3.3, Eq. 3.31, pág. 111 — 2ª Metade da Q1 da Prova)*  
Considere um par harmônico conjugado $p_k(t) = a_k e^{jk\omega_0 t} + a_k^* e^{-jk\omega_0 t}$ ($k \ge 1$).
- **(a)** Substitua $a_k = \lvert a_k\rvert e^{j\theta_k}$ e mostre por Euler que $p_k(t) = 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$.
- **(b)** Quebre $\sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$ em $k = 0$, $k \ge 1$ e $k \le -1$ e junte com a Q9 para fechar a demonstração completa da prova!

> [!success]- Conferir Apenas o Gabarito Final (Q10)
> - **(a)** $p_k(t) = \lvert a_k\rvert\big(e^{j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\big) = 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$.
> - **(b)** $x(t) = a_0 + \sum_{k=1}^{+\infty} A_k\cos(k\omega_0 t + \phi_k)$, com $A_k = 2\lvert a_k\rvert$ e $\phi_k = \theta_k$.

> [!example]- Ver Resolução Passo a Passo Detalhada (Q10 — Fechamento da Prova Q1)
> **Item (a) — Simplificar um único par conjugado $p_k(t) = a_k e^{+jk\omega_0 t} + a_k^* e^{-jk\omega_0 t}$:**
> 1. **Passar $a_k$ e $a_k^*$ para forma polar:**
>    Tirar o conjugado mantém o **mesmo módulo** ($\lvert a_k^*\rvert = \lvert a_k\rvert$) e inverte **apenas o sinal do $j$** no expoente:
>    $$a_k = \lvert a_k\rvert e^{+j\theta_k} \qquad \text{e} \qquad a_k^* = \lvert a_k\rvert e^{-j\theta_k}$$
> 2. **Substituir em $p_k(t)$ e colocar $\lvert a_k\rvert$ em evidência:**
>    $$p_k(t) = \lvert a_k\rvert e^{+j\theta_k} e^{+jk\omega_0 t} + \lvert a_k\rvert e^{-j\theta_k} e^{-jk\omega_0 t} = \lvert a_k\rvert \left(e^{+j\theta_k} e^{+jk\omega_0 t} + e^{-j\theta_k} e^{-jk\omega_0 t}\right)$$
> 3. **Somar os expoentes de mesma base ($e^A\cdot e^B = e^{A+B}$):**
>    - 1º termo: $e^{+jk\omega_0 t + j\theta_k} = e^{+j(k\omega_0 t + \theta_k)}$
>    - 2º termo (colocando $-j$ em evidência): $e^{-jk\omega_0 t - j\theta_k} = e^{-j(k\omega_0 t + \theta_k)}$
>    (Detector de erro: os dois parênteses precisam sair **idênticos**! Se não saírem iguais, faltou trocar o sinal do $j$ em $a_k^*$!)
>    $$p_k(t) = \lvert a_k\rvert \left(e^{+j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\right)$$
> 4. **Fechar em cosseno por Euler ($e^{+j\alpha} + e^{-j\alpha} = 2\cos\alpha$):**
>    $$p_k(t) = 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$$
>
> ---
>
> **Item (b) — Montar o sinal inteiro $x(t)$ (objetivo: colar Q9 + Q10(a) para fechar a Prova Antiga Q1!):**
> 1. **Quebrar a reta dos inteiros ($-\infty \dots -1$, $0$, $+1 \dots +\infty$) em 3 pedaços:**
>    Partindo da Série de Fourier $x(t) = \sum_{k=-\infty}^{+\infty} a_k e^{+jk\omega_0 t}$ e lembrando que em $k = 0$ temos $a_0 e^{j0} = a_0$:
>    $$x(t) = a_0 + \sum_{k=1}^{+\infty} a_k e^{+jk\omega_0 t} + \sum_{k=-\infty}^{-1} a_k e^{+jk\omega_0 t}$$
> 2. **Inverter o somatório negativo ($-\infty$ até $-1$) para que ele também vá de $1$ até $+\infty$:**
>    No último somatório, fazemos a troca $m = -k$ (logo $k = -m$):
>    - $k = -1 \implies m = +1$; $\; k = -2 \implies m = +2$; $\; k = -\infty \implies m = +\infty$.
>    - Dentro da soma: $a_k$ vira $a_{-m}$, e $e^{+jk\omega_0 t}$ vira $e^{-jm\omega_0 t}$.
>    $$\sum_{k=-\infty}^{-1} a_k e^{+jk\omega_0 t} = \sum_{m=1}^{+\infty} a_{-m} e^{-jm\omega_0 t}$$
>    Renomeando a variável local do loop ($m \to k$, igual na Q9):
>    $$= \sum_{k=1}^{+\infty} a_{-k} e^{-jk\omega_0 t}$$
> 3. **Juntar os dois somatórios de $1$ até $+\infty$ num só:**
>    $$x(t) = a_0 + \sum_{k=1}^{+\infty} \left(a_k e^{+jk\omega_0 t} + a_{-k} e^{-jk\omega_0 t}\right)$$
> 4. **Encaixar a Q9 ($a_{-k} = a_k^*$ e $a_0$ real) e depois o item (a):**
>    $$x(t) = a_0 + \sum_{k=1}^{+\infty} \underbrace{\left(a_k e^{+jk\omega_0 t} + a_k^* e^{-jk\omega_0 t}\right)}_{=\,p_k(t)\text{ do item (a)}} = a_0 + \sum_{k=1}^{+\infty} 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$$
>    Definindo $A_k = 2\lvert a_k\rvert$ e $\phi_k = \theta_k$:
>    $$\boxed{x(t) = a_0 + \sum_{k=1}^{+\infty} A_k\cos(k\omega_0 t + \phi_k)}$$

> [!important] Hora do Teste Sem Consulta (Vale 4,5 pts da Prova!)
> Pegue uma folha em branco e escreva de uma vez só a **Questão 1 da 3ª Prova Antiga (Lista 3 Q4)** juntando Q9 + Q10!

---

# Bloco 4 — Integrais Diretas de Transformada e Série de Fourier

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 4 — CTFT vs. CTFS)
> **1. Qual ferramenta escolher? (Tradução das siglas):**
> - **CTFT** (*Transformada de Fourier de Tempo Contínuo*) $\longrightarrow$ para sinais contínuos **APERIÓDICOS** (acontecem uma vez só, sem repetir; espectro **contínuo** $X(j\omega)$).
> - **CTFS** (*Série de Fourier de Tempo Contínuo*) $\longrightarrow$ para sinais contínuos **PERIÓDICOS** (repetem a cada $T_0$, com $\omega_0 = \frac{2\pi}{T_0}$; coeficientes **discretos** $a_k$).
>
> **2. Análise vs. Síntese (para NUNCA confundir sinal do expoente!):**
> - **ANÁLISE** = desmontar $x(t)$ para achar o espectro $\longrightarrow$ **sempre expoente NEGATIVO ($e^{-j\dots}$)**:
>   - **CTFT (Análise):** $X(j\omega) = \displaystyle\int_{-\infty}^{+\infty} x(t)\,e^{\mathbf{-}j\omega t}\,dt$ *(integra no tempo inteiro!)*
>   - **CTFS (Análise):** $a_k = \dfrac{1}{T_0}\displaystyle\int_{T_0} x(t)\,e^{\mathbf{-}jk\omega_0 t}\,dt$ *(integra em **1 período** e divide por $T_0$!)*
> - **SÍNTESE** = remontar $x(t)$ a partir do espectro $\longrightarrow$ **sempre expoente POSITIVO ($e^{+j\dots}$)**:
>   - **CTFT (Síntese / Inversa):** $x(t) = \dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{+\infty} X(j\omega)\,e^{\mathbf{+}j\omega t}\,d\omega$
>   - **CTFS (Síntese):** $x(t) = \displaystyle\sum_{k=-\infty}^{+\infty} a_k\,e^{\mathbf{+}jk\omega_0 t}$
>
> **3. As 4 ferramentas de cálculo que resolvem TODAS as integrais deste bloco:**
> - **Regra anti-divisão-por-zero:** calcule **sempre** $\omega = 0$ (na CTFT) ou $k = 0$ (na CTFS) **SEPARADO** antes de integrar (substituindo $e^0 = 1$)!
> - **Integral única:** $\displaystyle\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$ ($c \ne 0$; em particular, $\int e^{-j\alpha t}\,dt = \dfrac{e^{-j\alpha t}}{-j\alpha}$).
> - **Impulso e Infinito:** $\displaystyle\int_{-\infty}^{\infty} \delta(t - t_0)\,e^{-j\omega t}\,dt = e^{-j\omega t_0}$ *(o impulso substitui $t$ por $t_0$!)*; e se $a > 0$, $\displaystyle\lim_{t\to+\infty} e^{-(a + j\omega)t} = 0$ *(pois o módulo é $e^{-at}\cdot 1 \to 0$!)*.
> - **Fechamento por Euler e múltiplos de $\pi$:**
>   $$e^{+j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta, \qquad e^{-j\theta} - e^{+j\theta} = -2j\operatorname{sen}\theta, \qquad e^{\pm j2\pi k} = 1, \qquad e^{\pm j\pi k} = (-1)^k$$

> [!info]- Overview Teórico — Como tudo se conecta neste bloco (Prova Q2 = 5,5 pts!)
> - **Por que usamos ANÁLISE aqui (e não Euler como no Bloco 1)?**
>   No Bloco 1, os sinais já eram senos/cossenos prontos. Agora, temos impulsos, exponenciais decrescentes, pulsos retangulares e ondas quadradas (com "quinas" e degraus!). Não dá para abrir por Euler direto — então usamos a **equação de Análise** (integral com $e^{-j\dots}$) para extrair o espectro.
> - **Por que separar $\omega = 0$ (ou $k = 0$) antes de integrar?**
>   Porque ao integrar $e^{-j\omega t}$ (ou $e^{-jk\omega_0 t}$), o parâmetro $\omega$ (ou $k$) vai parar no **denominador** ($\frac{e^{-j\omega t}}{-j\omega}$). Se $\omega = 0$ ou $k = 0$, você cairia em $\frac{0}{0}$! Fazendo separado, $e^0 = 1$ e a integral vira só a **área simples** do sinal.
> - **A Ponte Mágica entre CTFT e CTFS (usada na Q12 $\to$ Q13 e na Prova Q2):**
>   Compare as duas integrais de análise para um pulso de largura $T$ centrado na origem:
>   $$X(j\omega) = \int_{-T/2}^{+T/2} x(t)\,e^{-j\omega t}\,dt \qquad \text{vs.} \qquad a_k = \frac{1}{T_0}\int_{-T/2}^{+T/2} x(t)\,e^{-j(k\omega_0)t}\,dt$$
>   É **literalmente a mesma integral**, só trocando $\omega$ por $k\omega_0$ e multiplicando por $\frac{1}{T_0}$ fora $\implies \boxed{a_k = \dfrac{1}{T_0}X(jk\omega_0)}$! Na prova, faça as duas integrais separadas (para nota total) e use essa ponte para conferir em 5 segundos!
> - **Mapa das 4 questões deste bloco:**
>   - **Q11:** aquecimento rápido de CTFT (filtragem do impulso $\delta$ e integral de exponencial até $+\infty$).
>   - **Q12 e Q13:** versão com números redondos ($[-1, 1]$ e $T_0 = 4$) da **Questão 2 da Prova Antiga / Lista 3 Q3**.
>   - **Q14:** versão com números inteiros ($+1$ e $-1$, $T_0 = 8$) da onda quadrada do **Ex. 3.4 da Lista 3**.

---

- [x] **Questão 11** *(Oppenheim 2ª ed., Cap. 4, Prob. 4.2(a) e Prob. 4.1(a), pág. 194 — Gabarito Oficial pág. 555)*  
Use diretamente a integral de análise da Transformada de Fourier para calcular $X(j\omega)$ e $\lvert X(j\omega)\rvert$ de:
- **(a)** $x_1(t) = \delta(t + 1) + \delta(t - 1)$
- **(b)** $x_2(t) = e^{-2(t - 1)}u(t - 1)$

> [!success]- Conferir Apenas o Gabarito Final (Q11)
> - **(a)** $X_1(j\omega) = 2\cos(\omega)$ e $\lvert X_1(j\omega)\rvert = 2\lvert\cos(\omega)\rvert$.
> - **(b)** $X_2(j\omega) = \dfrac{e^{-j\omega}}{2 + j\omega}$ e $\lvert X_2(j\omega)\rvert = \dfrac{1}{\sqrt{4 + \omega^2}}$.

> [!example]- Ver Resolução Passo a Passo (Q11)
> - **(a)** Pela propriedade da amostragem do impulso ($\int \delta(t - t_0)e^{-j\omega t}dt = e^{-j\omega t_0}$):
>   $$X_1(j\omega) = e^{-j\omega(-1)} + e^{-j\omega(1)} = e^{j\omega} + e^{-j\omega} = 2\cos(\omega) \implies \lvert X_1(j\omega)\rvert = 2\lvert\cos(\omega)\rvert$$
> - **(b) Passo a passo completo da integração:**
>   1. **Ajustar os limites pelo degrau $u(t - 1)$:** como $u(t - 1) = 0$ para $t < 1$ e $1$ para $t \ge 1$, a integral começa em $t = 1$:
>      $$X_2(j\omega) = \int_{1}^{+\infty} e^{-2(t - 1)}e^{-j\omega t}\,dt$$
>   2. **Abrir $-2(t-1) = -2t + 2$ e tirar a constante $e^2$ para fora:**
>      $$e^{-2t + 2} = e^2\cdot e^{-2t} \implies X_2(j\omega) = e^2 \int_{1}^{+\infty} e^{-2t}e^{-j\omega t}\,dt$$
>   3. **Juntar as exponenciais de $t$ numa única base ($e^A\cdot e^B = e^{A+B}$):**
>      $$X_2(j\omega) = e^2 \int_{1}^{+\infty} e^{-(2 + j\omega)t}\,dt$$
>   4. **Integrar com $\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$** (aqui $c = -(2 + j\omega)$):
>      $$X_2(j\omega) = e^2 \left[\frac{e^{-(2 + j\omega)t}}{-(2 + j\omega)}\right]_{1}^{+\infty}$$
>   5. **Avaliar $(\text{limite superior}) - (\text{limite inferior})$:**
>      - Em $t \to +\infty$: $\lvert e^{-(2+j\omega)t}\rvert = e^{-2t}\cdot\lvert e^{-j\omega t}\rvert = e^{-2t}\cdot 1 \to 0$ (zera!).
>      - Em $t = 1$: $\dfrac{e^{-(2+j\omega)\cdot 1}}{-(2+j\omega)} = \dfrac{e^{-2 - j\omega}}{-(2+j\omega)}$.
>      Subtraindo (menos com menos vira mais):
>      $$X_2(j\omega) = e^2\left(0 - \frac{e^{-2 - j\omega}}{-(2 + j\omega)}\right) = e^2\cdot\frac{e^{-2}\cdot e^{-j\omega}}{2 + j\omega}$$
>   6. **Cancelar $e^2\cdot e^{-2} = e^0 = 1$:**
>      $$X_2(j\omega) = \frac{e^{-j\omega}}{2 + j\omega}$$
>   7. **Magnitude:** como $\lvert e^{-j\omega}\rvert = 1$ e $\lvert 2 + j\omega\rvert = \sqrt{2^2 + \omega^2}$:
>      $$\lvert X_2(j\omega)\rvert = \frac{\lvert e^{-j\omega}\rvert}{\lvert 2 + j\omega\rvert} = \frac{1}{\sqrt{4 + \omega^2}}$$

---

- [x] **Questão 12** *(Oppenheim 2ª ed., Cap. 4, Exemplo 4.4, pág. 170 / Haykin Prob. 3.62, pág. 255)*  
Considere o pulso retangular aperiódico $x(t) = 1$ para $-1 \le t \le 1$ (e $0$ fora).
- **(a)** Calcule $X(j0)$.
- **(b)** Calcule $X(j\omega)$ para $\omega \ne 0$.
- **(c)** Ache os zeros de $\lvert X(j\omega)\rvert$ e o valor da fase $\measuredangle X(j\omega)$ em $(-\pi, \pi)$ e em $(\pi, 2\pi)$.

> [!success]- Conferir Apenas o Gabarito Final (Q12)
> - **(a)** $X(j0) = 2$.
> - **(b)** $X(j\omega) = \dfrac{2\operatorname{sen}(\omega)}{\omega}$.
> - **(c)** Zeros em $\omega = m\pi$ ($m = \pm 1, \pm 2, \dots$); fase $0$ em $(-\pi, \pi)$ e $\pm\pi$ em $(\pi, 2\pi)$.

> [!example]- Ver Resolução Passo a Passo (Q12)
> - **(a)** $X(j0) = \int_{-1}^{1} 1\,dt = 2$.
> - **(b)** $X(j\omega) = \int_{-1}^{1} e^{-j\omega t}\,dt = \left[\frac{e^{-j\omega t}}{-j\omega}\right]_{-1}^{1} = \frac{e^{j\omega} - e^{-j\omega}}{j\omega} = \frac{2j\operatorname{sen}(\omega)}{j\omega} = \frac{2\operatorname{sen}(\omega)}{\omega}$.
> - **(c) Zeros de $\lvert X(j\omega)\rvert$ e Fase em cada intervalo (passo a passo):**
>   1. **O que significa achar os zeros?** É descobrir para quais frequências $\omega$ a curva toca o eixo horizontal ($\lvert X(j\omega)\rvert = 0$). Esses pontos definem a largura dos lóbulos na magnitude e exatamente onde ocorrem os saltos de $\pi$ na fase!
>   2. **Cálculo dos zeros ($\omega \ne 0$):** uma fração $\dfrac{2\operatorname{sen}(\omega)}{\omega}$ só zera quando o numerador zera:
>      $$2\operatorname{sen}(\omega) = 0 \iff \operatorname{sen}(\omega) = 0 \iff \omega = m\pi, \quad m = \pm 1, \pm 2, \pm 3, \dots$$
>      *(Atenção: **excluímos $m = 0$** porque em $\omega = 0$ o denominador também zeraria, e já calculamos no item (a) que $X(j0) = 2 \ne 0$!)*
>   3. **Como achar a fase nos intervalos $(-\pi, \pi)$ e $(\pi, 2\pi)$ (sem pular nada!):**
>      - **Por que existe fase se não tem $j$ nem $e^{j\theta}$ escrito?** Todo número real pode ser escrito na forma polar $(\text{módulo} \ge 0)\cdot e^{j\cdot\text{fase}}$:
>        - Se o resultado for **positivo** ($+A$): $+A = A\cdot(+1) = A\,e^{j\mathbf{0}} \implies \textbf{fase} = \mathbf{0}$.
>        - Se o resultado for **negativo** ($-A$): como $e^{\pm j\pi} = \cos(\pm 180^\circ) + j\operatorname{sen}(\pm 180^\circ) = -1$, trocamos $-1$ por $e^{\pm j\pi}$ $\implies -A = A\cdot(-1) = A\,e^{\pm j\mathbf{\pi}} \implies \textbf{fase} = \mathbf{\pm\pi}$ *(girar $+180^\circ$ ou $-180^\circ$ cai no mesmo ponto à esquerda!)*.
>      - **Como sabemos o sinal de $\omega$?** $\omega$ é apenas o número na reta numérica (eixo horizontal): **à direita do $0$** é positivo ($\omega > 0$) e **à esquerda do $0$** é negativo ($\omega < 0$).
>      - **Por que testar só $1$ ponto no intervalo?** Como $X(j\omega) = \dfrac{2\operatorname{sen}(\omega)}{\omega}$ só cruza o zero em $\pm\pi, \pm 2\pi, \dots$, dentro de cada intervalo o sinal nunca muda. Testando com números concretos (usando $\frac{\pi}{2} \approx 1{,}57$ e $\frac{3\pi}{2} \approx 4{,}71$):
>        - **Trecho $(0, +\pi)$** (ex.: $\omega = +\frac{\pi}{2} \approx +1{,}57$): $\operatorname{sen}(+90^\circ) = +1$ ($+$) e $\omega = +1{,}57$ ($+$) $\implies \dfrac{2(+1)}{+1{,}57} \approx +1{,}27 = 1{,}27\,e^{j\mathbf{0}} \implies \textbf{fase} = \mathbf{0}$.
>        - **Trecho $(-\pi, 0)$** (ex.: $\omega = -\frac{\pi}{2} \approx -1{,}57$): $\operatorname{sen}(-90^\circ) = -1$ ($-$) e $\omega = -1{,}57$ ($-$) $\implies \dfrac{2(-1)}{-1{,}57} \approx +1{,}27 = 1{,}27\,e^{j\mathbf{0}} \implies \textbf{fase} = \mathbf{0}$ *(menos dividido por menos dá mais!)*.
>        - *(Juntando os dois, em todo o intervalo **$(-\pi, \pi)$** o resultado é positivo, logo **$\measuredangle X(j\omega) = 0$**!)*
>        - **Trecho $(+\pi, +2\pi)$** (ex.: $\omega = +\frac{3\pi}{2} \approx +4{,}71$): $\operatorname{sen}(+270^\circ) = -1$ ($-$) e $\omega = +4{,}71$ ($+$) $\implies \dfrac{2(-1)}{+4{,}71} \approx -0{,}42 = 0{,}42\,e^{\pm j\mathbf{\pi}} \implies \textbf{fase} = \mathbf{\pm\pi}$ *(menos dividido por mais dá menos!)*.
>      - **Atalho "bate-olho" para a prova:** em funções do tipo $\text{sinc}$ (sem $j$ sobrando), o lóbulo central $(-\pi, \pi)$ tem fase **$0$** (pois o pico $X(j0) > 0$), e a cada zero que cruza a fase apenas alterna como um interruptor: **$0 \to \pm\pi \to 0 \to \pm\pi \dots$**!

---

- [x] **Questão 13** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.5, pág. 114)*  
Torne o pulso da Questão 12 ($x(t) = 1$ para $\lvert t\rvert < 1$) **periódico** com período $T_0 = 4\text{ s}$.
- **(a)** Calcule $\omega_0$ e $a_0$.
- **(b)** Calcule $a_k$ ($k \ne 0$) pela integral de análise da Série de Fourier.
- **(c)** Confira sua resposta aplicando $a_k = \dfrac{1}{T_0}X(jk\omega_0)$ no resultado da Questão 12.

> [!success]- Conferir Apenas o Gabarito Final (Q13)
> - **(a)** $\omega_0 = \dfrac{\pi}{2}\text{ rad/s}$ e $a_0 = \dfrac{1}{2}$.
> - **(b)** $a_k = \dfrac{\operatorname{sen}(k\pi/2)}{k\pi}$ ($k \ne 0$).
> - **(c)** $\dfrac{1}{4}X\left(j\dfrac{k\pi}{2}\right) = \dfrac{1}{4}\cdot\dfrac{2\operatorname{sen}(k\pi/2)}{k\pi/2} = \dfrac{\operatorname{sen}(k\pi/2)}{k\pi}$ (idêntico!).

> [!example]- Ver Resolução Passo a Passo (Q13)
> - **(a) Frequência fundamental e $a_0$:**
>   - Frequência fundamental: $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{4} = \dfrac{\pi}{2}\text{ rad/s}$.
>   - Para $a_0$ ($k = 0$), aplicamos a equação de análise da Série de Fourier com o fator $\frac{1}{T_0} = \frac{1}{4}$ já multiplicando fora da integral. Dentro de um período $[-2, 2]$, o pulso só vale $1$ em $[-1, 1]$ (no resto é $0$), logo os limites reduzem para $[-1, 1]$:
>     $$a_0 = \frac{1}{4}\int_{-2}^{2} x_p(t)\,dt = \frac{1}{4}\int_{-1}^{1} 1\,dt = \frac{1}{4}\Big[\,t\,\Big]_{-1}^{+1} = \frac{1}{4}\big[(+1) - (-1)\big] = \frac{1}{4}\cdot 2 = \frac{1}{2}$$
> - **(b) Coeficientes $a_k$ ($k \ne 0$) em câmera lenta (6 passos):**
>   1. **Montar a integral** ($T_0 = 4$, $\omega_0 = \frac{\pi}{2}$, limites $[-1, 1]$):
>      $$a_k = \frac{1}{4}\int_{-1}^{1} 1\cdot e^{-jk\frac{\pi}{2}t}\,dt$$
>      Tudo que multiplica $t$ no expoente é a constante $c = -jk\frac{\pi}{2}$.
>   2. **Integrar usando $\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$** *(é **daqui** que nasce o sinal de menos no denominador!)*:
>      $$a_k = \frac{1}{4}\left[\frac{e^{-jk\frac{\pi}{2}t}}{-jk\frac{\pi}{2}}\right]_{-1}^{+1}$$
>   3. **Substituir $(\text{limite superior } t = +1) - (\text{limite inferior } t = -1)$:**
>      - Em $t = +1$: o expoente fica $-jk\frac{\pi}{2}\cdot(+1) = -jk\frac{\pi}{2}$.
>      - Em $t = -1$: o expoente fica $-jk\frac{\pi}{2}\cdot(-1) = +jk\frac{\pi}{2}$ *(menos $\times$ menos $=$ mais!)*.
>      $$a_k = \frac{1}{4}\cdot\frac{e^{-jk\frac{\pi}{2}} - e^{+jk\frac{\pi}{2}}}{-jk\frac{\pi}{2}}$$
>   4. **Sumir com o sinal de menos do denominador (multiplicar em cima e embaixo por $-1$):**
>      Isso resolve **duas coisas de uma vez**: transforma $-jk\frac{\pi}{2}$ em $+jk\frac{\pi}{2}$ embaixo e **inverte a subtração em cima** para deixar no formato exato de Euler ($e^{+j\theta} - e^{-j\theta}$):
>      $$a_k = \frac{1}{4}\cdot\frac{e^{+jk\frac{\pi}{2}} - e^{-jk\frac{\pi}{2}}}{jk\frac{\pi}{2}}$$
>   5. **Aplicar Euler ($e^{+j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta$) e cortar $j$ com $j$:**
>      $$a_k = \frac{1}{4}\cdot\frac{2j\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{jk\frac{\pi}{2}} = \frac{1}{4}\cdot\frac{2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{\frac{k\pi}{2}}$$
>   6. **Simplificar a divisão de frações:** dividir por $\frac{k\pi}{2}$ é o mesmo que multiplicar pelo inverso $\frac{2}{k\pi}$ (o $2$ "sobe" multiplicando o $2$ de cima, vira $4$ e corta com o $4$ de fora):
>      $$a_k = \frac{1}{4}\cdot 2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)\cdot\frac{2}{k\pi} = \frac{1}{4}\cdot\frac{4\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi} = \frac{\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi}$$
> - **(c) Conferência pelo macete $a_k = \dfrac{1}{T_0}X(jk\omega_0)$ (sem fazer integral!):**
>   - **Cuidado com a notação $X(j\omega)$ vs. $X(jk\omega_0)$:** o $j$ faz parte da "moldura" do parêntese (lembrando que Fourier é Laplace em $s = j\omega$), então a variável de entrada de verdade é só o que vem **depois do $j$**. Quando escrevemos $X(jk\omega_0)$, o $j$ já casa com o $j$ de $X(j\omega)$ — basta **trocar todo $\omega$ por $k\omega_0$** *(ex.: se fosse $X(j\cdot 5)$, trocaríamos $\omega$ por $5$)*.
>   - **Passo 1 — Pegar a resposta da Q12:** $X(j\omega) = \dfrac{2\operatorname{sen}(\omega)}{\omega}$.
>   - **Passo 2 — Trocar todo $\omega$ por $k\omega_0 = \dfrac{k\pi}{2}$:**
>     $$X\!\left(j\frac{k\pi}{2}\right) = \frac{2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{\frac{k\pi}{2}}$$
>   - **Passo 3 — Multiplicar por $\dfrac{1}{T_0} = \dfrac{1}{4}$ e simplificar a fração:**
>     $$a_k = \frac{1}{4}\,X\!\left(j\frac{k\pi}{2}\right) = \frac{1}{4}\cdot\frac{2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{\frac{k\pi}{2}} = \frac{1}{4}\cdot 2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)\cdot\frac{2}{k\pi} = \frac{1}{4}\cdot\frac{4\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi} = \frac{\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi}$$
>   - **Bateu 100%** com o item (b)! *(E vale até para $k = 0$: pela Q12, $X(j0) = 2 \implies a_0 = \frac{1}{4}\cdot 2 = \frac{1}{2}$, igual ao item (a)!)*

---

- [x] **Questão 14** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.13 [etapa da série], pág. 150)*  
Use a integral de análise para calcular $a_k$ ($a_0$, $k$ par e $k$ ímpar) da onda quadrada de período $T_0 = 8$:
$$x(t) = \begin{cases} 1, & 0 \le t < 4 \\ -1, & 4 \le t < 8 \end{cases}$$

> [!success]- Conferir Apenas o Gabarito Final (Q14)
> $$a_k = \frac{1 - (-1)^k}{jk\pi} = \begin{cases} 0, & k \text{ par (incluindo } a_0 = 0\text{)} \\[4pt] \dfrac{2}{jk\pi} = -\dfrac{2j}{k\pi}, & k \text{ ímpar} \end{cases}$$

> [!example]- Ver Resolução Passo a Passo (Q14)
> 1. **Frequência fundamental:** $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{8} = \dfrac{\pi}{4}\text{ rad/s}$.
> 2. **Caso $k = 0$ ($a_0$ — valor médio no período):** sempre **somamos** os dois trechos ($[0, 4]$ e $[4, 8]$) e substituímos $x(t) = +1$ no primeiro e $x(t) = -1$ no segundo:
>    $$a_0 = \frac{1}{8}\left(\int_{0}^{4} (+1)\,dt + \int_{4}^{8} (-1)\,dt\right) = \frac{1}{8}\Big(\big[\,t\,\big]_{0}^{4} - \big[\,t\,\big]_{4}^{8}\Big) = \frac{1}{8}\big[(4 - 0) - (8 - 4)\big] = \frac{1}{8}(4 - 4) = 0$$
>    *(Faz sentido: metade do tempo vale $+1$ e metade vale $-1$, então a média é $0$!)*
> 3. **Caso $k \ne 0$ — Montar a integral quebrando nos 2 trechos:** somamos as duas integrais e puxamos o $(-1)$ de $x(t)$ para fora da segunda *(é **daí** que nasce o sinal de menos entre elas!)*:
>    $$a_k = \frac{1}{8}\left(\int_{0}^{4} (+1)\,e^{-jk\frac{\pi}{4}t}\,dt + \int_{4}^{8} (-1)\,e^{-jk\frac{\pi}{4}t}\,dt\right) = \frac{1}{8}\left(\int_{0}^{4} e^{-jk\frac{\pi}{4}t}\,dt - \int_{4}^{8} e^{-jk\frac{\pi}{4}t}\,dt\right)$$
> 4. **Integrar os dois termos com $\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$** (constante $c = -jk\frac{\pi}{4}$):
>    $$a_k = \frac{1}{8}\left(\left[\frac{e^{-jk\frac{\pi}{4}t}}{-jk\frac{\pi}{4}}\right]_{0}^{4} - \left[\frac{e^{-jk\frac{\pi}{4}t}}{-jk\frac{\pi}{4}}\right]_{4}^{8}\right)$$
> 5. **Puxar o denominador comum $-jk\frac{\pi}{4}$ para fora junto com o $8$:**
>    $$8\cdot\left(-jk\frac{\pi}{4}\right) = -jk\cdot\frac{8\pi}{4} = -j2k\pi$$
>    Logo:
>    $$a_k = \frac{1}{-j2k\pi}\left(\Big[e^{-jk\frac{\pi}{4}t}\Big]_{0}^{4} - \Big[e^{-jk\frac{\pi}{4}t}\Big]_{4}^{8}\right)$$
> 6. **Substituir $(\text{limite superior}) - (\text{limite inferior})$ em cada colchete:**
>    - **1º colchete ($t = 4$ menos $t = 0$):** em $t = 4$, $-jk\frac{\pi}{4}\cdot 4 = -jk\pi$; em $t = 0$, $e^{0} = 1$ $\implies \left(e^{-jk\pi} - 1\right)$.
>    - **2º colchete ($t = 8$ menos $t = 4$):** em $t = 8$, $-jk\frac{\pi}{4}\cdot 8 = -j2k\pi$; em $t = 4$, $-jk\pi$ $\implies \left(e^{-j2k\pi} - e^{-jk\pi}\right)$.
>    $$a_k = \frac{1}{-j2k\pi}\Big[\left(e^{-jk\pi} - 1\right) - \left(e^{-j2k\pi} - e^{-jk\pi}\right)\Big]$$
> 7. **Avaliar na Rosa dos Ventos (para $k$ inteiro):**
>    - $e^{-j2k\pi} = \mathbf{1}$ *(voltas completas de $360^\circ$ sempre caem no $+1$)*.
>    - $e^{-jk\pi} = \mathbf{(-1)^k}$ *(meias-voltas de $180^\circ$: $+1$ se $k$ par, $-1$ se $k$ ímpar)*.
>    Substituindo e distribuindo o sinal de menos do 2º parêntese:
>    $$a_k = \frac{1}{-j2k\pi}\Big[\big((-1)^k - 1\big) - \big(1 - (-1)^k\big)\Big] = \frac{1}{-j2k\pi}\Big[(-1)^k - 1 - 1 + (-1)^k\Big] = \frac{2\big((-1)^k - 1\big)}{-j2k\pi}$$
> 8. **Cortar o $2$ e multiplicar em cima e embaixo por $-1$** *(tira o menos do denominador e inverte a subtração em cima)*:
>    $$a_k = \frac{(-1)^k - 1}{-jk\pi} = \frac{1 - (-1)^k}{jk\pi}$$
> 9. **Separar $k$ par e $k$ ímpar:**
>    - **$k$ par:** $(-1)^k = +1 \implies 1 - 1 = 0 \implies a_k = \mathbf{0}$ *(incluindo $a_0 = 0$)*.
>    - **$k$ ímpar:** $(-1)^k = -1 \implies 1 - (-1) = 2 \implies a_k = \dfrac{2}{jk\pi} = -\dfrac{2j}{k\pi}$ *(usando $\frac{1}{j} = -j$)*.

> [!important] Hora do Teste Sem Consulta (Vale 5,5 pts da Prova!)
> Agora vá direto resolver a **Questão 2 da 3ª Prova Antiga (Lista 3 Q3)** e o **Ex. 3.4 da Lista 3** numa folha em branco!

---

# Bloco 5 — Resposta em Frequência Discreta (Poucas Amostras e PG)

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 5)
> - **DTFT vs. Resposta em Frequência (mesma fórmula, só muda a letra!):**
>   - Sinal $x[n] \longrightarrow$ **DTFT:** $X(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{\infty} x[n]e^{-j\Omega n}$
>   - Sistema $h[n] \longrightarrow$ **Resposta em Frequência:** $H(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{\infty} h[n]e^{-j\Omega n}$
>   - *(Atenção: quando $n < 0$, o expoente $-j\Omega n$ fica **positivo**! E toda DTFT é **periódica em $\Omega$ com período $2\pi$**.)*
> - **PG Finita (começando em $n = 0$ OU em qualquer $n = a$!):**
>   $$\sum_{n=0}^{N-1} r^n = \frac{1 - r^N}{1 - r} \qquad\text{e, no caso geral:}\qquad \sum_{n=a}^{b} r^n = r^a\cdot\frac{1 - r^N}{1 - r} \qquad (r \ne 1)$$
>   - **$r^a$** = **primeiro termo** da soma *(quando começa em $a = 0$, $r^0 = 1$ e vira a fórmula curta!)*.
>   - **$N = b - a + 1$** = **quantidade de termos** *(ex.: de $n = 2$ até $n = 5$ são $5 - 2 + 1 = 4$ termos — não confundir com período!)*.
>   - **Caso $r = 1$ ($\Omega = 0$):** a fórmula da PG dá $0/0$! Volte ao somatório original com $e^{0} = 1$ e apenas some as amostras: $H(e^{j0}) = \sum h[n]$.
> - **Macete da Metade do Expoente:** $1 - e^{-j\theta} = e^{-j\theta/2}\cdot 2j\operatorname{sen}\!\left(\dfrac{\theta}{2}\right)$.

---

- [x] **Questão 15** *(Oppenheim 2ª ed., Cap. 5, Prob. 5.2(a,b), pág. 231 — Gabarito Oficial pág. 556)*  
Calcule pela definição $X(e^{j\Omega})$ e a magnitude $\lvert X(e^{j\Omega})\rvert$ para:
- **(a)** $x_1[n] = \delta[n - 1] + \delta[n + 1]$
- **(b)** $x_2[n] = \delta[n + 2] - \delta[n - 2]$

> [!success]- Conferir Apenas o Gabarito Final (Q15)
> - **(a)** $X_1(e^{j\Omega}) = 2\cos(\Omega)$ e $\lvert X_1(e^{j\Omega})\rvert = 2\lvert\cos(\Omega)\rvert$.
> - **(b)** $X_2(e^{j\Omega}) = 2j\operatorname{sen}(2\Omega)$ e $\lvert X_2(e^{j\Omega})\rvert = 2\lvert\operatorname{sen}(2\Omega)\rvert$.

> [!example]- Ver Resolução Passo a Passo (Q15)
> - **(a)** Amostras não nulas em $n = -1$ e $n = +1$: $X_1(e^{j\Omega}) = e^{j\Omega} + e^{-j\Omega} = 2\cos(\Omega)$.
> - **(b)** Vale $+1$ em $n = -2$ e $-1$ em $n = +2$: $X_2(e^{j\Omega}) = e^{j2\Omega} - e^{-j2\Omega} = 2j\operatorname{sen}(2\Omega)$.

---

- [x] **Questão 16** *(Oppenheim 2ª ed., Cap. 3, Seção 3.9.2 & Haykin Prob. 3.52(f) reduzido, pág. 254)*  
Calcule $H(e^{j\Omega})$ abrindo o somatório e agrupando pares simétricos para:
- **(a)** $h_a[n] = 1$ para $-1 \le n \le 1$ (e $0$ fora).
- **(b)** $h_b[-2] = 1$, $h_b[-1] = 1$, $h_b[0] = 0$, $h_b[1] = -1$, $h_b[2] = -1$ (e $0$ fora).

> [!success]- Conferir Apenas o Gabarito Final (Q16)
> - **(a)** $H_a(e^{j\Omega}) = 1 + 2\cos(\Omega)$.
> - **(b)** $H_b(e^{j\Omega}) = 2j\big[\operatorname{sen}(\Omega) + \operatorname{sen}(2\Omega)\big]$.

> [!example]- Ver Resolução Passo a Passo (Q16)
> - **(a)** $H_a(e^{j\Omega}) = e^{j\Omega} + 1 + e^{-j\Omega} = 1 + 2\cos(\Omega)$.
> - **(b)** $H_b(e^{j\Omega}) = e^{j2\Omega} + e^{j\Omega} - e^{-j\Omega} - e^{-j2\Omega} = (e^{j\Omega} - e^{-j\Omega}) + (e^{j2\Omega} - e^{-j2\Omega}) = 2j\big[\operatorname{sen}(\Omega) + \operatorname{sen}(2\Omega)\big]$.

---

- [x] **Questão 17** *(Oppenheim 2ª ed., Cap. 5, Prob. 5.21(a), pág. 233 — adaptado com etapa inicial em $n = 0$)*  
Considere $h_1[n] = 1$ para $0 \le n \le 3$ ($0$ fora, ou seja, $N = 4$).
- **(a)** Calcule $H_1(e^{j0})$.
- **(b)** Use soma de PG finita + metade do expoente para escrever $H_1(e^{j\Omega})$ na forma $e^{-j\alpha\Omega}\dfrac{\operatorname{sen}(\cdot)}{\operatorname{sen}(\cdot)}$.
- **(c)** Determine $\lvert H_1(e^{j\Omega})\rvert$, os zeros em $[-\pi, \pi]$ e a inclinação da fase.
- **(d)** Calcule $X(e^{j\Omega})$ para $x[n] = u[n - 2] - u[n - 6]$ ($1$ em $2 \le n \le 5$).

> [!success]- Conferir Apenas o Gabarito Final (Q17)
> - **(a)** $H_1(e^{j0}) = 4$.
> - **(b)** $H_1(e^{j\Omega}) = e^{-j\frac{3}{2}\Omega}\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$.
> - **(c)** $\lvert H_1\rvert = \left\lvert\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}\right\rvert$, zeros em $\pm\dfrac{\pi}{2}$ e $\pm\pi$, inclinação $-\dfrac{3}{2}$.
> - **(d)** $X(e^{j\Omega}) = e^{-j\frac{7}{2}\Omega}\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$.

> [!example]- Ver Resolução Passo a Passo (Q17)
> - **(a)** $H_1(e^{j0}) = \sum_{n=0}^{3} 1 = 4$.
> - **(b)** $\sum_{n=0}^{3} (e^{-j\Omega})^n = \frac{1 - e^{-j4\Omega}}{1 - e^{-j\Omega}} = \frac{e^{-j2\Omega}\cdot 2j\operatorname{sen}(2\Omega)}{e^{-j\Omega/2}\cdot 2j\operatorname{sen}(\Omega/2)} = e^{-j\frac{3}{2}\Omega}\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$.
> - **(c)** Zeros: $2\Omega = m\pi \implies \Omega = \pm\frac{\pi}{2}, \pm\pi$. Inclinação da fase: $-\frac{3}{2}$.
> - **(d)** Pela **PG geral** ($a = 2$, $b = 5$, $N = 5 - 2 + 1 = 4$, $r = e^{-j\Omega}$, primeiro termo $r^2 = e^{-j2\Omega}$):
>   $$X(e^{j\Omega}) = \sum_{n=2}^{5} (e^{-j\Omega})^n = e^{-j2\Omega}\cdot\frac{1 - e^{-j4\Omega}}{1 - e^{-j\Omega}} = e^{-j2\Omega}\cdot\underbrace{e^{-j\frac{3}{2}\Omega}\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}}_{H_1(e^{j\Omega})\text{ da 17(b)}} = e^{-j\frac{7}{2}\Omega}\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$$
>   *(Somando os expoentes: $-2 - \frac{3}{2} = -\frac{7}{2}$! Também sai em 1 linha pela propriedade de deslocamento: $x[n] = h_1[n - 2] \implies X(e^{j\Omega}) = e^{-j2\Omega}H_1(e^{j\Omega})$.)*

> [!important] Hora do Teste Sem Consulta!
> Vá agora resolver a **Questão 6 (Ex. 3.38)** e a **Questão 2 ($N$ genérico)** da **3ª Lista**!

---

# Bloco 6 — Sistemas LIT com Entrada Senoidal e Periódica

> [!tip] Caixa de Ferramentas Mecânicas (Bloco 6)
> - **Como funciona um sistema LIT com entrada senoidal (intuição):** quando entra um cosseno $\cos(\omega_0 t + \phi_0)$ num sistema LIT real, a saída é o **mesmo cosseno na mesma frequência $\omega_0$** — o sistema só **multiplica a amplitude** por $\lvert H(j\omega_0)\rvert$ e **soma na fase** o ângulo $\measuredangle H(j\omega_0)$:
>   $$y(t) = \lvert H(j\omega_0)\rvert\cos\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$$
> - **Achar $H(j\omega)$ a partir de uma EDO (autofunção):** substitua $x(t) = e^{j\omega t}$, $y(t) = H(j\omega)e^{j\omega t}$ e $\dfrac{dy}{dt} = j\omega\,H(j\omega)e^{j\omega t}$ *(em $t$, $H(j\omega)$ é constante, então derivar só desce um $j\omega$!)*, corte $e^{j\omega t}$ e isole $H(j\omega)$.
> - **Converter $a + bj$ para polar $r\,e^{j\theta}$ (para ler módulo e fase):** $r = \sqrt{a^2 + b^2}$, $\theta = \operatorname{arctg}(b/a)$ *(1º quadrante)* e $\dfrac{1}{r\,e^{+j\theta}} = \dfrac{1}{r}\,e^{-j\theta}$.
> - **Forma $A\,x(t - t_0)$:** $\boxed{A = \lvert H(j\omega_0)\rvert}$ e $\boxed{t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}}$.
> - **Entrada periódica (série $a_k$):** a saída tem coeficientes $\boxed{b_k = a_k\cdot H(jk\omega_0)}$.
> - **Propriedade da Convolução na DTFT (Q8 da Lista 3 — NOVA!):** $y[n] = x[n] \ast h[n] \iff Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$ *(esqueleto de 5 passos: Definição DTFT $\to$ Soma de convolução $\to$ Troca ordem dos $\sum$ e puxa $x[k]$ $\to$ Troca $m = n - k$ $\to$ Quebra $e^{-j\Omega(m+k)}$ e separa os dois somatórios!)*.

---

- [x] **Questão 18** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.19(a,b,c), pág. 151 — Gabarito Oficial pág. 554)*  
Um sistema LIT causal satisfaz $\dfrac{dy(t)}{dt} + y(t) = x(t)$.
- **(a)** Substitua $x(t) = e^{j\omega t}$ e $y(t) = H(j\omega)e^{j\omega t}$ para obter $H(j\omega)$.
- **(b)** Determine $y(t)$ para $x(t) = \cos(t)$.
- **(c)** Escreva $y(t) = A\,x(t - t_0)$ indicando os valores numéricos de $A$ e $t_0$.

> [!success]- Conferir Apenas o Gabarito Final (Q18)
> - **(a)** $H(j\omega) = \dfrac{1}{1 + j\omega}$.
> - **(b)** $y(t) = \dfrac{1}{\sqrt{2}}\cos\left(t - \dfrac{\pi}{4}\right)$.
> - **(c)** $A = \dfrac{1}{\sqrt{2}}$ e $t_0 = \dfrac{\pi}{4}\text{ s}$.

> [!example]- Ver Resolução Passo a Passo (Q18)
> - **(a) Achar $H(j\omega)$ pela EDO $\dfrac{dy(t)}{dt} + y(t) = x(t)$ (4 passos):**
>   1. **Montar as 3 peças:** $x(t) = e^{j\omega t}$, $\;y(t) = H(j\omega)e^{j\omega t}\;$ e, derivando $y(t)$ em relação a $t$ *(lembre que $H(j\omega)$ não depende de $t$, é constante!)*:
>      $$\frac{dy(t)}{dt} = H(j\omega)\cdot\frac{d}{dt}\!\left(e^{j\omega t}\right) = j\omega\,H(j\omega)e^{j\omega t}$$
>   2. **Substituir as 3 peças na EDO:**
>      $$j\omega\,H(j\omega)e^{j\omega t} + H(j\omega)e^{j\omega t} = e^{j\omega t}$$
>   3. **Cortar $e^{j\omega t}$ dos dois lados** *(como $e^{j\omega t} \ne 0$, dividimos toda a equação por $e^{j\omega t}$)*:
>      $$j\omega\,H(j\omega) + H(j\omega) = 1$$
>   4. **Colocar $H(j\omega)$ em evidência e isolar:**
>      $$H(j\omega)\,(1 + j\omega) = 1 \implies H(j\omega) = \frac{1}{1 + j\omega}$$
> - **(b) Saída $y(t)$ para $x(t) = \cos(t)$ (5 passos):**
>   1. **Ler a frequência $\omega_0$ da entrada:** em $\cos(1\cdot t + 0)$, temos **$\omega_0 = 1\text{ rad/s}$** (e $\phi_0 = 0$).
>   2. **Trocar $\omega$ por $1$ em $H(j\omega)$:** $H(j1) = \dfrac{1}{1 + j\cdot 1} = \dfrac{1}{1 + j}$.
>   3. **Passar o denominador $1 + j$ para polar $r\,e^{j\theta}$** ($a = 1$, $b = 1$):
>      - Módulo: $r = \sqrt{1^2 + 1^2} = \sqrt{2}$.
>      - Ângulo: $\theta = \operatorname{arctg}\!\left(\frac{1}{1}\right) = \operatorname{arctg}(1) = 45^\circ = \dfrac{\pi}{4}$.
>      - Logo: $1 + j = \sqrt{2}\,e^{+j\pi/4}$.
>   4. **Subir a exponencial trocando o sinal do expoente** ($\frac{1}{e^{+j\theta}} = e^{-j\theta}$):
>      $$H(j1) = \frac{1}{\sqrt{2}\,e^{+j\pi/4}} = \frac{1}{\sqrt{2}}\,e^{-j\pi/4} \implies \lvert H(j1)\rvert = \frac{1}{\sqrt{2}} \quad\text{e}\quad \measuredangle H(j1) = -\frac{\pi}{4}$$
>   5. **Jogar na fórmula da saída senoidal:**
>      $$y(t) = \lvert H(j1)\rvert\cos\big(1\cdot t + 0 + \measuredangle H(j1)\big) = \frac{1}{\sqrt{2}}\cos\!\left(t - \frac{\pi}{4}\right)$$
> - **(c) Escrever como $y(t) = A\,x(t - t_0)$ (de onde saem $A$ e $t_0$ sem precisar decorar!):**
>   - **O que significa $y(t) = A\,x(t - t_0)$?** Significa que a saída é a **mesma onda da entrada $x(t)$**, só que com a altura multiplicada por **$A$** (ganho) e **atrasada no tempo em $t_0$ segundos** (trocar todo $t$ por $t - t_0$).
>   - **Passo 1 — Montar $A\,x(t - t_0)$ para a entrada $x(t) = \cos(t)$:** trocando $t$ por $(t - t_0)$ dentro do cosseno, temos $x(t - t_0) = \cos(t - t_0)$, logo:
>     $$A\,x(t - t_0) = A\cos(t - t_0)$$
>   - **Passo 2 — Comparar peça por peça com a saída que achamos no item (b):**
>     $$A\cos(t - t_0) \;=\; \frac{1}{\sqrt{2}}\cos\!\left(t - \frac{\pi}{4}\right)$$
>     - Quem está multiplicando na frente? **$A = \dfrac{1}{\sqrt{2}}$**.
>     - Quem está sendo subtraído de $t$ lá dentro? $-t_0 = -\dfrac{\pi}{4} \implies$ **$t_0 = +\dfrac{\pi}{4}\text{ s}$**.
>   - **De onde vêm as fórmulas gerais $A = \lvert H(j\omega_0)\rvert$ e $t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}$? (Quando $\omega_0 \ne 1$ — isso é exatamente o Ex. 6.1 da Lista 3!):**
>     Se a entrada for um cosseno qualquer $x(t) = \cos(\omega_0 t + \phi_0)$, ao trocar $t$ por $(t - t_0)$ o $\omega_0$ multiplica os dois termos (distributiva!):
>     $$A\,x(t - t_0) = A\cos\!\big(\omega_0(t - t_0) + \phi_0\big) = A\cos(\omega_0 t + \phi_0 \underbrace{-\,\omega_0 t_0}_{\text{fase do atraso}})$$
>     Comparando com a saída do sistema LIT $y(t) = \lvert H(j\omega_0)\rvert\cos(\omega_0 t + \phi_0 \underbrace{+\,\measuredangle H(j\omega_0)}_{\text{fase do sistema}})$:
>     - Na frente do cosseno: **$A = \lvert H(j\omega_0)\rvert$**.
>     - Dentro do cosseno: $-\omega_0 t_0 = +\measuredangle H(j\omega_0) \implies$ passando $-\omega_0$ dividindo, **$t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}$**.
>     - *(Exemplo rápido para fixar o $\div\omega_0$: se $x(t) = \cos(2t)$ e a saída deu $3\cos(2t - \pi)$, colocamos o $2$ em evidência: $2t - \pi = 2\!\left(t - \frac{\pi}{2}\right)$, então o atraso é $t_0 = \frac{\pi}{2}$, e não $\pi$ — exatamente $t_0 = -\frac{-\pi}{2} = +\frac{\pi}{2}$!)*

---

- [x] **Questão 19** *(Oppenheim 2ª ed., Cap. 6, Prob. 6.4(a,b), pág. 288 — Gabarito Oficial pág. 556)*  
Um sistema LIT discreto com $h[n]$ real tem fase linear contínua $\measuredangle H(e^{j\Omega}) = -2\Omega$ (pois $\measuredangle H(e^{j0}) = 0$ e $\tau(\Omega) = 2$) e $\left\lvert H\left(e^{j\pi/2}\right)\right\rvert = 2$. Determine a saída para:
- **(a)** $x_1[n] = \cos\left(\dfrac{\pi}{2}n\right)$
- **(b)** $x_2[n] = \operatorname{sen}\left(\dfrac{7\pi}{2}n + \dfrac{\pi}{4}\right)$

> [!success]- Conferir Apenas o Gabarito Final (Q19)
> - **(a)** $y_1[n] = 2\cos\left(\dfrac{\pi}{2}n - \pi\right) = -2\cos\left(\dfrac{\pi}{2}n\right)$.
> - **(b)** $y_2[n] = 2\operatorname{sen}\left(\dfrac{7\pi}{2}n - \dfrac{3\pi}{4}\right)$.

> [!example]- Ver Resolução Passo a Passo (Q19)
> - **Tradutor Direto: Tempo Contínuo (Q18) $\longleftrightarrow$ Tempo Discreto (Q19)**  
>   A Q19 faz **exatamente a mesma coisa que a Q18**, só mudando as letras do contínuo para o discreto:
>
>   | O que é na prática | Na **Q18** (Tempo Contínuo) | Na **Q19** (Tempo Discreto) | Valor aqui na **Q19** |
>   | :--- | :--- | :--- | :--- |
>   | Variável do tempo | $t$ (segundos) | $n$ (número da amostra) | $n \in \mathbb{Z}$ |
>   | Entrada / Saída | $x(t)$ e $y(t)$ | $x[n]$ e $y[n]$ | $x_1[n], x_2[n] \to y_1[n], y_2[n]$ |
>   | Resposta ao impulso | $h(t)$ real | $h[n]$ real | real ($\implies$ módulo par!) |
>   | Frequência angular | $\omega$ (e da entrada: $\omega_0$) | $\Omega$ (e da entrada: $\Omega_0$) | **(a)** $\frac{\pi}{2}$; **(b)** $\frac{7\pi}{2} \to -\frac{\pi}{2}$ |
>   | Resposta em frequência | $H(j\omega)$ | $H(e^{j\Omega})$ | — |
>   | Ganho (multiplica amplitude) | $A = \lvert H(j\omega_0)\rvert$ | $A = \lvert H(e^{j\Omega_0})\rvert$ | **$2$** (em $\Omega = \pm\frac{\pi}{2}$) |
>   | Fase (soma no ângulo) | $\measuredangle H(j\omega_0)$ | $\measuredangle H(e^{j\Omega_0})$ | **$-2\Omega$** (para $\Omega \in [-\pi, \pi]$) |
>   | Atraso de tempo | $t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}$ (segundos) | $n_0 = \tau(\Omega) = -\dfrac{\measuredangle H(e^{j\Omega_0})}{\Omega_0}$ (amostras) | **$n_0 = -\dfrac{-2\Omega}{\Omega} = 2$ amostras** |
>   | Fórmula da saída | $\lvert H(j\omega_0)\rvert\cos\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$ | $\lvert H(e^{j\Omega_0})\rvert\cos\big(\Omega_0 n + \phi_0 + \measuredangle H(e^{j\Omega_0})\big)$ | *(vale igual para $\operatorname{sen}$!)* |
>   | Forma "atrasada" | $y(t) = A\,x(t - t_0)$ | $y[n] = A\,x[n - n_0]$ | **$y[n] = 2\,x[n - 2]$** |
>   | **Única diferença do discreto** | $\omega$ pode ser qualquer real | $\Omega$ repete a cada $2\pi$ $\to$ **reduzir para $[-\pi, +\pi]$** | na **(b)**: $\frac{7\pi}{2} - 4\pi = -\frac{\pi}{2}$ |
>
> - **(a) Para $x_1[n] = \cos\!\left(\dfrac{\pi}{2}n\right)$ (3 passos — espelho exato da Q18b!):**
>   1. **Ler a frequência da entrada** *(igual a ler $\omega_0 = 1$ em $\cos(1\cdot t)$ na Q18b)*: aqui $\Omega_0 = \dfrac{\pi}{2}$ *(já está dentro de $[-\pi, \pi]$!)*.
>   2. **Pegar ganho $A$ e fase em $\Omega_0 = \frac{\pi}{2}$** *(igual a achar $\lvert H(j1)\rvert$ e $\measuredangle H(j1)$ na Q18b)*:
>      - Ganho: $A = \left\lvert H\left(e^{j\pi/2}\right)\right\rvert = 2$ *(já veio pronto no enunciado!)*.
>      - Fase: $\measuredangle H\!\left(e^{j\pi/2}\right) = -2\cdot\dfrac{\pi}{2} = -\pi$.
>   3. **Montar a saída** *(igual a $y(t) = \frac{1}{\sqrt{2}}\cos(t - \frac{\pi}{4})$ na Q18b)*:
>      $$y_1[n] = 2\cos\!\left(\frac{\pi}{2}n - \pi\right) = -2\cos\!\left(\frac{\pi}{2}n\right)$$
>      *(Tirar $\pi = 180^\circ$ de um cosseno apenas inverte o sinal dele! Note que pelo formato $A\,x_1[n - n_0]$ da Q18c dá o mesmo: $2\cos\big(\frac{\pi}{2}(n - 2)\big) = 2\cos\big(\frac{\pi}{2}n - \pi\big)$!)*
> - **(b) Para $x_2[n] = \operatorname{sen}\!\left(\dfrac{7\pi}{2}n + \dfrac{\pi}{4}\right)$ (pegadinha do discreto: $\frac{7\pi}{2} = 3{,}5\pi$ passou de $\pi$!):**
>   - **Jeito 1 — Reduzir $\Omega_0$ tirando voltas de $2\pi$ até cair em $[-\pi, +\pi]$:**
>     1. Subtraímos $4\pi = \frac{8\pi}{2}$ *(2 voltas completas — não mudam nada no discreto pois $n$ é inteiro!)*:
>        $$\frac{7\pi}{2} - \frac{8\pi}{2} = -\frac{\pi}{2} \quad \text{(agora está dentro de } [-\pi, +\pi]\text{!)}$$
>     2. Avaliamos ganho $A$ e fase em $\Omega_0 = -\dfrac{\pi}{2}$:
>        - Ganho: $A = \left\lvert H\left(e^{-j\pi/2}\right)\right\rvert = \left\lvert H\left(e^{+j\pi/2}\right)\right\rvert = 2$ *(pois $h[n]$ é real $\implies$ módulo é par!)*.
>        - Fase: $\measuredangle H\!\left(e^{-j\pi/2}\right) = -2\cdot\left(-\dfrac{\pi}{2}\right) = +\pi$.
>     3. Montamos a saída somando $+\pi$ no ângulo *(como $+\pi$ e $-\pi$ são o mesmo giro de $180^\circ$, $\frac{\pi}{4} + \pi$ equivale a $\frac{\pi}{4} - \pi = -\frac{3\pi}{4}$)*:
>        $$y_2[n] = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n + \frac{\pi}{4} + \pi\right) = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n - \frac{3\pi}{4}\right)$$
>   - **Jeito 2 — Atalho direto pela forma $A\,x[n - n_0]$ (espelho da Q18c: $y(t) = A\,x(t - t_0)$!):**
>     Como o ganho é $A = 2$ e o atraso é $n_0 = \tau(\Omega) = 2$ amostras, basta trocar $n$ por $(n - 2)$ e multiplicar por $2$:
>     $$y_2[n] = 2\,x_2[n - 2] = 2\operatorname{sen}\!\left(\frac{7\pi}{2}(n - 2) + \frac{\pi}{4}\right) = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n - 7\pi + \frac{\pi}{4}\right)$$
>     Como $-7\pi = -6\pi - \pi$ e $-6\pi$ são $3$ voltas completas (somem!), resta $-\pi + \frac{\pi}{4} = -\frac{3\pi}{4}$:
>     $$y_2[n] = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n - \frac{3\pi}{4}\right)$$

---

- [ ] **Questão 20** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.15, pág. 150 — Gabarito Oficial pág. 554)*  
Um filtro passa-baixas ideal tem $H(j\omega) = 1$ para $\lvert\omega\rvert \le 100$ e $0$ para $\lvert\omega\rvert > 100$. Um sinal periódico $x(t)$ de período $T_0 = \dfrac{\pi}{6}$ entra no filtro e sai inalterado ($y(t) = x(t)$). Para quais valores de $k$ é garantido que $a_k = 0$?

> [!success]- Conferir Apenas o Gabarito Final (Q20)
> Para todo inteiro $k$ com $\lvert k\rvert > 8$ (isto é, $\lvert k\rvert \ge 9$).

> [!example]- Ver Resolução Passo a Passo (Q20)
> - **Entendendo a história (intuição da "catraca de frequências"):**
>   O filtro passa-baixas ideal funciona como uma peneira: tudo que tem frequência entre **$-100$ e $+100\text{ rad/s}$** passa multiplicado por **$1$** (intacto); tudo que está **fora** ($\lvert\omega\rvert > 100$) é multiplicado por **$0$** (apagado!). Se $x(t)$ entrou e saiu **idêntico** ($y(t) = x(t)$), é porque $x(t)$ já não tinha nenhuma harmônica fora de $[-100, +100]$!
> - **Passo 1 — Calcular a frequência fundamental $\omega_0$ de $x(t)$** *(dividir por fração = multiplicar pelo inverso!)*:
>   $$\omega_0 = \frac{2\pi}{T_0} = \frac{2\pi}{\pi/6} = 2\pi\cdot\frac{6}{\pi} = 12\text{ rad/s}$$
> - **Passo 2 — Ver em qual frequência $\omega$ mora cada harmônica $k$:**
>   Na Série de Fourier $x(t) = \sum a_k e^{jk\omega_0 t}$, cada coeficiente $a_k$ está na frequência:
>   $$\omega_k = k\omega_0 = 12k\text{ rad/s}$$
>   *(Ex.: $k = 0 \to 0$; $k = \pm 1 \to \pm 12$; $\dots$; $k = \pm 8 \to \pm 96$; $k = \pm 9 \to \pm 108$.)*
> - **Passo 3 — Aplicar a regra da saída periódica ($b_k = a_k\cdot H(jk\omega_0)$):**
>   $$b_k = a_k\cdot H(j12k) = \begin{cases} a_k\cdot 1 = a_k, & \text{se } \lvert 12k\rvert \le 100 \text{ (passa intacto)} \\ a_k\cdot 0 = 0, & \text{se } \lvert 12k\rvert > 100 \text{ (cortado pelo filtro!)} \end{cases}$$
> - **Passo 4 — Usar a informação do enunciado ($y(t) = x(t) \iff b_k = a_k$ para todo $k$):**
>   - Para $\lvert 12k\rvert \le 100$: $b_k = a_k$ já vale automaticamente para qualquer $a_k$ (não podemos garantir que $a_k = 0$).
>   - Para $\lvert 12k\rvert > 100$: o filtro obriga **$b_k = 0$**. Como precisamos ter $b_k = a_k$, fica garantido que **$a_k = 0$**!
> - **Passo 5 — Descobrir quais inteiros $k$ satisfazem $\lvert 12k\rvert > 100$:**
>   $$\lvert 12k\rvert > 100 \iff 12\lvert k\rvert > 100 \iff \lvert k\rvert > \frac{100}{12} = 8{,}333\dots$$
>   Conferindo na prática (como $k$ só pode ser **inteiro**!):
>   - $\lvert k\rvert = 8 \implies \lvert 12\cdot 8\rvert = 96 \le 100$ (**passa** pelo filtro — não precisa ser $0$!).
>   - $\lvert k\rvert = 9 \implies \lvert 12\cdot 9\rvert = 108 > 100$ (**cortado** pelo filtro $\implies a_{\pm 9} = 0$!).
>   - **Conclusão:** é garantido que **$a_k = 0$ para todo inteiro $k$ com $\lvert k\rvert > 8$** (isto é, **$\lvert k\rvert \ge 9$**, ou seja, $k = \pm 9, \pm 10, \pm 11, \dots$).

---

- [x] **Questão 20B (Adicionada pelo Professor — Lista 3, Q8!)** *(Oppenheim 2ª ed., Cap. 5, Seção 5.4 — Propriedade da Convolução na DTFT)*  
Mostre que a resposta de um sistema dada pela convolução, $y[n] = x[n] \ast h[n]$, equivale ao produto das respectivas Transformadas de Fourier de Tempo Discreto (DTFT):
$$Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$$

> [!success]- Conferir Apenas o Esqueleto Final (Q20B / Lista 3 Q8)
> 1. $Y(e^{j\Omega}) = \sum_n y[n]e^{-j\Omega n}$
> 2. Substituir $y[n] = \sum_k x[k]h[n-k]$
> 3. Inverter os somatórios e puxar $x[k]$: $\sum_k x[k]\left(\sum_n h[n-k]e^{-j\Omega n}\right)$
> 4. Trocar $m = n - k$ ($n = m + k$, limites $-\infty$ a $+\infty$): $\sum_k x[k]\left(\sum_m h[m]e^{-j\Omega(m+k)}\right)$
> 5. Quebrar $e^{-j\Omega(m+k)} = e^{-j\Omega m}e^{-j\Omega k}$ e separar: $\left(\sum_k x[k]e^{-j\Omega k}\right)\left(\sum_m h[m]e^{-j\Omega m}\right) = X(e^{j\Omega})\cdot H(e^{j\Omega})$.

> [!example]- Ver Resolução Passo a Passo em Câmera Lenta (Q20B / Lista 3 Q8)
> - **Passo 1 — Escrever a definição da DTFT da saída $y[n]$:**
>   $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} y[n]\,e^{-j\Omega n}$$
> - **Passo 2 — Substituir $y[n]$ pela definição da convolução discreta** ($y[n] = x[n] \ast h[n] = \sum_{k=-\infty}^{+\infty} x[k]\,h[n-k]$):
>   $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty}\left(\sum_{k=-\infty}^{+\infty} x[k]\,h[n-k]\right)e^{-j\Omega n}$$
> - **Passo 3 — Trocar a ordem dos somatórios e puxar $x[k]$ para fora do somatório em $n$:**
>   Como no somatório interno a variável é **$n$**, o termo $x[k]$ **não depende de $n$** (é constante para o somatório em $n$!), então sai para fora:
>   $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{n=-\infty}^{+\infty} h[n-k]\,e^{-j\Omega n}\right)$$
> - **Passo 4 — Troca de variável $m = n - k$ no somatório interno:**
>   - Definimos **$m = n - k$** para deixar $h[m]$ limpinho.
>   - Isolando $n$: **$n = m + k$**.
>   - **Limites:** com $k$ fixo, quando $n$ vai de $-\infty$ até $+\infty$, $m = n - k$ também percorre todos os inteiros de $-\infty$ até $+\infty$.
>   $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega(m+k)}\right)$$
> - **Passo 5 — Quebrar a exponencial e separar os dois somatórios:**
>   Usando $e^{-j\Omega(m+k)} = e^{-j\Omega m}\cdot e^{-j\Omega k}$ e puxando $e^{-j\Omega k}$ para fora do somatório em $m$ *(pois não depende de $m$!)*:
>   $$Y(e^{j\Omega}) = \underbrace{\left(\sum_{k=-\infty}^{+\infty} x[k]\,e^{-j\Omega k}\right)}_{=\,X(e^{j\Omega})}\cdot\underbrace{\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega m}\right)}_{=\,H(e^{j\Omega})} = X(e^{j\Omega})\cdot H(e^{j\Omega}) \qquad \text{(C.Q.D.)}$$
>   *(A letra do índice — $n$, $k$ ou $m$ — é apenas uma **variável muda** de somatório; portanto os dois parênteses são exatamente as definições de $X(e^{j\Omega})$ e $H(e^{j\Omega})$!)*
>   - **Bônus (Tempo Contínuo — CTFT):** se cair $y(t) = x(t) \ast h(t) \implies Y(j\omega) = X(j\omega)\cdot H(j\omega)$, são os **mesmos 5 passos**, trocando $\sum \to \int$, $n \to t$, $k \to \tau$, $m = t - \tau$ ($dt = dm$) e $\Omega \to \omega$!

> [!important] Hora do Teste Sem Consulta da Parte Algébrica!
> Vá agora resolver numa folha em branco a **Questão 7 (Ex. 6.1)** e a **Questão 8 (Demonstração da Convolução na DTFT)** da **3ª Lista**! Veja também o [[Aula_Preparacao_Unidade3_Fourier_Obsidian#TIPO 8 — Demonstração: Convolução Discreta Vira Produto na DTFT (Q8 da Lista 3)|TIPO 8 no Guia Completo]].

---

# Bloco 7 — Esboço Mecânico de Gráficos de Magnitude e Fase

> [!tip] As 4 Regras Mecânicas para Desenhar Qualquer Gráfico da Prova
> 1. **Série de Fourier ($a_k$)** $\longrightarrow$ gráfico de **hastes ("palitos")** apenas nos inteiros $k = \dots, -2, -1, 0, 1, 2, \dots$
> 2. **Transformada Contínua ($X(j\omega)$)** $\longrightarrow$ curva **contínua** para todo $\omega \in \mathbb{R}$.
> 3. **Transformada Discreta ($H(e^{j\Omega})$)** $\longrightarrow$ curva **contínua e periódica de período $2\pi$** (desenhe em $[-\pi, \pi]$ e repita!).
> 4. **Quando $F(\omega) = R(\omega)e^{j\psi(\omega)}$ com $R(\omega)$ real que troca de sinal:**
>    - **Magnitude $\lvert F(\omega)\rvert = \lvert R(\omega)\rvert$:** desenhe $R(\omega)$ e **rebata para cima** tudo que ficar abaixo do eixo ($\ge 0$ sempre!).
>    - **Fase $\measuredangle F(\omega)$:** vale $\psi(\omega)$ onde $R(\omega) > 0$, e ganha um **salto vertical de $\pm\pi$** onde $R(\omega) < 0$!

> [!tip] Plugin Oficial **Desmos** (`obsidian-desmos`) Já Instalado neste Cofre!
> Já instalei e pré-carreguei offline o plugin **Desmos** dentro de `.obsidian/plugins/obsidian-desmos/`.
> - **Na primeira vez que abrir no Obsidian:** se o *Modo Restrito* estiver ativo, vá em **Configurações $\to$ Plugins da comunidade $\to$ Ativar plugins da comunidade** (o plugin **Desmos** já aparecerá instalado e ligado; se o Obsidian já estiver aberto, aperte `Ctrl+R` para recarregar).
> - **Como usar sem spoiler:** em cada questão abaixo (Q21–Q25), você pode abrir o gabarito recolhido logo embaixo **ou** clicar no link para ir ao **[[#Laboratório Vivo no Obsidian (Plugin Desmos — Edite e Plote!)|Laboratório Vivo Desmos]]** no final da nota, onde os blocos ```` ```desmos-graph ```` geram os gráficos direto das equações LaTeX (e você pode mudar $T$, $N$ ou a função para ver o gráfico mudar na hora!).
> - **Regra de ouro ao escrever no `desmos-graph`:** nunca use a barra vertical `|` para módulo (pois o plugin usa `|` para separar cor/estilo!). Para módulo, escreva sempre `\operatorname{abs}(...)`!

---

- [ ] **Questão 21** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.11 adaptado, pág. 127)*  
Considere o sinal contínuo periódico real:
$$x(t) = 1 + 2\cos(\omega_0 t) + 4\operatorname{sen}(2\omega_0 t)$$
Determine os coeficientes $a_k$ e **esboce no papel os gráficos discretos (hastes) de magnitude $\lvert a_k\rvert$ e de fase $\measuredangle a_k$** para $-3 \le k \le 3$, indicando altura e ângulo de cada raia.

> [!success]- Conferir Gráfico do Gabarito (Q21) — ou ver [[#Desmos Q21 — Espectro Discreto em Hastes|versão viva no Desmos]]
> ![[graficos/q21_espectro_serie.png]]

> [!example]- Ver Resolução Passo a Passo (Q21)
> 1. Abrindo com Euler: $x(t) = 1 + e^{j\omega_0 t} + e^{-j\omega_0 t} - 2j\,e^{j2\omega_0 t} + 2j\,e^{-j2\omega_0 t}$.
> 2. Passando cada $a_k$ para forma polar:
>    - $k = 0$: $a_0 = 1 \implies \lvert a_0\rvert = 1$, $\measuredangle a_0 = 0$.
>    - $k = \pm 1$: $a_{\pm 1} = 1 \implies \lvert a_{\pm 1}\rvert = 1$, $\measuredangle a_{\pm 1} = 0$.
>    - $k = +2$: $a_2 = -2j = 2e^{-j\pi/2} \implies \lvert a_2\rvert = 2$, $\measuredangle a_2 = -\frac{\pi}{2}$.
>    - $k = -2$: $a_{-2} = +2j = 2e^{+j\pi/2} \implies \lvert a_{-2}\rvert = 2$, $\measuredangle a_{-2} = +\frac{\pi}{2}$.

---

- [ ] **Questão 22** *(Oppenheim 2ª ed., Cap. 4, Prob. 4.2(a), pág. 194)*  
Sabendo que para $x(t) = \delta(t + 1) + \delta(t - 1)$ temos $X(j\omega) = 2\cos(\omega)$, **esboce no papel os gráficos de magnitude $\lvert X(j\omega)\rvert$ e de fase $\measuredangle X(j\omega)$** para $-2\pi \le \omega \le 2\pi$, marcando todos os zeros e os saltos de $\pi$.

> [!success]- Conferir Gráfico do Gabarito (Q22) — ou ver [[#Desmos Q22 — Rebatimento de Magnitude e Saltos de Fase|versão viva no Desmos]]
> ![[graficos/q22_cosseno_rebate_saltos.png]]

> [!example]- Ver Resolução Passo a Passo (Q22)
> 1. Zeros de $\cos(\omega)$ em $[-2\pi, 2\pi]$: $\omega = \pm\frac{\pi}{2}, \pm\frac{3\pi}{2}$.
> 2. **Magnitude:** $\lvert X(j\omega)\rvert = 2\lvert\cos(\omega)\rvert$ rebate os trechos negativos para cima (arcos sempre $\ge 0$ com pico $2$).
> 3. **Fase:** vale $0$ onde $\cos(\omega) > 0$ e salta para $\pi$ (ou $-\pi$) nos intervalos onde $\cos(\omega) < 0$, isto é, em $\left(-\frac{3\pi}{2}, -\frac{\pi}{2}\right)$ e $\left(\frac{\pi}{2}, \frac{3\pi}{2}\right)$.

---

- [ ] **Questão 23** *(Oppenheim 2ª ed., Cap. 4, Prob. 4.1(a), pág. 194)*  
Para $x(t) = e^{-2(t-1)}u(t-1)$, obtivemos na Q11(b) que $X(j\omega) = \dfrac{e^{-j\omega}}{2 + j\omega}$. Calcule os valores de $\lvert X(j\omega)\rvert$ e $\measuredangle X(j\omega)$ em $\omega = 0$ e $\omega = \pm 2$ e **esboce no papel os gráficos de magnitude e fase** para $-8 \le \omega \le 8$.

> [!success]- Conferir Gráfico do Gabarito (Q23) — ou ver [[#Desmos Q23 — Exponencial com Atraso|versão viva no Desmos]]
> ![[graficos/q23_exponencial_atrasada.png]]

> [!example]- Ver Resolução Passo a Passo (Q23)
> 1. Forma polar: $X(j\omega) = \dfrac{1}{\sqrt{4 + \omega^2}}\,e^{j\big(-\omega - \operatorname{arctg}(\omega/2)\big)}$.
> 2. Pontos-guia:
>    - $\omega = 0 \implies \lvert X(j0)\rvert = 0{,}5$ (pico máximo) e $\measuredangle X(j0) = 0$.
>    - $\omega = \pm 2 \implies \lvert X(\pm j2)\rvert = \frac{1}{2\sqrt{2}} \approx 0{,}35$ e $\measuredangle X(\pm j2) = \mp\left(2 + \frac{\pi}{4}\right) \approx \mp 2{,}79\text{ rad}$.
>    - $\omega \to \pm\infty \implies \lvert X(j\omega)\rvert \to 0$.

---

- [ ] **Questão 24** *(Oppenheim 2ª ed., Exemplo 4.4 + Exemplo 3.5 — Treino Visual da Prova Q2 / Lista 3 Q3!)*  
Com os resultados das Questões 12 e 13 para o pulso retangular $x(t) = 1$ em $\lvert t\rvert \le 1$:
- $X(j\omega) = \dfrac{2\operatorname{sen}(\omega)}{\omega}$ (aperiódico);
- $a_k = \dfrac{\operatorname{sen}(k\pi/2)}{k\pi}$ com $a_0 = \dfrac{1}{2}$ (periódico com $T_0 = 4\text{ s}$, $\omega_0 = \dfrac{\pi}{2}$);

**esboce no papel os 4 gráficos**: (a) $\lvert X(j\omega)\rvert$ e (b) $\measuredangle X(j\omega)$ em $[-3\pi, 3\pi]$; (c) $\lvert a_k\rvert$ (com a envoltória tracejada) e (d) $\measuredangle a_k$ para $-6 \le k \le 6$.

> [!success]- Conferir Gráfico do Gabarito (Q24) — ou ver [[#Desmos Q24 — Pulso Retangular (Prova Q2 — Edite T!)|versão viva no Desmos]]
> ![[graficos/q24_pulso_ctft_vs_ctfs.png]]

> [!example]- Ver Resolução Passo a Passo (Q24)
> - **CTFT (esquerda):** curva contínua com pico $2$ em $\omega = 0$ e zeros em $\pm\pi, \pm 2\pi, \pm 3\pi$. Nos lóbulos $(\pi, 2\pi)$ e $(-2\pi, -\pi)$, $X(j\omega) < 0$, gerando rebatimento na magnitude e fase $\pm\pi$.
> - **CTFS (direita):** hastes discretas que tocam exatamente a envoltória $\frac{1}{4}\lvert X(j\omega)\rvert$: $a_0 = \frac{1}{2}$, $a_{\pm 1} = \frac{1}{\pi}$, $a_{\pm 2} = 0$, $a_{\pm 3} = -\frac{1}{3\pi} < 0$ (por isso $\measuredangle a_{\pm 3} = \pm\pi$!), $a_{\pm 4} = 0$, $a_{\pm 5} = +\frac{1}{5\pi}$.

---

- [ ] **Questão 25** *(Oppenheim 2ª ed., Prob. 5.21(a) adaptado — Treino Visual da Lista 3 Q2 com $N = 4$!)*  
Para $h_1[n] = 1$ em $0 \le n \le 3$ ($N = 4$), vimos na Q17 que $H_1(e^{j\Omega}) = e^{-j\frac{3}{2}\Omega}\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$. **Esboce no papel os gráficos de magnitude $\lvert H_1(e^{j\Omega})\rvert$ e fase $\measuredangle H_1(e^{j\Omega})$** para $-2\pi \le \Omega \le 2\pi$, marcando os picos de altura $4$, os zeros e a reta inclinada $-\frac{3}{2}\Omega$ com seus saltos de $\pi$.

> [!success]- Conferir Gráfico do Gabarito (Q25) — ou ver [[#Desmos Q25 — Filtro Discreto Soma de PG (Lista Q2 — Edite N!)|versão viva no Desmos]]
> ![[graficos/q25_dtft_pg_n4.png]]

> [!example]- Ver Resolução Passo a Passo (Q25)
> 1. **Magnitude:** periódica com período $2\pi$, pico $N = 4$ em $\Omega = 0$ e $\pm 2\pi$, e zeros em $\Omega = \pm\frac{\pi}{2}, \pm\pi, \pm\frac{3\pi}{2}$.
> 2. **Fase:** no lóbulo central $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ é a reta $-\frac{3}{2}\Omega$. Cada vez que $\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$ cruza o zero e inverte de sinal (em $\pm\frac{\pi}{2}, \pm\pi, \pm\frac{3\pi}{2}$), a fase sofre um **salto vertical de $\pi$** e continua com a mesma inclinação $-\frac{3}{2}$!

> [!important] Hora do Teste Final Sem Consulta!
> Agora você já treinou tanto as contas quanto os esboços gráficos de **toda** a prova! Pegue papel em branco e faça os gráficos da **Questão 2 da 3ª Prova Antiga (Lista 3 Q3)** e da **Questão 2 da 3ª Lista** sem olhar!

---

# Laboratório Vivo no Obsidian (Plugin Desmos — Edite e Plote!)

> [!info] Como brincar com estes gráficos
> Todos os gráficos abaixo são renderizados **ao vivo pelo plugin `obsidian-desmos`** (offline!) a partir de código LaTeX.
> - Clique em qualquer bloco no modo de edição para ver como ele foi escrito ou **trocar valores** (como `T = 2` na Q24 ou `N = 4` na Q25) e ver o espectro mudar sozinho!
> - *Nota técnica:* deixamos estes blocos fora de caixas recolhidas porque o motor de captura SVG do Desmos precisa que o bloco esteja visível na página ao renderizar.

---

## Desmos Q21 — Espectro Discreto em Hastes
**Magnitude $\lvert a_k\rvert$** e **Fase $\measuredangle a_k$** de $x(t) = 1 + 2\cos(\omega_0 t) + 4\operatorname{sen}(2\omega_0 t)$:

```desmos-graph
width=680; height=240;
left=-3.6; right=3.6; bottom=-0.4; top=2.6;
xAxisLabel=k (indice harmonico); yAxisLabel=Magnitude;
---
(-3, 0)|#c0392b
x=-2|0<=y<=2|#c0392b
(-2, 2)|#c0392b|label:2
x=-1|0<=y<=1|#c0392b
(-1, 1)|#c0392b|label:1
x=0|0<=y<=1|#c0392b
(0, 1)|#c0392b|label:1
x=1|0<=y<=1|#c0392b
(1, 1)|#c0392b|label:1
x=2|0<=y<=2|#c0392b
(2, 2)|#c0392b|label:2
(3, 0)|#c0392b
```

```desmos-graph
width=680; height=240;
left=-3.6; right=3.6; bottom=-2.2; top=2.2;
xAxisLabel=k (indice harmonico); yAxisLabel=Fase (rad);
---
p=\pi|hidden
(-3, 0)|#1f618d
x=-2|0<=y<=p/2|#1f618d
(-2, \pi/2)|#1f618d|label:+pi/2
(-1, 0)|#1f618d
(0, 0)|#1f618d
(1, 0)|#1f618d
x=2|-p/2<=y<=0|#1f618d
(2, -\pi/2)|#1f618d|label:-pi/2
(3, 0)|#1f618d
```

---

## Desmos Q22 — Rebatimento de Magnitude e Saltos de Fase
**Magnitude $\lvert X(j\omega)\rvert = 2\lvert\cos(\omega)\rvert$** (vermelho sólido) comparada com $2\cos(\omega)$ com sinal (cinza tracejado), seguida da **Fase $\measuredangle X(j\omega)$**:

```desmos-graph
width=680; height=250;
left=-2*pi; right=2*pi; bottom=-2.4; top=2.5;
xAxisLabel=w (rad/s); yAxisLabel=Magnitude;
---
y=2\cos(x)|#888888|dashed
y=2\operatorname{abs}(\cos(x))|#c0392b
(-3\pi/2, 0)|black
(-\pi/2, 0)|black
(\pi/2, 0)|black
(3\pi/2, 0)|black
```

```desmos-graph
width=680; height=230;
left=-2*pi; right=2*pi; bottom=-0.6; top=3.8;
xAxisLabel=w (rad/s); yAxisLabel=Fase (rad);
---
p=\pi|hidden
y=0|-2p<x<-3p/2|#1f618d
y=\pi|-3p/2<x<-p/2|#1f618d
y=0|-p/2<x<p/2|#1f618d
y=\pi|p/2<x<3p/2|#1f618d
y=0|3p/2<x<2p|#1f618d
x=-3\pi/2|0<=y<=p|#1f618d|dotted
x=-\pi/2|0<=y<=p|#1f618d|dotted
x=\pi/2|0<=y<=p|#1f618d|dotted
x=3\pi/2|0<=y<=p|#1f618d|dotted
```

---

## Desmos Q23 — Exponencial com Atraso
**Magnitude $\dfrac{1}{\sqrt{4+\omega^2}}$** e **Fase $-\omega - \arctan(\omega/2)$**:

```desmos-graph
width=680; height=240;
left=-8; right=8; bottom=-0.05; top=0.6;
xAxisLabel=w (rad/s); yAxisLabel=Magnitude;
---
y=\frac{1}{\sqrt{4+x^2}}|#c0392b
(0, 0.5)|black|label:Pico 0.5
(2, 1/\sqrt{8})|black|label:0.35
(-2, 1/\sqrt{8})|black
```

```desmos-graph
width=680; height=240;
left=-8; right=8; bottom=-10; top=10;
xAxisLabel=w (rad/s); yAxisLabel=Fase (rad);
---
y=-\arctan(x/2)|#888888|dashed
y=-x-\arctan(x/2)|#1f618d
(0, 0)|black
(2, -2-\pi/4)|black|label:-2.79 rad
(-2, 2+\pi/4)|black|label:+2.79 rad
```

---

## Desmos Q24 — Pulso Retangular (Prova Q2 — Edite T!)
> **Experimente editar `T=2` abaixo!** Troque `T=2` por `T=0.5` ou `T=1` (como na Prova Antiga com $T_0=1$!) e veja na hora que diminuir $T$ **alarga** o lóbulo principal $\pm\frac{2\pi}{T}$!

```desmos-graph
width=680; height=270;
left=-3*pi; right=3*pi; bottom=-0.7; top=2.4;
xAxisLabel=w (rad/s); yAxisLabel=Magnitude CTFT;
---
T=2|hidden
y=\frac{2\sin(x T / 2)}{x}|#888888|dashed
y=\operatorname{abs}\left(\frac{2\sin(x T / 2)}{x}\right)|#c0392b
(0, T)|#c0392b|label:Pico T
(2\pi/T, 0)|black|label:2pi/T
(-2\pi/T, 0)|black|label:-2pi/T
```

E abaixo as **raias da Série de Fourier $\lvert a_k\rvert$** ($T=2, T_0=4 \implies \omega_0 = \frac{\pi}{2}$) encostando exatamente na envoltória tracejada $\frac{1}{T_0}\lvert X(jk\omega_0)\rvert$:

```desmos-graph
width=680; height=260;
left=-6.5; right=6.5; bottom=-0.06; top=0.6;
xAxisLabel=k (indice da harmonica); yAxisLabel=Raias da Serie;
---
p=\pi|hidden
y=\operatorname{abs}\left(\frac{\sin(\pi x / 2)}{\pi x}\right)|#777777|dashed
(0, 0.5)|#c0392b|label:1/2
x=0|0<=y<=0.5|#c0392b
(1, 1/\pi)|#c0392b
x=1|0<=y<=1/p|#c0392b
(-1, 1/\pi)|#c0392b
x=-1|0<=y<=1/p|#c0392b
(2, 0)|black
(-2, 0)|black
(3, 1/(3\pi))|#c0392b
x=3|0<=y<=1/(3p)|#c0392b
(-3, 1/(3\pi))|#c0392b
x=-3|0<=y<=1/(3p)|#c0392b
(4, 0)|black
(-4, 0)|black
(5, 1/(5\pi))|#c0392b
x=5|0<=y<=1/(5p)|#c0392b
(-5, 1/(5\pi))|#c0392b
x=-5|0<=y<=1/(5p)|#c0392b
```

---

## Desmos Q25 — Filtro Discreto Soma de PG (Lista Q2 — Edite N!)
> **Experimente editar `N=4` abaixo!** Troque `N=4` por `N=5` ou `N=8` e veja a altura do pico subir para $N$ e os zeros se aproximarem em $\pm\frac{2\pi}{N}$, repetindo sempre a cada $2\pi$!

```desmos-graph
width=680; height=270;
left=-2*pi; right=2*pi; bottom=-0.4; top=4.8;
xAxisLabel=Omega (rad); yAxisLabel=Magnitude DTFT;
---
N=4|hidden
y=\operatorname{abs}\left(\frac{\sin(N x / 2)}{\sin(x / 2)}\right)|#c0392b
(0, N)|#c0392b|label:Pico N
(2\pi, N)|#c0392b
(-2\pi, N)|#c0392b
(2\pi/N, 0)|black|label:2pi/N
(-2\pi/N, 0)|black|label:-2pi/N
x=-\pi|-0.4<=y<=4.8|#888888|dotted
x=\pi|-0.4<=y<=4.8|#888888|dotted
```

**Fase $\measuredangle H_1(e^{j\Omega})$ para $N = 4$** (reta $-\frac{3}{2}\Omega$ com saltos de $\pi$ nos zeros $\pm\frac{\pi}{2}, \pm\pi, \pm\frac{3\pi}{2}$):

```desmos-graph
width=680; height=260;
left=-2*pi; right=2*pi; bottom=-3.5; top=3.5;
xAxisLabel=Omega (rad); yAxisLabel=Fase DTFT (rad);
---
p=\pi|hidden
y=-1.5(x+2\pi)|-2p<x<-3p/2|#1f618d
y=-1.5x-2\pi|-3p/2<x<-p|#1f618d
y=-1.5x-\pi|-p<x<-p/2|#1f618d
y=-1.5x|-p/2<x<p/2|#1f618d
y=-1.5x+\pi|p/2<x<p|#1f618d
y=-1.5x+2\pi|p<x<3p/2|#1f618d
y=-1.5(x-2\pi)|3p/2<x<2p|#1f618d
x=-3\pi/2|-3p/4<=y<=p/4|#1f618d|dotted
x=-\pi|-p/2<=y<=p/2|#1f618d|dotted
x=-\pi/2|-p/4<=y<=3p/4|#1f618d|dotted
x=\pi/2|-3p/4<=y<=p/4|#1f618d|dotted
x=\pi|-p/2<=y<=p/2|#1f618d|dotted
x=3\pi/2|-p/4<=y<=3p/4|#1f618d|dotted
```

