---
title: "2ª Avaliação de Sinais e Sistemas (TEC 412) — Prova Resolvida e Comentada"
instituicao: "Universidade Estadual de Feira de Santana (UEFS) — DTEC"
curso: "Engenharia de Computação"
disciplina: "TEC 412 - Sinais e Sistemas"
professor: "Prof. Dr. Edgar Silva Júnior"
unidade: 2
valor: "10,00"
tags:
  - sinais-e-sistemas
  - tec412
  - unidade-2
  - prova-2
  - convolucao
  - gabarito-comentado
---

# 2ª Avaliação de Sinais e Sistemas (TEC 412) — Resolvida e Comentada

**Universidade Estadual de Feira de Santana (UEFS)** — Departamento de Tecnologia (DTEC)  
**Curso:** Engenharia de Computação | **Disciplina:** TEC 412 – Sinais e Sistemas  
**Professor:** Prof. Dr. Edgar Silva Júnior | **Valor:** 10,00

---

## Gabarito Resumido

| Questão | Valor | Assunto Principal | Gabarito |
| :---: | :---: | :--- | :---: |
| **1** | 2,5 pts | Soma de convolução discreta: exponencial deslocada $\times$ degrau ($a^n u[n-4] \ast u[n+2]$) | **A** |
| **2** | 2,5 pts | Soma de convolução discreta finita por intervalos ($1$ e $a^n$ em $0 \le n \le 6$) | **D** |
| **3** | 2,5 pts | Causalidade e estabilidade BIBO a partir de $h(t) = e^{2t}u(-1 - t)$ | **A** |
| **4** | 2,5 pts | Integral de convolução contínua por intervalos (pulso $1$ em $(0, T)$ $\times$ rampa $t$ em $(0, 2T)$) | **D** |

---

## Questão 1 (2,5 pts)

### Enunciado
Considere um sistema linear e invariante no tempo (SLIT) discreto com resposta ao impulso $h[n] = u[n + 2]$. Sabendo que o sinal de entrada é dado por $x[n] = a^n\,u[n - 4]$ com $\lvert a\rvert < 1$, determine a expressão analítica completa para a saída $y[n] = x[n] \ast h[n]$. Analisando as opções abaixo, marque apenas a correta.

- **a)** $y[n] = a^4\left(\dfrac{1 - a^{n-1}}{1 - a}\right)u[n - 2]$
- **b)** $y[n] = a^2\left(\dfrac{1 - a^{n+1}}{1 - a}\right)u[n - 2]$
- **c)** $y[n] = \dfrac{1 - a^{n+1}}{1 - a}\,u[n]$
- **d)** $y[n] = a^4\left(\dfrac{1 - a^n}{1 - a}\right)u[n - 4]$
- **e)** $y[n] = a^2\left(\dfrac{1 - a^{n+1}}{1 - a}\right)u[n - 4]$

### Gabarito: **Alternativa A**

### Resolução Passo a Passo
1. **Montar a soma de convolução:**
   $$y[n] = \sum_{k=-\infty}^{+\infty} x[k]\,h[n - k] = \sum_{k=-\infty}^{+\infty} a^k\,u[k - 4]\,u[n - k + 2]$$
2. **Determinar os limites não nulos de $k$:**
   - $u[k - 4] = 1 \iff k - 4 \ge 0 \iff \mathbf{k \ge 4}$
   - $u[n - k + 2] = 1 \iff n - k + 2 \ge 0 \iff \mathbf{k \le n + 2}$
   - Para que exista sobreposição, o limite inferior precisa ser $\le$ o superior:
     $$4 \le n + 2 \iff \mathbf{n \ge 2}$$
     Ou seja, $y[n] = 0$ para $n < 2$, o que corresponde ao fator degrau **$u[n - 2]$**.
3. **Somar a PG finita de $k = 4$ até $k = n + 2$:**
   - Primeiro termo: $a^4$.
   - Quantidade de termos: $M = (n + 2) - 4 + 1 = \mathbf{n - 1}$.
   - Pela fórmula da PG geral ($\sum_{k=a}^{b} r^k = r^a\frac{1 - r^M}{1 - r}$):
     $$y[n] = \sum_{k=4}^{n+2} a^k = a^4\left(\frac{1 - a^{n-1}}{1 - a}\right)u[n - 2]$$

### Análise das Alternativas
- **a) Correta:** primeiro termo $a^4$, $n - 1$ termos na PG e suporte exato $n \ge 2$ ($u[n-2]$).
- **b) Incorreta:** erra o primeiro termo ($a^2$ em vez de $a^4$) e a contagem de termos ($n + 1$ em vez de $n - 1$).
- **c) Incorreta:** ignora completamente os deslocamentos de $x[n]$ e $h[n]$ (como se fossem $a^n u[n] \ast u[n]$).
- **d) Incorreta:** erra o suporte ($u[n - 4]$ em vez de $u[n - 2]$) e a contagem de termos ($n$ em vez de $n - 1$).
- **e) Incorreta:** erra primeiro termo, contagem de termos e suporte.

---

## Questão 2 (2,5 pts)

### Enunciado
Considere um sistema linear e invariante no tempo (SLIT) discreto com sinal de entrada $x[n] = 1$ para $0 \le n \le 6$ ($0$, caso contrário) e resposta ao impulso $h[n] = a^n$ para $0 \le n \le 6$ ($0$, caso contrário), com $a > 1$. Determine a expressão analítica completa para a saída $y[n] = x[n] \ast h[n]$ em todos os intervalos de $n$. Analisando as opções abaixo, marque apenas a correta.

- **a)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 12 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 6 \\ \dfrac{a^7 - a^{n-4}}{a - 1}, & 6 < n \le 12 \end{cases}$
- **b)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 11 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 6 \\ \dfrac{a^6 - a^{n-6}}{a - 1}, & 6 < n \le 11 \end{cases}$
- **c)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 12 \\ \dfrac{a^n - 1}{a - 1}, & 0 \le n \le 6 \\ \dfrac{a^7 - a^{n-4}}{a - 1}, & 6 < n \le 12 \end{cases}$
- **d)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 12 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 6 \\ \dfrac{a^7 - a^{n-6}}{a - 1}, & 6 < n \le 12 \end{cases}$
- **e)** $y[n] = \begin{cases} 0, & n < 0 \text{ ou } n > 12 \\ \dfrac{a^{n+1} - 1}{a - 1}, & 0 \le n \le 6 \\ \dfrac{a^7 - a^{n-7}}{a - 1}, & 6 < n \le 12 \end{cases}$

### Gabarito: **Alternativa D**

### Resolução Passo a Passo
1. **Usar a comutatividade para manter $h[k] = a^k$ fixo e deslizar $x[n - k] = 1$:**
   $$y[n] = \sum_{k=-\infty}^{+\infty} h[k]\,x[n - k]$$
   Condições para os dois fatores serem não nulos:
   - $h[k] = a^k$: $\mathbf{0 \le k \le 6}$
   - $x[n - k] = 1$: $0 \le n - k \le 6 \iff \mathbf{n - 6 \le k \le n}$
2. **Separar os 3 casos de sobreposição:**
   - **Fora do suporte ($n < 0$ ou $n > 12$):** os intervalos $[0, 6]$ e $[n - 6, n]$ não se cruzam $\implies \mathbf{y[n] = 0}$.
   - **Entrada ($0 \le n \le 6$):** sobreposição de $k = 0$ até $k = n$ ($n + 1$ termos):
     $$y[n] = \sum_{k=0}^{n} a^k = \frac{a^{n+1} - 1}{a - 1}$$
   - **Saída ($6 < n \le 12$):** sobreposição de $k = n - 6$ até $k = 6$ (primeiro termo $a^{n-6}$, quantidade de termos $6 - (n - 6) + 1 = 13 - n$):
     $$y[n] = \sum_{k=n-6}^{6} a^k = a^{n-6}\cdot\frac{a^{13-n} - 1}{a - 1} = \frac{a^7 - a^{n-6}}{a - 1}$$
3. **Teste rápido na borda $n = 12$:** $y[12]$ tem que ser apenas $h[6]x[6] = a^6$. Na fórmula da **D**: $\frac{a^7 - a^{12-6}}{a - 1} = \frac{a^6(a - 1)}{a - 1} = a^6$! Bateu 100%!

### Análise das Alternativas
- **a) Incorreta:** usa $a^{n-4}$ no 3º trecho (em $n = 12$ daria $\frac{a^7 - a^8}{a - 1} < 0$, impossível pois todos os termos são positivos!).
- **b) Incorreta:** corta o suporte em $n = 11$ (deve ir até $6 + 6 = 12$) e coloca $a^6$ no lugar de $a^7$.
- **c) Incorreta:** esquece o $+1$ em $a^{n+1} - 1$ (em $n = 0$ daria $0$ em vez de $1$) e ainda erra o 3º trecho ($a^{n-4}$).
- **d) Correta:** todos os intervalos e expressões batem exatamente com a convolução finita.
- **e) Incorreta:** usa $a^{n-7}$ no 3º trecho (em $n = 12$ daria $a^5 + a^6$, sobrando um termo a mais!).

---

## Questão 3 (2,5 pts)

### Enunciado
Considere um sistema linear e invariante no tempo (SLIT) contínuo com resposta impulsiva $h(t) = e^{2t}\,u(-1 - t)$. Analisando as opções abaixo, marque apenas a correta.

- **a)** O sistema é não causal e estável, pois $h(t) \ne 0$ para $t \le -1$ e $\displaystyle\int_{-\infty}^{-1} e^{2t}\,dt = \dfrac{e^{-2}}{2} < \infty$.
- **b)** O sistema é anticausal e instável, pois $u(-1 - t)$ desloca o sinal para a esquerda e a área sob $h(t)$ é infinita.
- **c)** O sistema é causal e instável, pois $h(t)$ é diferente de zero apenas para $t \le -1$, mas sua integral diverge.
- **d)** O sistema é não causal e instável, pois $h(t) \ne 0$ para $t < 0$ e o expoente $2t$ cresce indefinidamente.
- **e)** O sistema é causal e estável, pois $h(t) = 0$ para $t > 0$ e a integral $\displaystyle\int_{-\infty}^{\infty} \lvert h(t)\rvert\,dt$ converge.

### Gabarito: **Alternativa A**

### Resolução Passo a Passo
1. **Determinar onde $h(t) \ne 0$:**
   $$u(-1 - t) = 1 \iff -1 - t \ge 0 \iff \mathbf{t \le -1}$$
2. **Teste de Causalidade** (um SLIT contínuo é causal $\iff h(t) = 0$ para todo $t < 0$):
   Como $h(t) = e^{2t} > 0$ para todo $t \le -1$ (que está integralmente em $t < 0$!), o sistema **NÃO é causal**!
3. **Teste de Estabilidade BIBO** (um SLIT contínuo é estável $\iff \displaystyle\int_{-\infty}^{+\infty} \lvert h(t)\rvert\,dt < \infty$):
   Note que, como $t$ vai para **$-\infty$**, o expoente $2t \to -\infty$, logo $e^{2t} \to \mathbf{0}$ (decresce rapidamente para a esquerda!):
   $$\int_{-\infty}^{+\infty} \lvert h(t)\rvert\,dt = \int_{-\infty}^{-1} e^{2t}\,dt = \left[\frac{e^{2t}}{2}\right]_{-\infty}^{-1} = \frac{e^{-2} - 0}{2} = \frac{e^{-2}}{2} < \infty$$
   Como a integral é finita, o sistema **É estável BIBO**!

### Análise das Alternativas
- **a) Correta:** identifica corretamente que o sistema é **não causal** ($h(t) \ne 0$ em $t \le -1$) e **estável** ($\int_{-\infty}^{-1} e^{2t}dt = \frac{e^{-2}}{2} < \infty$).
- **b) Incorreta:** erra a estabilidade — como $t \le -1$, $e^{2t}$ decai para $0$ quando $t \to -\infty$, tendo área finita.
- **c) Incorreta:** inverte a condição de causalidade (causal exige $h(t) = 0$ para $t < 0$, e não para $t > 0$!) e erra a integral.
- **d) Incorreta:** cai na pegadinha visual de achar que $e^{+2t}$ sempre explode — para $t \to -\infty$, $e^{2t} \to 0$!
- **e) Incorreta:** confunde $h(t) = 0$ para $t > 0$ (sistema *anticausal*) com sistema causal.

---

## Questão 4 (2,5 pts)

### Enunciado
Considere um sistema linear e invariante no tempo (SLIT) contínuo com sinal de entrada $x(t) = 1$ para $0 < t < T$ ($0$, caso contrário) e resposta ao impulso $h(t) = t$ para $0 < t < 2T$ ($0$, caso contrário), com $T > 0$. Determine a expressão analítica completa para a saída $y(t) = x(t) \ast h(t)$ em todos os intervalos de $t$. Analisando as opções abaixo, marque apenas a correta.

- **a)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 3T \\ \dfrac{t^2}{2}, & 0 < t \le T \\ Tt - \dfrac{T^2}{2}, & T < t \le 2T \\ 2T^2 - \dfrac{(t - 2T)^2}{2}, & 2T < t < 3T \end{cases}$
- **b)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 3T \\ \dfrac{t^2}{2}, & 0 < t \le T \\ \dfrac{T^2}{2}, & T < t \le 2T \\ 2T^2 - \dfrac{(t - T)^2}{2}, & 2T < t < 3T \end{cases}$
- **c)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 2T \\ \dfrac{t^2}{2}, & 0 < t \le T \\ 2T^2 - \dfrac{(t - T)^2}{2}, & T < t < 2T \end{cases}$
- **d)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 3T \\ \dfrac{t^2}{2}, & 0 < t \le T \\ Tt - \dfrac{T^2}{2}, & T < t \le 2T \\ 2T^2 - \dfrac{(t - T)^2}{2}, & 2T < t < 3T \end{cases}$
- **e)** $y(t) = \begin{cases} 0, & t \le 0 \text{ ou } t \ge 3T \\ t^2, & 0 < t \le T \\ Tt - \dfrac{T^2}{2}, & T < t \le 2T \\ 2T^2 - (t - T)^2, & 2T < t < 3T \end{cases}$

### Gabarito: **Alternativa D**

### Resolução Passo a Passo
1. **Usar a comutatividade para deixar a rampa $h(\tau) = \tau$ parada e deslizar a janela retangular $x(t - \tau) = 1$:**
   $$y(t) = \int_{-\infty}^{+\infty} h(\tau)\,x(t - \tau)\,d\tau$$
   Condições de sobreposição:
   - $h(\tau) = \tau$: $\mathbf{0 < \tau < 2T}$
   - $x(t - \tau) = 1$: $0 < t - \tau < T \iff \mathbf{t - T < \tau < t}$
   Suporte total da convolução: de $0 + 0 = 0$ até $T + 2T = \mathbf{3T}$ (logo $y(t) = 0$ para $t \le 0$ ou $t \ge 3T$).
2. **Calcular a integral nos 3 intervalos de sobreposição:**
   - **Intervalo 1 ($0 < t \le T$):** a janela entra por $0$ até $t$:
     $$y(t) = \int_{0}^{t} \tau\,d\tau = \left[\frac{\tau^2}{2}\right]_{0}^{t} = \frac{t^2}{2}$$
   - **Intervalo 2 ($T < t \le 2T$):** a janela de largura $T$ está inteira dentro de $(0, 2T)$, indo de $t - T$ até $t$:
     $$y(t) = \int_{t-T}^{t} \tau\,d\tau = \frac{t^2 - (t - T)^2}{2} = \frac{t^2 - (t^2 - 2Tt + T^2)}{2} = \frac{2Tt - T^2}{2} = Tt - \frac{T^2}{2}$$
   - **Intervalo 3 ($2T < t < 3T$):** a janela sai de $(0, 2T)$, integrando de $t - T$ até $2T$:
     $$y(t) = \int_{t-T}^{2T} \tau\,d\tau = \frac{(2T)^2 - (t - T)^2}{2} = \frac{4T^2}{2} - \frac{(t - T)^2}{2} = 2T^2 - \frac{(t - T)^2}{2}$$
3. **Conferência de continuidade nas bordas (macete de ouro!):**
   - Em $t = 2T$: Intervalo 2 dá $2T^2 - \frac{T^2}{2} = \frac{3}{2}T^2$; Intervalo 3 dá $2T^2 - \frac{(2T - T)^2}{2} = \frac{3}{2}T^2$ (contínuo!).
   - Em $t = 3T$: Intervalo 3 dá $2T^2 - \frac{(3T - T)^2}{2} = 2T^2 - 2T^2 = 0$ (zera certinho na saída!).

### Análise das Alternativas
- **a) Incorreta:** escreve $(t - 2T)^2$ no 3º trecho (em $t = 3T$ daria $\frac{3}{2}T^2 \ne 0$, quebrando a continuidade na borda!).
- **b) Incorreta:** coloca valor constante $\frac{T^2}{2}$ no 2º trecho (como $h(\tau) = \tau$ cresce linearmente, a área continua crescendo com $t$!).
- **c) Incorreta:** erra o suporte total ($2T$ em vez de $T + 2T = 3T$) e elimina o intervalo intermediário.
- **d) Correta:** todos os 3 trechos e o suporte $(0, 3T)$ batem com a integral e com a continuidade nas bordas.
- **e) Incorreta:** esquece o divisor $2$ da primitiva $\int \tau\,d\tau = \frac{\tau^2}{2}$ no 1º e no 3º trechos.
