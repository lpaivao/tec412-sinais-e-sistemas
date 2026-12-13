---
title: "3ª Avaliação de Sinais e Sistemas (TEC 412) — Prova Resolvida e Comentada"
instituicao: "Universidade Estadual de Feira de Santana (UEFS) — DTEC"
curso: "Engenharia de Computação"
disciplina: "TEC 412 - Sinais e Sistemas"
professor: "Prof. Dr. Edgar Silva Júnior"
unidade: 3
valor: "10,00"
nota_obtida: "10,00"
tags:
  - sinais-e-sistemas
  - tec412
  - unidade-3
  - prova-3
  - gabarito-comentado
---

# 3ª Avaliação de Sinais e Sistemas (TEC 412) — Resolvida e Comentada

**Universidade Estadual de Feira de Santana (UEFS)** — Departamento de Tecnologia (DTEC)  
**Curso:** Engenharia de Computação | **Disciplina:** TEC 412 – Sinais e Sistemas  
**Professor:** Prof. Dr. Edgar Silva Júnior | **Valor:** 10,00 | **Nota obtida:** 10,00

---

## Gabarito Resumido

| Questão | Valor | Assunto Principal | Gabarito |
| :---: | :---: | :--- | :---: |
| **1** | 2,5 pts | Resposta em frequência discreta (soma de PG finita + metade do expoente) | **D** |
| **2** | 2,5 pts | Pulso retangular contínuo: relação espectral entre CTFT $X(j\omega)$ e CTFS $a_k$ | **B** |
| **3** | 2,5 pts | Série trigonométrica compacta de sinal real sob deslocamento temporal $\tilde{y}(t) = \tilde{x}(t - \tau)$ | **C** |
| **4** | 2,5 pts | Demonstração da propriedade da convolução na DTFT ($y[n] = x[n] \ast h[n]$) | **E** |

---

## Questão 1 (2,5 pts)

### Enunciado
Um sistema linear e invariante no tempo (SLIT) de tempo discreto possui a seguinte resposta ao impulso:

$$h[n] = \begin{cases} 1, & \text{para } 0 \le n \le N - 1 \\ 0, & \text{caso contrário} \end{cases}$$

Determine a expressão simplificada da resposta em frequência $H(e^{j\Omega})$ desse sistema na forma de magnitude e fase para $\Omega \ne 2\pi k$ ($k \in \mathbb{Z}$).

- **A)** $H(e^{j\Omega}) = \dfrac{\sin(\Omega N/2)}{\Omega/2}\,e^{-j\Omega(N-1)/2}$
- **B)** $H(e^{j\Omega}) = \dfrac{\sin(\Omega(N+1)/2)}{\sin(\Omega/2)}\,e^{-j\Omega N/2}$
- **C)** $H(e^{j\Omega}) = \dfrac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{j\Omega(N-1)/2}$
- **D)** $H(e^{j\Omega}) = \dfrac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{-j\Omega(N-1)/2}$
- **E)** $H(e^{j\Omega}) = \dfrac{1}{N}\dfrac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{-j\Omega(N-1)/2}$

### Gabarito: **Alternativa D**

### Resolução Passo a Passo
1. **Aplicar a definição da DTFT** (resposta em frequência de tempo discreto):
   $$H(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} h[n]\,e^{-j\Omega n} = \sum_{n=0}^{N-1} 1\cdot e^{-j\Omega n} = \sum_{n=0}^{N-1} \left(e^{-j\Omega}\right)^n$$
2. **Aplicar a soma de PG finita** ($\sum_{n=0}^{N-1} r^n = \frac{1 - r^N}{1 - r}$, válida pois $\Omega \ne 2\pi k \implies r = e^{-j\Omega} \ne 1$):
   $$H(e^{j\Omega}) = \frac{1 - e^{-j\Omega N}}{1 - e^{-j\Omega}}$$
3. **Fatorar metade do expoente no numerador e no denominador** ($1 - e^{-j\theta} = e^{-j\theta/2}\big(e^{+j\theta/2} - e^{-j\theta/2}\big) = e^{-j\theta/2}\cdot 2j\sin(\theta/2)$):
   $$H(e^{j\Omega}) = \frac{e^{-j\Omega N/2}\left(e^{j\Omega N/2} - e^{-j\Omega N/2}\right)}{e^{-j\Omega/2}\left(e^{j\Omega/2} - e^{-j\Omega/2}\right)} = \frac{e^{-j\Omega N/2}\cdot 2j\sin(\Omega N/2)}{e^{-j\Omega/2}\cdot 2j\sin(\Omega/2)}$$
4. **Simplificar** (cancelar $2j$ e subtrair os expoentes $-\frac{\Omega N}{2} - \left(-\frac{\Omega}{2}\right) = -\frac{\Omega(N-1)}{2}$):
   $$H(e^{j\Omega}) = \frac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{-j\Omega(N-1)/2}$$

### Análise das Alternativas
- **A) Incorreta:** troca $\sin(\Omega/2)$ por $\Omega/2$ no denominador (confundindo com o $\text{sinc}$ de tempo contínuo).
- **B) Incorreta:** usa $N+1$ termos em vez de $N$ (como o índice vai de $0$ até $N-1$, há exatamente $(N-1) - 0 + 1 = N$ amostras).
- **C) Incorreta:** erra o sinal da fase exponencial ($+j\Omega(N-1)/2$ indicaria adiantamento, não atraso causal).
- **D) Correta:** exatamente a expressão obtida pela PG finita + metade do expoente.
- **E) Incorreta:** inclui um fator $\frac{1}{N}$ que só existiria se $h[n] = \frac{1}{N}$ (média móvel normalizada), mas aqui $h[n] = 1$.

---

## Questão 2 (2,5 pts)

### Enunciado
Considere um pulso retangular contínuo e aperiódico $x(t)$ centrado na origem, com amplitude unitária ($A = 1$) e duração total $T$ (definido no intervalo $-T/2 \le t \le T/2$), cuja Transformada de Fourier é $X(j\omega) = \dfrac{2\sin(\omega T/2)}{\omega}$. Seja $\tilde{x}(t)$ o sinal periódico obtido pela repetição periódica de $x(t)$ com período fundamental $T_0 > T$ (e frequência angular fundamental $\omega_0 = 2\pi/T_0$), representado pela Série Exponencial de Fourier $\tilde{x}(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$.

Analisando a relação matemática e espectral entre $X(j\omega)$ e os coeficientes $a_k$, assinale a alternativa **correta**:

- **A)** Se a largura temporal $T$ do pulso for reduzida pela metade mantendo-se $T_0$ fixo, o primeiro cruzamento por zero do espectro contínuo $\lvert X(j\omega)\rvert$ desloca-se para a metade da frequência original, concentrando a energia do sinal em frequências mais baixas.
- **B)** Os coeficientes da série exponencial correspondem a amostras escalonadas da transformada avaliadas nos harmônicos, seguindo $a_k = \dfrac{1}{T_0} X(jk\omega_0)$, de modo que a curva contínua $\dfrac{1}{T_0}\lvert X(j\omega)\rvert$ atua como envoltória do espectro discreto de magnitude $\lvert a_k\rvert$ e anula-se sempre que $k\omega_0 = \dfrac{2\pi m}{T}$ ($m \in \mathbb{Z}^*$).
- **C)** No caso particular em que $T_0 = 1\text{ s}$ e $T = 0{,}25\text{ s}$, os coeficientes da série coincidem numericamente com as amostras da transformada ($a_k = X(jk\omega_0)$), e o primeiro nulo espectral ocorre exatamente no segundo harmônico ($k = \pm 2$).
- **D)** Para qualquer razão racional $T_0/T > 1$, todos os coeficientes harmônicos $a_k$ ($k \ne 0$) possuem fase idêntica à componente contínua $a_0$ ($\angle a_k = 0\text{ rad}$), uma vez que o pulso retangular é simétrico em torno da origem ($\tilde{x}(t) = \tilde{x}(-t)$).
- **E)** Como a energia total do sinal periódico $\tilde{x}(t)$ é infinita enquanto a de $x(t)$ é finita, os coeficientes $a_k$ relacionam-se com a transformada por $a_k = T_0 X(jk\omega_0)$, fazendo com que o aumento do período de repetição $T_0$ afaste os zeros espectrais e aumente o espaçamento $\omega_0$ entre os harmônicos.

### Gabarito: **Alternativa B**

### Resolução Passo a Passo
1. **Relação direta entre a Série de Fourier $a_k$ e a Transformada $X(j\omega)$:**
   Como $T_0 > T$, dentro de um período $[-T_0/2, +T_0/2]$ o sinal periódico $\tilde{x}(t)$ coincide com o pulso isolado $x(t)$ (que é nulo fora de $[-T/2, +T/2]$):
   $$a_k = \frac{1}{T_0}\int_{-T_0/2}^{+T_0/2} \tilde{x}(t)\,e^{-jk\omega_0 t}\,dt = \frac{1}{T_0}\underbrace{\int_{-T/2}^{+T/2} x(t)\,e^{-j(k\omega_0)t}\,dt}_{=\,X(jk\omega_0)} = \frac{1}{T_0}\,X(jk\omega_0)$$
2. **Envoltória da magnitude:**
   Tomando o módulo dos dois lados:
   $$\lvert a_k\rvert = \frac{1}{T_0}\,\lvert X(jk\omega_0)\rvert$$
   Logo, a curva contínua $\frac{1}{T_0}\lvert X(j\omega)\rvert$ é exatamente a **envoltória** que passa pelas pontas das hastes $\lvert a_k\rvert$ avaliadas em $\omega = k\omega_0$.
3. **Posição dos zeros (nulos espectrais):**
   Para $\omega \ne 0$, temos:
   $$X(j\omega) = \frac{2\sin(\omega T/2)}{\omega} = 0 \iff \frac{\omega T}{2} = m\pi \iff \omega = \frac{2\pi m}{T} \quad (m \in \mathbb{Z}^* = \{\pm 1, \pm 2, \dots\})$$
   Portanto, $a_k = 0$ sempre que a frequência harmônica cair sobre um zero da envoltória: $k\omega_0 = \dfrac{2\pi m}{T}$.

### Análise das Alternativas
- **A) Incorreta:** inverte a propriedade de escalamento tempo-frequência! Como o primeiro zero ocorre em $\omega_1 = \frac{2\pi}{T}$, reduzir $T$ pela metade ($T' = T/2$) faz o primeiro zero dobrar ($\omega_1' = \frac{4\pi}{T} = 2\omega_1$), **alargando** o espectro para frequências mais **altas**.
- **B) Correta:** sintetiza com precisão a fórmula $a_k = \frac{1}{T_0}X(jk\omega_0)$, a envoltória $\frac{1}{T_0}\lvert X(j\omega)\rvert$ e a condição de anulação $k\omega_0 = \frac{2\pi m}{T}$ ($m \in \mathbb{Z}^*$).
- **C) Incorreta:** embora $T_0 = 1\text{ s}$ implique $a_k = X(jk\omega_0)$, o primeiro nulo ocorre quando $k\omega_0 = \frac{2\pi}{T} \implies k(2\pi) = \frac{2\pi}{0{,}25} = 8\pi \implies \mathbf{k = \pm 4}$, e **não** $k = \pm 2$ (em $k = 2$, $\sin(2\pi \cdot 0{,}25) = \sin(\pi/2) = 1 \ne 0$).
- **D) Incorreta:** como $\tilde{x}(t)$ é real e par, os coeficientes $a_k$ são reais puros — porém **podem assumir valores negativos** nos lóbulos secundários da função $\sin(x)/x$. Sempre que $a_k < 0$, sua fase é **$\pm\pi\text{ rad}$** ($180^\circ$), e não $0\text{ rad}$.
- **E) Incorreta:** contém três erros simultâneos: (1) o fator correto é $\frac{1}{T_0}$, não $T_0$; (2) aumentar $T_0$ **diminui** o espaçamento $\omega_0 = \frac{2\pi}{T_0}$ entre harmônicos; (3) os zeros $\omega = \frac{2\pi m}{T}$ dependem apenas de $T$, não de $T_0$.

---

## Questão 3 (2,5 pts)

### Enunciado
Um sinal contínuo, periódico e real $\tilde{x}(t)$, com período fundamental $T$ e frequência angular $\omega_0 = 2\pi/T$, é representado por sua Série Exponencial de Fourier $\tilde{x}(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$. Aplicando a propriedade de simetria conjugada ($a_{-k} = a_k^*$) e escrevendo $a_k = \lvert a_k\rvert e^{j\theta_k}$, demonstra-se que $\tilde{x}(t)$ assume a forma trigonométrica compacta:

$$\tilde{x}(t) = A_0 + \sum_{k=1}^{\infty} A_k \cos(k\omega_0 t + \theta_k)$$

Considere agora um novo sinal deslocado no tempo dado por $\tilde{y}(t) = \tilde{x}(t - \tau)$, com $\tau \in \mathbb{R}$, cujos coeficientes da série exponencial são denotados por $b_k$. Ao repetir a mesma dedução da forma compacta para $\tilde{y}(t) = B_0 + \sum_{k=1}^{\infty} B_k \cos(k\omega_0 t + \phi_k)$, assinale a alternativa **correta**:

- **A)** Como $b_k = a_k e^{-jk\omega_0\tau}$, o fator exponencial complexo altera o módulo de $b_k$, de modo que $B_k = A_k \cos(k\omega_0\tau)$ e $\phi_k = \theta_k - k\omega_0\tau$ para todo $k \ge 1$.
- **B)** A simetria conjugada $b_{-k} = b_k^*$ deixa de ser válida para $\tau \ne 0$ caso $\tilde{x}(t)$ não seja uma função par, exigindo a inclusão de uma série adicional de senos na representação compacta de $\tilde{y}(t)$.
- **C)** Como $b_k = a_k e^{-jk\omega_0\tau}$, a condição de sinal real $b_{-k} = b_k^*$ permanece válida, resultando em $B_0 = A_0$, $B_k = A_k$ e $\phi_k = \theta_k - k\omega_0\tau$ para todo $k \ge 1$.
- **D)** Para que $\tilde{y}(t)$ mantenha a mesma estrutura compacta de cossenos sem alterar as amplitudes $B_k = A_k$, a nova fase deve ser independente da ordem do harmônico $k$, sendo dada por $\phi_k = \theta_k - \omega_0\tau$.
- **E)** O deslocamento temporal preserva o valor médio ($B_0 = A_0$) e as amplitudes harmônicas ($B_k = A_k$), mas, como a soma dos conjugados extrai apenas a parte real, a fase resultante passa a ser $\phi_k = \theta_k + k\omega_0\tau$.

### Gabarito: **Alternativa C**

### Resolução Passo a Passo

#### Jeito 1 — Pela Série Exponencial (dedução via coeficientes $b_k$)
1. **Obter os coeficientes $b_k$ de $\tilde{y}(t) = \tilde{x}(t - \tau)$:**
   Substituindo $t$ por $(t - \tau)$ na série exponencial de $\tilde{x}(t)$:
   $$\tilde{y}(t) = \tilde{x}(t - \tau) = \sum_{k=-\infty}^{\infty} a_k\,e^{jk\omega_0(t - \tau)} = \sum_{k=-\infty}^{\infty} \underbrace{\left(a_k\,e^{-jk\omega_0\tau}\right)}_{=\,b_k}\,e^{jk\omega_0 t}$$
   Portanto, $b_k = a_k\,e^{-jk\omega_0\tau}$.
2. **Verificar a simetria conjugada $b_{-k} = b_k^*$:**
   Como $\tilde{x}(t)$ é real e $\tau \in \mathbb{R}$, o sinal deslocado $\tilde{y}(t) = \tilde{x}(t - \tau)$ **continua sendo real**, logo $b_{-k} = b_k^*$ permanece válida. Algebricamente:
   $$b_{-k} = a_{-k}\,e^{+jk\omega_0\tau} = a_k^*\,\left(e^{-jk\omega_0\tau}\right)^* = \left(a_k\,e^{-jk\omega_0\tau}\right)^* = b_k^*$$
3. **Extrair módulo e fase de $b_k$ (para $k = 0$ e $k \ge 1$):**
   - Para $k = 0$: $B_0 = b_0 = a_0\,e^{0} = a_0 = A_0$.
   - Para $k \ge 1$: escrevendo $a_k = \lvert a_k\rvert e^{j\theta_k}$, temos:
     $$b_k = \lvert a_k\rvert e^{j\theta_k}\cdot e^{-jk\omega_0\tau} = \lvert a_k\rvert\,e^{j(\theta_k - k\omega_0\tau)}$$
   - Como $\lvert e^{-jk\omega_0\tau}\rvert = 1$ sempre, o módulo **não muda**: $\lvert b_k\rvert = \lvert a_k\rvert \implies B_k = 2\lvert b_k\rvert = 2\lvert a_k\rvert = A_k$.
   - Já a fase recebe um deslocamento linear em $k$: $\phi_k = \theta_k - k\omega_0\tau$.

#### Jeito 2 — Conferência Instantânea em 1 Linha (direto nos cossenos!)
Basta trocar $t$ por $(t - \tau)$ na forma compacta dada no enunciado:
$$\tilde{y}(t) = \tilde{x}(t - \tau) = A_0 + \sum_{k=1}^{\infty} A_k\cos\!\big(k\omega_0(t - \tau) + \theta_k\big) = A_0 + \sum_{k=1}^{\infty} A_k\cos\!\big(k\omega_0 t + (\theta_k - k\omega_0\tau)\big)$$
Comparando diretamente com $B_0 + \sum_{k=1}^{\infty} B_k\cos(k\omega_0 t + \phi_k)$, lê-se imediatamente: **$B_0 = A_0$**, **$B_k = A_k$** e **$\phi_k = \theta_k - k\omega_0\tau$**.

### Análise das Alternativas
- **A) Incorreta:** uma exponencial complexa pura tem módulo unitário ($\lvert e^{-jk\omega_0\tau}\rvert = 1$), nunca alterando o módulo $B_k$ por $\cos(k\omega_0\tau)$.
- **B) Incorreta:** a simetria conjugada $b_{-k} = b_k^*$ depende apenas de o sinal ser **real** (não exige paridade!). Deslocar um sinal real produz outro sinal real, logo a forma compacta só de cossenos continua válida.
- **C) Correta:** todos os resultados ($b_k = a_k e^{-jk\omega_0\tau}$, $b_{-k} = b_k^*$, $B_0 = A_0$, $B_k = A_k$ e $\phi_k = \theta_k - k\omega_0\tau$) batem exatamente com a dedução.
- **D) Incorreta:** omite o fator $k$ na fase ($\theta_k - \omega_0\tau$). Como a $k$-ésima harmônica tem frequência $k\omega_0$, o atraso $\tau$ gera fase $-k\omega_0\tau$ proporcional à ordem $k$.
- **E) Incorreta:** inverte o sinal da fase para $+k\omega_0\tau$ (que corresponderia a um adiantamento $\tilde{x}(t + \tau)$, e não ao atraso $\tilde{x}(t - \tau)$).

---

## Questão 4 (2,5 pts)

### Enunciado
A análise de Sistemas Lineares e Invariantes no Tempo (SLIT) discretos é frequentemente simplificada pela transição entre os domínios do tempo e da frequência, uma vez que operações complexas no tempo correspondem a operações algébricas elementares na frequência. Pode-se demonstrar que a resposta de um sistema dada pela convolução $y[n] = x[n] \ast h[n]$ equivale ao produto das respectivas Transformadas de Fourier de Tempo Discreto (DTFT), $Y(e^{j\Omega}) = X(e^{j\Omega}) H(e^{j\Omega})$. Considerando que as sequências envolvidas são absolutamente somáveis, pode-se inverter a ordem dos somatórios e realizar a mudança de variável adequada. A expressão obtida imediatamente antes de se fatorar os termos independentes para fora do somatório interno é dada por uma das alternativas abaixo. Marque apenas a correta.

- **A)** $Y(e^{j\Omega}) = \displaystyle\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m-k]\,e^{-j\Omega m}\right)$
- **B)** $Y(e^{j\Omega}) = \displaystyle\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m-k)}\right)$
- **C)** $Y(e^{j\Omega}) = \displaystyle\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-k}^{\infty} h[m]\,e^{-j\Omega(m+k)}\right)$
- **D)** $Y(e^{j\Omega}) = \displaystyle\sum_{m=-\infty}^{\infty} h[m]\left(\sum_{k=-\infty}^{\infty} x[k]\,e^{-j\Omega(m-k)}\right)$
- **E)** $Y(e^{j\Omega}) = \displaystyle\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m+k)}\right)$

### Gabarito: **Alternativa E**

### Resolução Passo a Passo
1. **Definição da DTFT de $y[n]$:**
   $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{\infty} y[n]\,e^{-j\Omega n}$$
2. **Substituir a soma de convolução $y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n-k]$:**
   $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{\infty}\left(\sum_{k=-\infty}^{\infty} x[k]\,h[n-k]\right)e^{-j\Omega n}$$
3. **Inverter a ordem dos somatórios e colocar $x[k]$ em evidência fora do somatório em $n$** (pois $x[k]$ não depende de $n$):
   $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{\infty} x[k]\left(\sum_{n=-\infty}^{\infty} h[n-k]\,e^{-j\Omega n}\right)$$
4. **Fazer a mudança de variável $m = n - k$ no somatório interno:**
   - Isolando $n$: **$n = m + k$**.
   - **Limites:** para $k$ fixo, quando $n$ percorre $(-\infty, +\infty)$, $m = n - k$ continua percorrendo **$(-\infty, +\infty)$**!
   - Substituindo $n - k = m$ e $n = m + k$:
   $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m+k)}\right) \quad \longleftarrow \text{EXATAMENTE A ALTERNATIVA E!}$$
5. *(Passo final da demonstração — fatorando $e^{-j\Omega k}$ para fora do somatório em $m$)*:
   $$Y(e^{j\Omega}) = \left(\sum_{k=-\infty}^{\infty} x[k]\,e^{-j\Omega k}\right)\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega m}\right) = X(e^{j\Omega})\,H(e^{j\Omega})$$

### Análise das Alternativas
- **A) Incorreta:** apenas renomeou $n \to m$ sem fazer a mudança de variável $m = n - k$ (manteve $h[m-k]$).
- **B) Incorreta:** errou o sinal ao isolar $n$ em $m = n - k$ (colocou $m - k$ no expoente em vez de $m + k$).
- **C) Incorreta:** pegadinha no limite inferior do somatório interno (`m = -k` em vez de `m = -\infty`! Somar ou subtrair $k$ finito de $-\infty$ continua sendo $-\infty$).
- **D) Incorreta:** misturou os índices e manteve $m - k$ errado no expoente.
- **E) Correta:** limites corretos ($-\infty$ a $+\infty$), argumento limpo $h[m]$ e expoente exato $e^{-j\Omega(m+k)}$.
