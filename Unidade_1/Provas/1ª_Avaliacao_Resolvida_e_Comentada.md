---
title: "1ª Avaliação de Sinais e Sistemas (TEC 412) — Prova Resolvida e Comentada"
instituicao: "Universidade Estadual de Feira de Santana (UEFS) — DTEC"
curso: "Engenharia de Computação"
disciplina: "TEC 412 - Sinais e Sistemas"
professor: "Prof. Dr. Edgar Silva Júnior"
unidade: 1
valor: "10,00"
tags:
  - sinais-e-sistemas
  - tec412
  - unidade-1
  - prova-1
  - gabarito-comentado
---

# 1ª Avaliação de Sinais e Sistemas (TEC 412) — Resolvida e Comentada

**Universidade Estadual de Feira de Santana (UEFS)** — Departamento de Tecnologia (DTEC)  
**Curso:** Engenharia de Computação | **Disciplina:** TEC 412 – Sinais e Sistemas  
**Professor:** Prof. Dr. Edgar Silva Júnior | **Valor:** 10,00

---

## Gabarito Resumido

| Questão | Valor | Assunto Principal | Resposta Final |
| :---: | :---: | :--- | :--- |
| **1(a)** | 1,5 pts | Tempo contínuo vs. tempo discreto | Classificação pelo **eixo do tempo** ($t \in \mathbb{R}$ vs. $n \in \mathbb{Z}$) |
| **1(b)** | 1,5 pts | Sinal analógico vs. sinal digital | Classificação pelo **eixo da amplitude** (contínua vs. quantizada/discreta) |
| **2** | 2,0 pts | Valor RMS de senoide de pico $A$ e frequência $f_0$ | $x_{\text{RMS}} = \dfrac{A}{\sqrt{2}} \approx 0{,}707\,A$ |
| **3** | 1,5 pts | Energia $E_\infty$ da integral de $\delta(t+2) - \delta(t-2)$ | $y(t) = u(t+2) - u(t-2) \implies E_\infty = 4$ |
| **4** | 1,5 pts | Periodicidade de $x[n] = \sum_k \{\delta[n-4k] - \delta[n-1-4k]\}$ | **Sim, periódico**, com período fundamental $N_0 = 4$ |
| **5** | 2,0 pts | Propriedades do sistema $y(t) = t\cdot x(t)$ | **(a)** Não inv. no tempo · **(b)** Causal · **(c)** Instável · **(d)** Linear |

---

## Questão 1 (3,0 pts — 1,5 pts cada)

### Enunciado
Responda aos itens abaixo:
- **a)** Defina e diferencie os conceitos de sinais de tempo contínuo e discreto. **(1,5 pts.)**
- **b)** Defina e diferencie os conceitos de sinais analógicos e digitais. **(1,5 pts.)**

### Resolução Completa

#### Item (a) — Sinais de Tempo Contínuo vs. Tempo Discreto
A diferença está no **domínio (variável independente — eixo horizontal / tempo)**:
- **Sinal de Tempo Contínuo $x(t)$:** é definido para **todo instante de tempo real** $t \in \mathbb{R}$ (em um intervalo contínuo, existem infinitos instantes entre quaisquer dois pontos).
  - *Exemplos:* tensão elétrica em um circuito, onda sonora no ar, temperatura ambiente ao longo do dia.
- **Sinal de Tempo Discreto $x[n]$:** é definido **apenas em instantes isolados (enumeráveis)**, geralmente indexados por números inteiros $n \in \mathbb{Z}$ (uma sequência de amostras, obtida muitas vezes por amostragem de um sinal contínuo: $x[n] = x(nT_s)$). Entre $n$ e $n+1$ o sinal simplesmente **não é definido**.
  - *Exemplos:* fechamento diário da bolsa de valores, amostras de áudio em um arquivo WAV, medições de temperatura feitas de hora em hora.

#### Item (b) — Sinais Analógicos vs. Sinais Digitais
A diferença está principalmente na **amplitude (variável dependente — eixo vertical / conjunto de valores possíveis)**, embora na prática digital também envolva tempo discreto:
- **Sinal Analógico:** sua **amplitude pode assumir qualquer valor contínuo** dentro de um intervalo real (infinitos níveis possíveis, sem arredondamento/quantização). Geralmente é contínuo em tempo e em amplitude (embora existam sinais de tempo discreto com amplitude analógica, como na saída de um amostrador *sample-and-hold* antes da quantização).
  - *Exemplo:* sinal de tensão saindo diretamente de um microfone analógico.
- **Sinal Digital:** sua **amplitude só pode assumir um conjunto finito (discreto/quantizado) de valores** — tipicamente representados em código binário ($0$s e $1$s com $B$ bits, dando $2^B$ níveis) — além de, na prática de sistemas computacionais, ser também **discreto no tempo** (amostrado e quantizado por um conversor ADC).
  - *Exemplo:* arquivo de áudio MP3/PCM, dados trafegando em um barramento de computador.

#### Quadro Comparativo Rápido (Para Nunca Confundir!)

| Critério | Tempo (variável independente) | Amplitude (valores do sinal) |
| :--- | :--- | :--- |
| **Tempo Contínuo vs. Discreto** | **Contínuo** ($t \in \mathbb{R}$) vs. **Discreto** ($n \in \mathbb{Z}$) | Pode ser contínua ou discreta em ambos |
| **Analógico vs. Digital** | Geralmente contínuo (analógico) / discreto (digital) | **Contínua** (infinitos níveis) vs. **Quantizada/Discreta** (níveis finitos) |

---

## Questão 2 (2,0 pts)

### Enunciado
Para uma forma de onda senoidal de tempo contínuo com valor de pico igual a $A$ e uma frequência de $f_0$, calcule o seu valor RMS. **(2,0 pts.)**

### Gabarito: $x_{\text{RMS}} = \dfrac{A}{\sqrt{2}} \approx 0{,}707\,A$

### Resolução Passo a Passo
1. **Escrever a expressão da senoide e seu período fundamental:**
   Seja $x(t) = A\sin(2\pi f_0 t)$ *(o resultado é idêntico para qualquer fase inicial $\phi$ ou para $\cos$)*.
   Como a frequência é $f_0$, o período fundamental é:
   $$T_0 = \frac{1}{f_0}$$
2. **Aplicar a definição de valor RMS (*Root Mean Square* — raiz da potência média em 1 período):**
   $$x_{\text{RMS}} = \sqrt{\frac{1}{T_0}\int_{0}^{T_0} \lvert x(t)\rvert^2\,dt} = \sqrt{\frac{1}{T_0}\int_{0}^{T_0} A^2\sin^2(2\pi f_0 t)\,dt}$$
3. **Usar a identidade trigonométrica $\sin^2(\theta) = \dfrac{1 - \cos(2\theta)}{2}$** (com $\theta = 2\pi f_0 t \implies 2\theta = 4\pi f_0 t$):
   $$\frac{1}{T_0}\int_{0}^{T_0} A^2\sin^2(2\pi f_0 t)\,dt = \frac{A^2}{T_0}\int_{0}^{T_0} \frac{1 - \cos(4\pi f_0 t)}{2}\,dt = \frac{A^2}{2T_0}\left[\int_{0}^{T_0} 1\,dt - \int_{0}^{T_0} \cos(4\pi f_0 t)\,dt\right]$$
4. **Resolver as duas integrais:**
   - Primeira integral: $\displaystyle\int_{0}^{T_0} 1\,dt = \Big[\,t\,\Big]_{0}^{T_0} = T_0$.
   - Segunda integral (como $4\pi f_0 T_0 = 4\pi f_0\cdot\frac{1}{f_0} = 4\pi$, dois ciclos completos do cosseno!):
     $$\int_{0}^{T_0} \cos(4\pi f_0 t)\,dt = \left[\frac{\sin(4\pi f_0 t)}{4\pi f_0}\right]_{0}^{T_0} = \frac{\sin(4\pi) - \sin(0)}{4\pi f_0} = \frac{0 - 0}{4\pi f_0} = 0$$
5. **Substituir e tirar a raiz quadrada:**
   $$x_{\text{RMS}}^2 = \frac{A^2}{2T_0}(T_0 - 0) = \frac{A^2}{2} \implies \boxed{x_{\text{RMS}} = \sqrt{\frac{A^2}{2}} = \frac{A}{\sqrt{2}} \approx 0{,}707\,A}$$
   *(Observação: o valor RMS de uma senoide depende apenas da amplitude de pico $A$, sendo **independente** da frequência $f_0$ e da fase inicial!)*

---

## Questão 3 (1,5 pts)

### Enunciado
Considere o sinal contínuo no tempo $x(t) = \delta(t + 2) - \delta(t - 2)$. Calcule o valor de $E_\infty$ (Energia sobre um intervalo infinito) para o sinal:

$$y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$$

**(1,5 pts.)**

### Gabarito: $E_\infty = 4$

### Resolução Passo a Passo
1. **Calcular $y(t)$ integrando os dois impulsos unitários:**
   Lembrando da propriedade fundamental da integral do impulso deslocado:
   $$\int_{-\infty}^{t} \delta(\tau - t_0)\,d\tau = u(t - t_0)$$
   Aplicando aos dois termos de $x(\tau) = \delta(\tau + 2) - \delta(\tau - 2)$:
   $$y(t) = \int_{-\infty}^{t} \big[\delta(\tau + 2) - \delta(\tau - 2)\big]\,d\tau = u(t + 2) - u(t - 2)$$
2. **Interpretar $y(t)$ por trechos:**
   - Para $t < -2$: $u(t+2) = 0$ e $u(t-2) = 0 \implies y(t) = 0$.
   - Para $-2 \le t < 2$: $u(t+2) = 1$ e $u(t-2) = 0 \implies y(t) = 1 - 0 = 1$.
   - Para $t \ge 2$: $u(t+2) = 1$ e $u(t-2) = 1 \implies y(t) = 1 - 1 = 0$.
   Portanto, $y(t)$ é um **pulso retangular** de altura $1$ e largura $4$ (de $t = -2$ até $t = +2$):
   $$y(t) = \begin{cases} 1, & -2 \le t < 2 \\ 0, & \text{caso contrário} \end{cases}$$
3. **Calcular a energia total $E_\infty$ de $y(t)$:**
   $$E_\infty = \int_{-\infty}^{+\infty} \lvert y(t)\rvert^2\,dt = \int_{-2}^{+2} 1^2\,dt = \Big[\,t\,\Big]_{-2}^{+2} = 2 - (-2) = \mathbf{4}$$

---

## Questão 4 (1,5 pts)

### Enunciado
Determine se o sinal $x[n]$ abaixo é periódico. Justifique. Se for periódico, encontre o seu período. **(1,5 pts.)**

$$x[n] = \sum_{k=-\infty}^{k=\infty} \big\{\delta[n - 4k] - \delta[n - 1 - 4k]\big\}$$

### Gabarito: **Sim, o sinal é periódico**, com **período fundamental $N_0 = 4$**.

### Resolução Passo a Passo
1. **Condição de periodicidade em tempo discreto:**
   Um sinal discreto $x[n]$ é periódico se existe um inteiro positivo $N \in \mathbb{Z}_+^*$ tal que $x[n + N] = x[n]$ para todo $n \in \mathbb{Z}$. O menor inteiro positivo $N$ que satisfaz essa igualdade é o **período fundamental $N_0$**.
2. **Prova algébrica testando $N = 4$:**
   Substituindo $n$ por $n + 4$ na expressão dada:
   $$x[n + 4] = \sum_{k=-\infty}^{\infty} \big\{\delta[n + 4 - 4k] - \delta[n + 4 - 1 - 4k]\big\} = \sum_{k=-\infty}^{\infty} \big\{\delta[n - 4(k - 1)] - \delta[n - 1 - 4(k - 1)]\big\}$$
   Fazendo a troca de índice **$m = k - 1$** (quando $k$ percorre todos os inteiros de $-\infty$ a $+\infty$, $m$ também percorre todos os inteiros de $-\infty$ a $+\infty$):
   $$x[n + 4] = \sum_{m=-\infty}^{\infty} \big\{\delta[n - 4m] - \delta[n - 1 - 4m]\big\} = x[n]$$
   Logo, $x[n]$ é **periódico** com período $4$.
3. **Verificação de que $N_0 = 4$ é o *menor* período positivo (período fundamental):**
   Listando as amostras de $x[n]$ (cada $k$ coloca $+1$ em $n = 4k$ e $-1$ em $n = 4k + 1$):
   - $x[0] = +1$, $\;x[1] = -1$, $\;x[2] = 0$, $\;x[3] = 0$
   - $x[4] = +1$, $\;x[5] = -1$, $\;x[6] = 0$, $\;x[7] = 0$ (o padrão $\{+1, -1, 0, 0\}$ se repete a cada $4$ amostras!)
   - Testando valores menores que $4$:
     - $N = 1$: $x[0 + 1] = x[1] = -1 \ne x[0] = +1$ (não é período).
     - $N = 2$: $x[0 + 2] = x[2] = 0 \ne x[0] = +1$ (não é período).
     - $N = 3$: $x[0 + 3] = x[3] = 0 \ne x[0] = +1$ (não é período).
   - **Conclusão:** $x[n]$ **é periódico**, com **período fundamental $N_0 = 4$**.

---

## Questão 5 (2,0 pts — 0,5 pts cada)

### Enunciado
Determine quais das seguintes propriedades se aplicam ao sistema contínuo no tempo $y(t) = t \cdot x(t)$. Justifique sua resposta. **(0,5 pts. cada)**
- **a)** Invariância no tempo
- **b)** Causalidade
- **c)** Estabilidade
- **d)** Linearidade

### Gabarito Resumido
- **a) Invariância no tempo:** **NÃO** (é variante no tempo)
- **b) Causalidade:** **SIM** (é causal)
- **c) Estabilidade:** **NÃO** (é instável BIBO)
- **d) Linearidade:** **SIM** (é linear)

### Resolução Passo a Passo e Justificativas

- **a) Invariância no tempo — NÃO se aplica (sistema variante no tempo):**
  - Se aplicarmos a entrada deslocada $x_1(t) = x(t - t_0)$, o sistema multiplica a entrada pelo instante atual $t$:
    $$y_1(t) = t\cdot x_1(t) = t\cdot x(t - t_0)$$
  - Porém, deslocando a saída original $y(t) = t\cdot x(t)$ de $t_0$ unidades (trocando todo $t$ por $t - t_0$):
    $$y(t - t_0) = (t - t_0)\cdot x(t - t_0)$$
  - Como $y_1(t) \ne y(t - t_0)$ para $t_0 \ne 0$ *(contraexemplo concreto: para $x(t) = 1$, temos $y_1(t) = t$ enquanto $y(t - t_0) = t - t_0$)*, o sistema **NÃO é invariante no tempo**.

- **b) Causalidade — SIM, se aplica (sistema causal):**
  - A saída no instante $t$, dada por $y(t) = t\cdot x(t)$, depende **unicamente** do valor da entrada no instante presente $t$ (nunca utiliza valores futuros $x(\tau)$ com $\tau > t$).
  - *(Na verdade, o sistema é inclusive **sem memória / instantâneo**, e todo sistema sem memória é automaticamente causal.)*

- **c) Estabilidade (BIBO) — NÃO se aplica (sistema instável):**
  - Um sistema é estável BIBO (*Bounded-Input, Bounded-Output*) se toda entrada limitada ($\lvert x(t)\rvert \le M_x < \infty$ para todo $t$) gera uma saída limitada ($\lvert y(t)\rvert \le M_y < \infty$ para todo $t$).
  - **Contraexemplo:** escolha a entrada limitada $x(t) = 1$ para todo $t$ (ou $x(t) = u(t)$), pois $\lvert x(t)\rvert \le 1 < \infty$.
  - A saída correspondente é $y(t) = t\cdot 1 = t$, cujo módulo cresce indefinidamente:
    $$\lim_{t \to +\infty} \lvert y(t)\rvert = \lim_{t \to +\infty} \lvert t\rvert = +\infty$$
  - Como uma entrada limitada produziu uma saída ilimitada, o sistema **NÃO é estável**.

- **d) Linearidade — SIM, se aplica (sistema linear):**
  - Sejam duas entradas arbitrárias $x_1(t)$ e $x_2(t)$ com respectivas saídas $y_1(t) = t\,x_1(t)$ e $y_2(t) = t\,x_2(t)$, e sejam $a, b$ constantes quaisquer.
  - Aplicando a combinação linear $x_3(t) = a\,x_1(t) + b\,x_2(t)$ na entrada do sistema:
    $$y_3(t) = t\cdot x_3(t) = t\big[a\,x_1(t) + b\,x_2(t)\big] = a\big(t\,x_1(t)\big) + b\big(t\,x_2(t)\big) = a\,y_1(t) + b\,y_2(t)$$
  - Como satisfaz o princípio da superposição (aditividade e homogeneidade) para quaisquer entradas e constantes, o sistema **É linear**.
