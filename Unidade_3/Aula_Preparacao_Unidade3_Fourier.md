# Aula Completa e Guia de Sobrevivência — 3ª Prova de Sinais e Sistemas (TEC 412)

**Foco:** Série de Fourier, Transformada de Fourier e Resposta em Frequência (Contínuo e Discreto)  
**Baseado em:** *3ª Lista de Exercícios*, *3ª Avaliação Antiga (Prof. Dr. Edgar Silva Júnior)* e *Oppenheim & Willsky (2ª ed.)*

---

## Como usar este guia (se você está perdido no assunto)

Este material foi feito para você conseguir **entender do zero**, **decorar os passos mecânicos** quando bater o branco na prova e **checar suas contas com macetes**.

1. **Primeiro**, leia o **Módulo 0** (tradução de símbolos + kit de sobrevivência). Quase toda dificuldade nessa prova não é Fourier — é travar em $j$, $e^{j\theta}$ e integrais com exponencial complexa.
2. **Depois**, leia o **Módulo 1** (o mapa mental simples de cada ferramenta).
3. **Em seguida**, use o **Módulo 2**, que tem **o passo a passo exato de CADA tipo de questão** da sua lista e da prova antiga, com **macetes sem cortar caminho** (para garantir nota total) e **atalhos de conferência** (para saber em 10 segundos se você acertou).
4. **No dia da prova**, revise o **Módulo 3** (Cola de Bolso + Checklist Anti-Zero).

---

## Raio-X da Prova Antiga e da 3ª Lista

Olhe como a prova antiga e a lista conversam diretamente:

| Onde aparece | O que pede | Tipo de Receita neste Guia |
| :--- | :--- | :--- |
| **Prova Antiga Q1 (4,5 pts)** e **Lista 3 Q4** | Mostrar que sinal contínuo periódico real = componente DC + soma de cossenos | **TIPO 1** (Decoreba estratégica!) |
| **Prova Antiga Q2 (5,5 pts)** e **Lista 3 Q3** | Transformada + Série de Fourier ($T_0 = 1\text{ s}$) do pulso retangular $\Pi(t/T)$ + gráficos + conclusão | **TIPO 2** (Vale mais da metade da prova!) |
| **Lista 3 Q2** | Resposta em frequência $H(e^{j\Omega})$ de $h[n]=1$ para $0 \le n \le N-1$ + gráficos + conclusão | **TIPO 6A** |
| **Lista 3 Q5** (*Oppenheim 3.1 e 3.21*) | Dados os coeficientes $a_k$, escrever $x(t) = \sum A_k \cos(\omega_k t + \phi_k)$ | **TIPO 3** |
| **Lista 3 Q5** (*Oppenheim 3.3*) | Dado $x(t)$ com senos/cossenos, achar $\omega_0$ e $a_k$ | **TIPO 4** |
| **Lista 3 Q5** (*Oppenheim 3.4*) | Onda quadrada: calcular $a_k$ pela integral de análise | **TIPO 5** |
| **Lista 3 Q6** (*Oppenheim 3.38*) | Calcular a resposta em frequência $H(e^{j\Omega})$ de $h[n]$ com 5 amostras | **TIPO 6B** |
| **Lista 3 Q7** (*Oppenheim 6.1*) | Sistema LIT com entrada $\cos(\omega_0 t + \phi_0)$: achar ganho $A$ e atraso $t_0$ | **TIPO 7** |
| **Lista 3 Q8 (NOVA — falada em sala!)** | Mostrar que convolução discreta $y[n] = x[n] \ast h[n]$ equivale ao produto $Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$ | **TIPO 8** (Altíssima chance na prova!) |

> **Observação de ouro:** A prova antiga inteira (10,0 pontos) foi literalmente formada pelas **Questões 3 e 4 da 3ª Lista**, e o professor acabou de acrescentar a **Questão 8** avisando que é pertinente ao que foi falado em sala! Dominar os **Tipos 1, 2 e 8** te dá a espinha dorsal da prova, e dominar os Tipos 3 a 7 te blinda contra qualquer variação da lista.

---

# MÓDULO 0 — Tradutor de Símbolos e Kit de Sobrevivência

Antes de fazer qualquer questão de Fourier, você precisa parar de ter medo dos símbolos. Aqui está a tradução de **todos** eles em português claro.

## 0.1 Dicionário de Símbolos (Sem Economês)

| Símbolo | Como se lê | O que significa na prática |
| :--- | :--- | :--- |
| $j$ | "jota" (unidade imaginária) | É o famoso $i$ da matemática: $j = \sqrt{-1}$, logo $j^2 = -1$. Na Engenharia usa-se $j$ para não confundir com corrente elétrica $i$. |
| $z^*$ | "z conjugado" | Número complexo com o **sinal da parte imaginária trocado**. Ex: se $z = 3 + 4j$, então $z^* = 3 - 4j$. Se $z = r e^{j\theta}$, então $z^* = r e^{-j\theta}$. |
| $\lvert z \rvert$ | "módulo / magnitude de z" | O "tamanho" (sempre real e $\ge 0$) do número complexo. Se $z = a + bj$, $\lvert z \rvert = \sqrt{a^2 + b^2}$. Se $z = r e^{j\theta}$ (com $r>0$), $\lvert z \rvert = r$. |
| $\measuredangle z$ (ou $\arg z$) | "fase / ângulo de z" | O ângulo do número complexo no plano. Se $z = r e^{j\theta}$ (com $r > 0$), $\measuredangle z = \theta$. Se $z$ for real negativo, $\measuredangle z = \pm\pi$. |
| $t$ e $n$ | tempo contínuo e discreto | $t \in \mathbb{R}$ (linha contínua, usa **integral** $\int$); $n \in \mathbb{Z}$ (amostras inteiras, usa **somatório** $\sum$). |
| $T$ ou $T_0$ | período fundamental | Tempo que um sinal periódico leva para completar 1 ciclo e se repetir. |
| $\omega_0$ | "ômega zero" (freq. fundamental) | Velocidade angular do ciclo fundamental em rad/s: $\omega_0 = \dfrac{2\pi}{T_0}$. |
| $k$ | índice da harmônica | Número inteiro ($\dots, -2, -1, 0, 1, 2, \dots$) que diz qual múltiplo de $\omega_0$ estamos olhando ($k\omega_0$). |
| $a_k$ | coeficiente da Série de Fourier | O "peso" (pode ser complexo!) da frequência $k\omega_0$ na receita do sinal periódico. |
| $a_0$ (ou DC) | componente DC (nível médio) | O coeficiente de $k=0$ (frequência zero). É literalmente o **valor médio** do sinal em um período. |
| $X(j\omega)$ | Transformada de Fourier (CTFT) | Espectro **contínuo** de um sinal aperiódico $x(t)$. |
| $H(j\omega)$ | Resposta em frequência contínua | Como um sistema contínuo $h(t)$ amplifica/atenua ($\lvert H \rvert$) e atrasa ($\measuredangle H$) cada frequência $\omega$. |
| $H(e^{j\Omega})$ ou $H(e^{j\omega})$ | Resposta em frequência discreta | **Atenção!** O Prof. Edgar usa $\Omega$ (ômega maiúsculo) para frequência discreta e o Oppenheim usa $\omega$ minúsculo. **Significam a mesma coisa!** Sempre olhe para o $e^{j(\cdot)}$: se tem $e^{j\Omega}$ ou $e^{j\omega}$, é tempo **discreto**. |
| $\Pi\left(\dfrac{t}{T}\right)$ | pulso retangular ("porta" / "rect") | Vale $1$ no intervalo de largura $T$ centrado no zero (ou seja, de $-\frac{T}{2}$ até $+\frac{T}{2}$) e $0$ fora dele. |

---

## 0.2 Os 4 Pilares de Números Complexos (Decore isso e acabou o sofrimento)

### Pilar 1: A Rosa dos Ventos Complexa

Todo número complexo $a + bj$ é simplesmente uma **setinha (vetor)** desenhada no plano saindo da origem $(0,0)$:
- O **eixo horizontal (X)** é a parte **real** (sem $j$): direita é $+$, esquerda é $-$.
- O **eixo vertical (Y)** é a parte **imaginária** (com $j$): cima é $+j$, baixo é $-j$.

Na **forma polar**, em vez de dar as coordenadas $(x,y)$, descrevemos a setinha pelo seu **tamanho $r$** (módulo, sempre $\ge 0$) e pela sua **direção $\theta$** (ângulo/fase, medido a partir da direita no sentido anti-horário):
$$z = \underbrace{r}_{\text{tamanho}} \cdot e^{j\overbrace{\theta}^{\text{direção}}}$$

Para números "puros" (só reais ou só imaginários), a setinha aponta exatamente para **Leste, Norte, Oeste ou Sul**:

```text
               +j = e^(+j π/2)   [cima: +90°]
                      ^
                      |
  -1 = e^(±jπ)  <-----+----->  +1 = e^(j 0)  [direita: 0°]
  [esquerda: ±180°]   |
                      v
               -j = e^(-j π/2)   [baixo: -90°]
```

> 📌 **Nota — De onde saem esses 4 valores?**  
> Basta substituir os 4 ângulos na fórmula de Euler $e^{j\theta} = \cos\theta + j\operatorname{sen}\theta$:
> - Direita ($\theta = 0 = 0^\circ$): $e^{j0} = \cos(0^\circ) + j\operatorname{sen}(0^\circ) = 1 + 0j = \mathbf{+1}$
> - Cima ($\theta = +\frac{\pi}{2} = +90^\circ$): $e^{j\pi/2} = \cos(90^\circ) + j\operatorname{sen}(90^\circ) = 0 + j(1) = \mathbf{+j}$
> - Esquerda ($\theta = \pm\pi = \pm 180^\circ$): $e^{\pm j\pi} = \cos(\pm 180^\circ) + j\operatorname{sen}(\pm 180^\circ) = -1 + 0j = \mathbf{-1}$ *(girar $+180^\circ$ ou $-180^\circ$ cai no mesmo lugar!)*
> - Baixo ($\theta = -\frac{\pi}{2} = -90^\circ$): $e^{-j\pi/2} = \cos(-90^\circ) + j\operatorname{sen}(-90^\circ) = 0 + j(-1) = \mathbf{-j}$

Quando há um número $A > 0$ multiplicando, pense como um **GPS (quantos passos andar + para qual lado virar)**. Na forma exponencial $A \cdot e^{j\theta}$, o **$A$ é sempre positivo** (comprimento de régua!) e nunca carrega sinal de menos nem $j$ — quem guarda o lado é o $e^{j\theta}$:
- **Número real positivo ($+A = A \cdot (+1)$ $\to$ Direita):** tamanho $= A$, ângulo $= 0$. Ex: $2 = \mathbf{2\,e^{j0}}$.
- **Número real negativo ($-A = A \cdot (-1)$ $\to$ Esquerda):** o tamanho continua positivo ($A$!), e o sinal de menos vira a seta para a esquerda ($\pi\text{ rad} = 180^\circ$, pois $e^{j\pi} = -1$). Ex: $-5 = 5 \cdot (-1) = \mathbf{5\,e^{j\pi}}$.
- **Imaginário puro positivo ($+Aj = A \cdot (+j)$ $\to$ Cima):** tamanho $= A$ (sem o $j$!), ângulo $= +\dfrac{\pi}{2}$ ($+90^\circ$, pois $e^{j\pi/2} = +j$). Ex: $4j = 4 \cdot (+j) = \mathbf{4\,e^{j\pi/2}}$.
- **Imaginário puro negativo ($-Aj = A \cdot (-j)$ $\to$ Baixo):** tamanho $= A$ (sem o menos e sem o $j$!), ângulo $= -\dfrac{\pi}{2}$ ($-90^\circ$, pois $e^{-j\pi/2} = -j$). Ex: $-2j = 2 \cdot (-j) = \mathbf{2\,e^{-j\pi/2}}$.

> **Macete essencial (nunca deixe $j$ no denominador!):**
> $$\frac{1}{j} = -j \qquad \text{e} \qquad \frac{1}{-j} = +j$$
> - **Onde aparece:** Toda vez que você abre um seno por Euler! Ex.: $4\operatorname{sen}(\omega_0 t) = 4\frac{e^{j\omega_0 t} - e^{-j\omega_0 t}}{2j} = \frac{2}{j}e^{j\omega_0 t} - \frac{2}{j}e^{-j\omega_0 t}$. Com $j$ embaixo, parece positivo, mas na verdade aponta para **baixo** ($-2j$)!
> - **Jeito 1 (por $j^2 = -1$):** multiplique em cima e embaixo por $j$: $\frac{1}{j} = \frac{1\cdot j}{j\cdot j} = \frac{j}{-1} = \mathbf{-j}$ (e $\frac{1}{-j} = -(-j) = \mathbf{+j}$).
> - **Jeito 2 (pelo expoente):** subir do denominador troca o sinal do expoente! Como $j = e^{+j\pi/2}$, temos $\frac{1}{j} = \frac{1}{e^{+j\pi/2}} = e^{-j\pi/2} = \mathbf{-j}$.

### Pilar 2: As Fórmulas de Euler (O coração de TUDO)
Decore as duas formas de ir e voltar entre exponencial e seno/cosseno:

1. **Abrir uma exponencial:**
   $$e^{j\theta} = \cos\theta + j\operatorname{sen}\theta \qquad \text{e} \qquad e^{-j\theta} = \cos\theta - j\operatorname{sen}\theta$$

2. **Juntar duas exponenciais em cosseno ou seno (USO MÁXIMO NA PROVA!):**
   $$\cos\theta = \frac{e^{j\theta} + e^{-j\theta}}{2} \quad \Longleftrightarrow \quad \boxed{e^{j\theta} + e^{-j\theta} = 2\cos\theta}$$
   $$\operatorname{sen}\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j} \quad \Longleftrightarrow \quad \boxed{e^{j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta}$$

> 📌 **Nota — De onde saem essas duas fórmulas?**  
> Pegue as duas linhas do item 1 ($e^{j\theta} = \cos\theta + j\operatorname{sen}\theta$ e $e^{-j\theta} = \cos\theta - j\operatorname{sen}\theta$):
> - **Somando as duas:** o $+j\operatorname{sen}\theta$ cancela com $-j\operatorname{sen}\theta$, sobrando $e^{j\theta} + e^{-j\theta} = 2\cos\theta$.
> - **Subtraindo a segunda da primeira:** o $\cos\theta$ cancela com $-\cos\theta$, sobrando $e^{j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta$.
> *(Se esquecer qual tem $j$ embaixo na hora da prova, faça essa soma/subtração de 2 segundos no rascunho!)*

> **Pegadinha clássica (sinal invertido no seno!):**
> Se aparecer $e^{-j\theta} - e^{j\theta}$ (o negativo na frente!), basta colocar $-1$ em evidência:
> $$\boxed{e^{-j\theta} - e^{j\theta} = -2j\operatorname{sen}\theta}$$
> Isso aparece na Questão 2 da Prova, na Questão 3 da Lista e no Ex. 3.38!

### Pilar 3: Macetes de Conjugado e Exponenciais de $\pi$
1. **Soma de complexo com seu conjugado:**
   $$\boxed{z + z^* = 2\,\text{Re}\{z\}}$$
   *(Se $z = a + bj$, então $(a+bj) + (a-bj) = 2a = 2\,\text{Re}\{z\}$.)*

2. **Exponenciais de múltiplos inteiros $k$ de $\pi$ ($k \in \{\dots, -2, -1, 0, 1, 2, \dots\}$):**
   - $\boxed{e^{\pm j 2\pi k} = 1}$ (para qualquer inteiro $k$)
   - $\boxed{e^{\pm j \pi k} = (-1)^k}$ ($+1$ se $k$ é par; $-1$ se $k$ é ímpar)

   > 📌 **Nota — De onde saem esses dois resultados? (2 jeitos fáceis de enxergar)**
   >
   > **Jeito 1 — Pelo círculo trigonométrico (voltas e meias-voltas):**
   > - **$e^{\pm j 2\pi k} = 1$:** Lembre que $2\pi\text{ rad} = 360^\circ$ (uma volta completa). Multiplicar por um inteiro $k$ significa dar $k$ voltas completas — você **sempre para na direita ($0^\circ$)**, onde $\cos = 1$ e $\operatorname{sen} = 0$. Logo:
   >   $$e^{\pm j 2\pi k} = \underbrace{\cos(2\pi k)}_{=1} \pm j\underbrace{\operatorname{sen}(2\pi k)}_{=0} = 1$$
   > - **$e^{\pm j \pi k} = (-1)^k$:** Lembre que $\pi\text{ rad} = 180^\circ$ (**meia volta**). A cada meia volta, o seno é **sempre $0$** (estamos sempre no eixo horizontal!), e o cosseno fica **alternando** entre direita ($+1$) e esquerda ($-1$):
   >   - $k = 0 \implies 0^\circ \implies \cos(0) = +1 = (-1)^0$
   >   - $k = 1 \implies 180^\circ \implies \cos(\pi) = -1 = (-1)^1$
   >   - $k = 2 \implies 360^\circ \implies \cos(2\pi) = +1 = (-1)^2$
   >   - $k = 3 \implies 540^\circ \implies \cos(3\pi) = -1 = (-1)^3$
   >   - $k = -1 \implies -180^\circ \implies \cos(-\pi) = -1 = (-1)^{-1}$
   >   
   >   Ou seja: $(-1)^k$ é só o jeito matemático compacto de escrever **"$+1$ quando $k$ é par, $-1$ quando $k$ é ímpar"**! E como $\operatorname{sen}(\pi k) = 0$, o sinal $\pm$ na frente do $j$ nem muda nada!
   >
   > **Jeito 2 — Pela regra de potência (1 linha!):**  
   > Usando a Rosa dos Ventos ($e^{\pm j\pi} = -1$ e $e^{\pm j2\pi} = 1$) e a regra $e^{a \cdot k} = (e^a)^k$:
   > $$e^{\pm j 2\pi k} = \left(e^{\pm j 2\pi}\right)^k = (1)^k = 1 \qquad \text{e} \qquad e^{\pm j \pi k} = \left(e^{\pm j \pi}\right)^k = (-1)^k$$

3. **Módulo de qualquer exponencial imaginária pura é sempre 1:**
   $$\left|e^{j\cdot(\text{qualquer coisa real})}\right| = 1$$
   *(Na prática da prova: ao tirar o módulo $|X(j\omega)|$ ou $|H(e^{j\Omega})|$, qualquer termo $e^{j\theta}$ que esteja multiplicando ou dividindo **vira $1$ e some da conta do módulo**!)*
   > 📌 **Nota — Por que dá sempre $1$ mesmo se o expoente parecer gigante?**
   > 1. **Intuição do Ponteiro de Relógio:** Quando o expoente **não** tem $j$ (ex: $e^{10}$ ou $e^{-2t}$), o número estica ou encolhe. Mas quando tem **$j$ multiplicando um número real $\theta$**, o expoente **não estica nada — ele só GIRA!** Pense num ponteiro de relógio de **$1\text{ metro}$** preso na origem: se ele girar $30^\circ$, $180^\circ$ ou $-500\pi$, o comprimento do ponteiro continua sendo **$1\text{ metro}$**!
   > 2. **Conta por Pitágoras ($\sqrt{a^2 + b^2}$):** Pela fórmula de Euler, $e^{j\theta} = \underbrace{\cos\theta}_{\text{base } a} + j\underbrace{\operatorname{sen}\theta}_{\text{altura } b}$. O módulo de $a + jb$ é a hipotenusa do triângulo retângulo de base $a$ e altura $b$ (**atenção:** entram só os números reais $a$ e $b$, **sem o $j$** dentro da raiz!):
   >    $$\left|e^{j\theta}\right| = \sqrt{(\cos\theta)^2 + (\operatorname{sen}\theta)^2} = \sqrt{1} = 1$$
   >    Porque $\cos^2(\text{qualquer ângulo}) + \operatorname{sen}^2(\text{mesmo ângulo}) = 1$ sempre!
   > 3. **Quando NÃO dá $1$?** Somente se houver uma parte **sem $j$** no expoente! Ex.: em $e^{-2t}e^{-j\omega t}$, a parte sem $j$ ($e^{-2t}$) muda o tamanho e a parte com $j$ ($e^{-j\omega t}$) tem módulo $1$, logo $|e^{-2t}e^{-j\omega t}| = e^{-2t}\cdot 1 = e^{-2t}$.

### Pilar 4: As 3 Ferramentas Algébricas que Destravam Todas as Contas

1. **A única integral que cai nessa prova:**
   $$\int e^{-j\alpha t} \, dt = \frac{e^{-j\alpha t}}{-j\alpha} \qquad (\text{SOMENTE se } \alpha \ne 0!)$$
   > **Regra de ouro:** Sempre que houver um parâmetro ($k$ ou $\omega$) no denominador da integral, **faça o caso $\alpha = 0$ SEPARADO antes de integrar**, substituindo $e^0 = 1$!

2. **A soma de PG finita (para tempo discreto):**
   $$\sum_{n=0}^{N-1} r^n = \frac{1 - r^N}{1 - r} \qquad (\text{se } r \ne 1; \text{ se } r = 1, \text{ a soma vale } N)$$
   > 📌 **Nota — Se der branco na prova, deduza em 3 linhas:**  
   > Chame a soma de $S = 1 + r + r^2 + \dots + r^{N-1}$. Multiplique tudo por $r$: $rS = r + r^2 + \dots + r^{N-1} + r^N$. Subtraia a segunda da primeira (todos os termos do meio cancelam!):
   > $$S - rS = 1 - r^N \implies S(1 - r) = 1 - r^N \implies S = \frac{1 - r^N}{1 - r}$$

3. **O "Macete da Metade do Expoente" (Half-Angle Trick):**
   Sempre que você vir $1 - e^{-j\theta}$, **coloque metade do expoente em evidência** ($e^{-j\theta/2}$):
   $$1 - e^{-j\theta} = e^{-j\theta/2}\left(e^{+j\theta/2} - e^{-j\theta/2}\right) = e^{-j\theta/2} \cdot 2j\operatorname{sen}\left(\frac{\theta}{2}\right)$$
   > 📌 **Nota — De onde surgiu o $+j\theta/2$ dentro dos parênteses?**  
   > Faça a distributiva de volta usando a regra de soma de expoentes ($e^a \cdot e^b = e^{a+b}$):
   > - Primeiro termo: $e^{-j\theta/2} \cdot e^{+j\theta/2} = e^{-\frac{j\theta}{2} + \frac{j\theta}{2}} = e^0 = \mathbf{1}$.
   > - Segundo termo: $e^{-j\theta/2} \cdot \left(-e^{-j\theta/2}\right) = -e^{-\frac{j\theta}{2} - \frac{j\theta}{2}} = \mathbf{-e^{-j\theta}}$.
   > 
   > E o que sobrou dentro dos parênteses ($e^{+j\theta/2} - e^{-j\theta/2}$) é exatamente $2j\operatorname{sen}(\theta/2)$ por Euler! Isso transforma uma diferença feia em **Módulo $\times$ Fase** na hora (usado direto na **Questão 2 da Lista**).

---

## 0.3 Como Desenhar Magnitude e Fase Sem Chutar (Regra do Sinal Negativo)

Toda vez que uma resposta $F(\omega)$ é escrita como:
$$F(\omega) = R(\omega) \cdot e^{j\psi(\omega)}$$
onde $R(\omega)$ é uma função **real** (que pode ficar positiva ou negativa, como $\frac{\operatorname{sen}(\alpha)}{\alpha}$) e $\psi(\omega)$ é uma fase real:

1. **Gráfico de Magnitude $|F(\omega)|$:**
   - Como $|e^{j\psi(\omega)}| = 1$, basta pegar o **valor absoluto** de $R(\omega)$:
     $$|F(\omega)| = |R(\omega)|$$
   - **Macete visual:** Desenhe $R(\omega)$ normalmente e **rebata para cima** todas as barrigas que ficarem abaixo do eixo horizontal!

2. **Gráfico de Fase $\measuredangle F(\omega)$:**
   - Onde $R(\omega) > 0$: o sinal $+$ não muda ângulo nenhum $\implies \measuredangle F(\omega) = \psi(\omega)$.
   - Onde $R(\omega) < 0$: lembre que $-1 = e^{\pm j\pi}$! Então um valor negativo **soma $\pm \pi$ na fase** $\implies \measuredangle F(\omega) = \psi(\omega) \pm \pi$.
   - **Resumo visual:** Toda vez que $R(\omega)$ cruza o zero e troca de sinal, o gráfico de fase dá um **degrau (salto) de $\pi$**!
   - Caso especial: se $F(\omega)$ é puramente real ($\psi(\omega) = 0$, como na Questão 3 da Lista), a fase só alterna entre **$0$** (onde $F > 0$) e **$\pm \pi$** (onde $F < 0$).

> 📌 **Nota — Prova algébrica do salto de $\pi$:**  
> Quando $R(\omega)$ é negativo, podemos escrever $R(\omega) = (-1)\cdot|R(\omega)| = e^{\pm j\pi} \cdot |R(\omega)|$. Substituindo em $F(\omega)$:
> $$F(\omega) = \underbrace{|R(\omega)|}_{\ge 0\text{ (módulo)}} \cdot e^{\pm j\pi} \cdot e^{j\psi(\omega)} = |R(\omega)| \cdot e^{j\big(\psi(\omega) \pm \pi\big)}$$
> Assim fica transparente: o módulo continua $|R(\omega)|$, mas o expoente (a fase) ganhou um $\pm\pi$!

---

# MÓDULO 1 — Entendendo o Todo em 3 Minutos

Imagine um acorde de violão (um sinal no tempo). A análise de Fourier é apenas um "prisma" que separa o acorde nas **notas individuais** (frequências) e diz **quão forte** (magnitude) e **em que momento** (fase) cada nota entra.

## As 4 Ferramentas da Prova — Quando usar qual?

| Tipo de Sinal / Sistema | Ferramenta | Fórmula Principal (Análise) | Tipo de Espectro |
| :--- | :--- | :--- | :--- |
| **Contínuo e Periódico** $x(t)$ (período $T_0$, $\omega_0 = \frac{2\pi}{T_0}$) | **Série de Fourier (CTFS)** | $a_k = \dfrac{1}{T_0}\displaystyle\int_{T_0} x(t)e^{-jk\omega_0 t}\,dt$ | **Discreto** (raias nos inteiros $k$, ou em $\omega = k\omega_0$) |
| **Contínuo e Aperiódico** $x(t)$ | **Transformada de Fourier (CTFT)** | $X(j\omega) = \displaystyle\int_{-\infty}^{\infty} x(t)e^{-j\omega t}\,dt$ | **Contínuo** (curva suave para todo $\omega \in \mathbb{R}$) |
| **Sistema LIT Contínuo** $h(t)$ | **Resp. em Frequência Contínua** | $H(j\omega) = \displaystyle\int_{-\infty}^{\infty} h(t)e^{-j\omega t}\,dt$ | **Contínuo** em $\omega$ |
| **Sistema LIT Discreto** $h[n]$ | **Resp. em Frequência Discreta (DTFT)** | $H(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{\infty} h[n]e^{-j\Omega n}$ | **Contínuo e Periódico** em $\Omega$ (período $2\pi$) |

> **Equação de Síntese (reconstruir o sinal periódico a partir dos $a_k$):**
> $$x(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$$

## A Propriedade Mágica das Autofunções (Usada nos Exs. 3.38 e 6.1)

Em qualquer sistema LIT (Linear e Invariante no Tempo):
- Se a entrada for uma exponencial complexa pura $e^{j\omega_0 t}$, a saída é a **mesma exponencial**, só multiplicada pelo número complexo $H(j\omega_0)$:
  $$e^{j\omega_0 t} \xrightarrow{\;\text{Sistema LIT } h(t)\;} H(j\omega_0) \cdot e^{j\omega_0 t}$$
- Se a entrada for periódica com coeficientes $a_k$, a saída também é periódica com coeficientes:
  $$b_k = a_k \cdot H(jk\omega_0) \quad (\text{contínuo}) \qquad \text{ou} \qquad b_k = a_k \cdot H(e^{jk\Omega_0}) \quad (\text{discreto})$$
- Se a entrada for um cosseno $\cos(\omega_0 t + \phi_0)$ e $h(t)$ for real, a saída é o **mesmo cosseno**, multiplicado pela magnitude e somado com a fase:
  $$\cos(\omega_0 t + \phi_0) \xrightarrow{\;\text{Sistema LIT real}\;} |H(j\omega_0)|\cos\Big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\Big)$$

---

# MÓDULO 2 — Passo a Passo de TODOS os Tipos de Questão (Lista + Prova)

---

## TIPO 1 — Demonstração: Sinal Real Periódico = DC + Soma de Cossenos
**Cai em:** *Questão 1 da 3ª Avaliação Antiga (4,5 pts)* e *Questão 4 da 3ª Lista*.

> **Enunciado:** *"Mostre, usando série de Fourier, que um sinal de tempo contínuo periódico e real pode ser representado como uma somatória ponderada e harmonicamente relacionada de cossenos e da componente dc."*

### Receita Decorável em 6 Passos (Sem Cortar Caminho — Nota Máxima)

Guarde o roteiro mental: **1. Escreve a Série $\to$ 2. Prova $a_{-k}=a_k^*$ $\to$ 3. Separa $k=0$, $k>0$, $k<0$ $\to$ 4. Junta $+k$ e $-k$ $\to$ 5. Coloca $a_k$ na forma polar $\to$ 6. Aplica Euler e fecha!**

#### Passo 1: Partir da representação em Série de Fourier exponencial
Seja $x(t)$ um sinal contínuo periódico com período $T_0$ e frequência fundamental $\omega_0 = \frac{2\pi}{T_0}$. Sua representação em Série de Fourier é:
$$x(t) = \sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$$

#### Passo 2: Usar a hipótese de que $x(t)$ é REAL para provar $a_{-k} = a_k^*$
Como $x(t)$ é um sinal **real**, ele é igual ao seu próprio complexo conjugado: $x(t) = x^*(t)$.

Tirando o conjugado dos dois lados da série:
$$x^*(t) = \left(\sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}\right)^* = \sum_{k=-\infty}^{+\infty} a_k^* e^{-jk\omega_0 t}$$

> 📌 **Nota — Como o conjugado entrou no somatório e mudou o sinal do expoente?**  
> O conjugado de uma soma é a soma dos conjugados, e o conjugado de um produto é o produto dos conjugados. Na prática, **tirar o conjugado significa trocar o sinal de todo $j$ que aparece**:
> $$(e^{j\alpha})^* = (\cos\alpha + j\operatorname{sen}\alpha)^* = \cos\alpha - j\operatorname{sen}\alpha = e^{-j\alpha}$$
> Por isso $(a_k \cdot e^{jk\omega_0 t})^* = a_k^* \cdot e^{-jk\omega_0 t}$!

Fazemos uma troca de variável no índice do somatório: seja $m = -k$ (então $k = -m$). Como $k$ varia de $-\infty$ a $+\infty$, $m$ também percorre todos os inteiros de $-\infty$ a $+\infty$:
$$x^*(t) = \sum_{m=-\infty}^{+\infty} a_{-m}^* e^{jm\omega_0 t}$$

Renomeando o índice mudo $m$ de volta para $k$:
$$x^*(t) = \sum_{k=-\infty}^{+\infty} a_{-k}^* e^{jk\omega_0 t}$$

Como $x(t) = x^*(t)$, comparamos os coeficientes de $e^{jk\omega_0 t}$ termo a termo e obtemos a **simetria conjugada**:
$$\boxed{a_k = a_{-k}^* \quad \Longleftrightarrow \quad a_{-k} = a_k^*}$$
(Nota: para $k = 0$, temos $a_0 = a_0^*$, o que garante que a componente DC $a_0$ é um número **real**.)

#### Passo 3: Separar o somatório em $k = 0$, $k \ge 1$ e $k \le -1$
Voltamos à série original e isolamos o termo $k = 0$ (componente DC):
$$x(t) = a_0 + \sum_{k=1}^{+\infty} a_k e^{jk\omega_0 t} + \sum_{k=-\infty}^{-1} a_k e^{jk\omega_0 t}$$

#### Passo 4: Inverter o índice do somatório negativo para juntar os pares $+k$ e $-k$
No segundo somatório ($\sum_{k=-\infty}^{-1}$), substituímos $k$ por $-k$. Assim os limites passam a ir de $k = 1$ até $+\infty$:
$$x(t) = a_0 + \sum_{k=1}^{+\infty} a_k e^{jk\omega_0 t} + \sum_{k=1}^{+\infty} a_{-k} e^{-jk\omega_0 t}$$

Juntando os dois somatórios (pois agora têm os mesmos limites):
$$x(t) = a_0 + \sum_{k=1}^{+\infty} \left( a_k e^{jk\omega_0 t} + a_{-k} e^{-jk\omega_0 t} \right)$$

Substituindo o resultado do Passo 2 ($a_{-k} = a_k^*$):
$$x(t) = a_0 + \sum_{k=1}^{+\infty} \left( a_k e^{jk\omega_0 t} + a_k^* e^{-jk\omega_0 t} \right)$$

#### Passo 5: Escrever $a_k$ na forma polar
Como $a_k$ é um número complexo, podemos escrevê-lo em forma polar usando seu módulo $|a_k|$ (ou $A_k'$) e sua fase $\theta_k = \measuredangle a_k$:
$$a_k = |a_k| e^{j\theta_k} \qquad \Longrightarrow \qquad a_k^* = |a_k| e^{-j\theta_k}$$

Substituindo na equação:
$$x(t) = a_0 + \sum_{k=1}^{+\infty} \left( |a_k| e^{j\theta_k} e^{jk\omega_0 t} + |a_k| e^{-j\theta_k} e^{-jk\omega_0 t} \right)$$

Colocando $|a_k|$ em evidência e somando os expoentes:
$$x(t) = a_0 + \sum_{k=1}^{+\infty} |a_k| \left( e^{j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)} \right)$$

#### Passo 6: Aplicar a fórmula de Euler e concluir!
Usando a identidade de Euler $e^{j\alpha} + e^{-j\alpha} = 2\cos(\alpha)$, com $\alpha = k\omega_0 t + \theta_k$:
$$x(t) = a_0 + \sum_{k=1}^{+\infty} 2|a_k| \cos(k\omega_0 t + \theta_k)$$

Definindo os pesos reais $A_k = 2|a_k|$ e as fases $\phi_k = \theta_k$:
$$\boxed{x(t) = \underbrace{a_0}_{\text{componente DC}} + \underbrace{\sum_{k=1}^{+\infty} A_k \cos(k\omega_0 t + \phi_k)}_{\text{somatória ponderada e harmonicamente relacionada de cossenos}}}$$

**Frase final para fechar com chave de ouro:**
> *"Portanto, todo sinal contínuo periódico e real pode ser representado como a soma de sua componente DC ($a_0 \in \mathbb{R}$) com uma somatória ponderada (pesos $A_k = 2|a_k|$) de cossenos cujas frequências $k\omega_0$ são múltiplos inteiros da frequência fundamental $\omega_0$ (harmonicamente relacionadas). C.Q.D."*

> **Macete curto para o Passo 5-6 (Alternativa via $\text{Re}\{\cdot\}$):**
> A partir de $a_k e^{jk\omega_0 t} + a_k^* e^{-jk\omega_0 t}$, note que o segundo termo é o conjugado exato do primeiro: $(a_k e^{jk\omega_0 t})^* = a_k^* e^{-jk\omega_0 t}$.
> Usando $z + z^* = 2\,\text{Re}\{z\}$:
> $$x(t) = a_0 + \sum_{k=1}^{\infty} 2\,\text{Re}\left\{a_k e^{jk\omega_0 t}\right\} = a_0 + \sum_{k=1}^{\infty} 2\,\text{Re}\left\{|a_k| e^{j(k\omega_0 t + \theta_k)}\right\} = a_0 + \sum_{k=1}^{\infty} 2|a_k|\cos(k\omega_0 t + \theta_k)$$
> *Dica:* O caminho com **Euler explícito (Passos 5 e 6)** é mais transparente e dificilmente um professor desconta pontos por "pular etapas".

---

## TIPO 2 — Pulso Retangular $\Pi(t/T)$: Transformada, Série ($T_0 = 1\text{ s}$), Gráficos e Conclusão
**Cai em:** *Questão 2 da 3ª Avaliação Antiga (5,5 pts)* e *Questão 3 da 3ª Lista*.

> **Enunciado:** *"Calcule a transformada de Fourier e a série de Fourier de tempo contínuo para um pulso retangular $\Pi\left(\frac{t}{T}\right)$ (amplitude $1$, de $-T/2$ a $T/2$). Para o cálculo da série de Fourier, imagine que este pulso é tornado periódico com período $T_0 = 1\text{ s}$ onde $T_0 > T$. (Na Lista 3: Construa os gráficos de magnitude e fase de ambos da série e da transformada. Conclua a respeito.)"*

### Passo 0: Escrever o sinal matematicamente (sempre comece assim!)
$$x(t) = \Pi\left(\frac{t}{T}\right) = \begin{cases} 1, & -\dfrac{T}{2} \le t \le \dfrac{T}{2} \\ 0, & \text{caso contrário} \end{cases}$$

---

### PARTE A — Cálculo da Transformada de Fourier $X(j\omega)$

**Passo 1:** Escrever a definição da CTFT e ajustar os limites da integral para onde $x(t) \ne 0$:
$$X(j\omega) = \int_{-\infty}^{+\infty} x(t) e^{-j\omega t} \, dt = \int_{-T/2}^{+T/2} 1 \cdot e^{-j\omega t} \, dt$$

**Passo 2:** Tratar primeiro o caso especial $\omega = 0$ (para não dividir por zero!):
$$X(j0) = \int_{-T/2}^{+T/2} 1 \, dt = \Big[ t \Big]_{-T/2}^{+T/2} = \frac{T}{2} - \left(-\frac{T}{2}\right) = T$$

**Passo 3:** Calcular para $\omega \ne 0$:
$$X(j\omega) = \left[ \frac{e^{-j\omega t}}{-j\omega} \right]_{-T/2}^{+T/2} = \frac{e^{-j\omega T/2} - e^{+j\omega T/2}}{-j\omega}$$

**Passo 4:** Sumir com o sinal negativo do denominador multiplicando em cima e embaixo por $-1$:
$$X(j\omega) = \frac{e^{+j\omega T/2} - e^{-j\omega T/2}}{j\omega}$$

**Passo 5:** Formar o seno! Lembre que $e^{j\alpha} - e^{-j\alpha} = 2j\operatorname{sen}(\alpha)$ (aqui $\alpha = \frac{\omega T}{2}$):
$$X(j\omega) = \frac{2j \operatorname{sen}\left(\dfrac{\omega T}{2}\right)}{j\omega}$$

Corta o $j$ de cima com o $j$ de baixo:
$$\boxed{X(j\omega) = \frac{2 \operatorname{sen}\left(\dfrac{\omega T}{2}\right)}{\omega} = T \cdot \frac{\operatorname{sen}\left(\dfrac{\omega T}{2}\right)}{\dfrac{\omega T}{2}}}$$

*(Nota sobre $\text{sinc}$: usando a convenção não normalizada $\text{Sa}(u) = \frac{\operatorname{sen}(u)}{u}$, fica $X(j\omega) = T\,\text{Sa}\left(\frac{\omega T}{2}\right)$. Se o professor usar $\text{sinc}(u) = \frac{\operatorname{sen}(\pi u)}{\pi u}$, então $\frac{\omega T}{2} = \pi \left(\frac{\omega T}{2\pi}\right) \implies X(j\omega) = T\,\text{sinc}\left(\frac{\omega T}{2\pi}\right)$. **Dica segura na prova:** deixe sempre a fração explícita $\frac{2\operatorname{sen}(\omega T/2)}{\omega}$ ou $T\frac{\operatorname{sen}(\omega T/2)}{\omega T/2}$ para não haver ambiguidade na definição de sinc!)*

---

### PARTE B — Cálculo da Série de Fourier $a_k$ (Pulso periódico com $T_0 = 1\text{ s}$, $T_0 > T$)

**Passo 1:** Calcular a frequência fundamental $\omega_0$:
$$\omega_0 = \frac{2\pi}{T_0} = \frac{2\pi}{1} = 2\pi \text{ rad/s}$$

**Passo 2:** Escrever a Equação de Análise em um período simétrico $[-T_0/2, +T_0/2]$:
$$a_k = \frac{1}{T_0} \int_{-T_0/2}^{+T_0/2} x_p(t) e^{-jk\omega_0 t} \, dt$$
Como $T_0 > T$, o pulso cabe inteiro dentro do período $[-T_0/2, T_0/2]$ (ou seja, $-\frac{T_0}{2} < -\frac{T}{2} < \frac{T}{2} < \frac{T_0}{2}$). Logo, os limites da integral viram $[-T/2, +T/2]$:
$$a_k = \frac{1}{T_0} \int_{-T/2}^{+T/2} 1 \cdot e^{-jk\omega_0 t} \, dt$$

**Passo 3:** Calcular primeiro o caso $k = 0$ (componente DC):
$$a_0 = \frac{1}{T_0} \int_{-T/2}^{+T/2} 1 \, dt = \frac{T}{T_0}$$
Substituindo $T_0 = 1$:
$$\boxed{a_0 = T}$$

**Passo 4:** Calcular para $k \ne 0$:
$$a_k = \frac{1}{T_0} \left[ \frac{e^{-jk\omega_0 t}}{-jk\omega_0} \right]_{-T/2}^{+T/2} = \frac{1}{T_0} \cdot \frac{e^{+jk\omega_0 T/2} - e^{-jk\omega_0 T/2}}{jk\omega_0}$$

Usando Euler ($e^{j\alpha} - e^{-j\alpha} = 2j\operatorname{sen}(\alpha)$) e cortando o $j$:
$$a_k = \frac{1}{T_0} \cdot \frac{2 \operatorname{sen}\left(\dfrac{k\omega_0 T}{2}\right)}{k\omega_0}$$

Agora substituímos $\omega_0 = \frac{2\pi}{T_0}$ (note que $T_0 \cdot \omega_0 = 2\pi$ sempre!):
$$a_k = \frac{2 \operatorname{sen}\left(\dfrac{k \pi T}{T_0}\right)}{2\pi k} = \frac{\operatorname{sen}\left(\dfrac{k \pi T}{T_0}\right)}{k\pi}$$

Substituindo $T_0 = 1$:
$$\boxed{a_k = \frac{\operatorname{sen}(k\pi T)}{k\pi} = T \cdot \frac{\operatorname{sen}(k\pi T)}{k\pi T} \qquad (k \ne 0)}$$

**Passo 5:** Escrever a Série de Fourier completa (Equação de Síntese — não esqueça de entregar a série pronta!):
$$x_p(t) = \sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t} = T + \sum_{\substack{k=-\infty \\ k \ne 0}}^{+\infty} \frac{\operatorname{sen}(k\pi T)}{k\pi} e^{j2\pi k t}$$

> **MACETE DE CONFERÊNCIA INSTANTÂNEA (Atalho salva-vidas!):**
> Para qualquer pulso $x(t)$ tornado periódico com período $T_0 > T$, **sempre** vale:
> $$\boxed{a_k = \frac{1}{T_0} X(jk\omega_0)}$$
> 📌 **Nota — Por que isso é sempre verdade?** Compare as duas integrais que montamos:
> $$X(j\omega) = \int_{-T/2}^{+T/2} x(t) e^{-j\omega t} dt \qquad \text{vs.} \qquad a_k = \frac{1}{T_0} \int_{-T/2}^{+T/2} x(t) e^{-j(k\omega_0) t} dt$$
> É literalmente **a mesma integral**, só trocando $\omega$ por $k\omega_0$ e multiplicando por $\frac{1}{T_0}$ fora!
>
> Vamos testar nossa conta! Pegue $X(j\omega) = \frac{2\operatorname{sen}(\omega T/2)}{\omega}$, troque $\omega$ por $k\omega_0 = 2\pi k$ e divida por $T_0 = 1$:
> $$a_k = \frac{1}{1} \cdot \frac{2\operatorname{sen}\left(\frac{2\pi k \cdot T}{2}\right)}{2\pi k} = \frac{\operatorname{sen}(k\pi T)}{k\pi}$$
> **Bateu exatamente!** Na prova, faça as duas integrais separadas (sem cortar caminho!) e use esse macete no rascunho para ter 100% de certeza de que não errou nenhum fator de $2$ ou $\pi$.

---

### PARTE C — Como Construir os Gráficos de Magnitude e Fase (Lista 3 Q3)

Primeiro, ache os **zeros** de $X(j\omega) = \frac{2\operatorname{sen}(\omega T/2)}{\omega}$:
$$\operatorname{sen}\left(\frac{\omega T}{2}\right) = 0 \quad (\omega \ne 0) \iff \frac{\omega T}{2} = m\pi \iff \boxed{\omega = \frac{2\pi m}{T}}, \quad m = \pm 1, \pm 2, \pm 3, \dots$$

#### 1. Gráficos da Transformada de Fourier $X(j\omega)$ (Contínuo!)

- **Magnitude $|X(j\omega)|$:**
  - É uma curva **contínua**, **par** (espelhada), com pico principal igual a **$T$** em $\omega = 0$.
  - Toca o zero em $\pm\frac{2\pi}{T}, \pm\frac{4\pi}{T}, \pm\frac{6\pi}{T}, \dots$
  - Entre os zeros, tem lóbulos secundários cada vez menores, todos **positivos** (porque é módulo!).

```text
|X(jω)|
  ^
T |          _
  |         / \
  |        /   \
  |  _    /     \    _
  | / \  /       \  / \
--+----+---------+----+--> ω
 -4π/T -2π/T 0  2π/T 4π/T
```

- **Fase $\measuredangle X(j\omega)$:**
  - Como $X(j\omega)$ é **puramente real** (pois $x(t)$ é real e par):
    - Onde $X(j\omega) > 0$ (ex.: $-\frac{2\pi}{T} < \omega < \frac{2\pi}{T}$ e $\frac{4\pi}{T} < |\omega| < \frac{6\pi}{T}$): **fase $= 0$**.
    - Onde $X(j\omega) < 0$ (ex.: $\frac{2\pi}{T} < |\omega| < \frac{4\pi}{T}$ e $\frac{6\pi}{T} < |\omega| < \frac{8\pi}{T}$): **fase $= \pi$** (ou $-\pi$; na convenção ímpar usa-se $+\pi$ para $\omega < 0$ e $-\pi$ para $\omega > 0$, ou simplesmente $\pi$ em ambos).

```text
∠X(jω)
  ^
π |    +----+         +----+
  |    |    |         |    |
0 +----+    +---------+    +---> ω
     -4π/T -2π/T 0  2π/T 4π/T
```

#### 2. Gráficos da Série de Fourier $a_k$ (Discreto — "Palitos"!)

- Como $a_k = \frac{1}{T_0} X(jk\omega_0) = X(j \cdot 2\pi k)$ (para $T_0 = 1$):
  - **Magnitude $|a_k|$:** São **hastes/impulsos discretos (palitos)** nos pontos inteiros $k = 0, \pm 1, \pm 2, \dots$ (ou nas frequências $\omega = 2\pi k$), cuja ponta superior **encosta exatamente na curva tracejada de $|X(j\omega)|$**! Em $k = 0$, o palito tem altura $a_0 = T$.
  - **Fase $\measuredangle a_k$:** Também são **pontos discretos** em cada $k$, valendo **$0$** onde $a_k > 0$ e **$\pi$** (ou $-\pi$) onde $a_k < 0$ (exatamente amostrando o gráfico de fase de $X(j\omega)$!).

```text
|a_k|   (Tracejado = envoltória |X(jω)|/T0 ; Palitos = amostras em ω = kω0 = 2πk)
  ^
T |          o
  |         .|.
  |        o | o
  |  o    .| | |.    o
  | .|.  o | | | o  .|.
--+--+---+--+-+--+---+--> k (ou ω = 2πk)
         -2-1 0 1 2
```

*(Dica para desenhar na prova: escolha um valor ilustrativo como $T = 0{,}25\text{ s}$ no rascunho para enxergar quantos palitos cabem no lóbulo principal! Se $T = 0{,}25$ e $T_0 = 1$, os zeros caem em $k = \pm \frac{1}{T} = \pm 4$, então cabem os palitos $k = -3, -2, -1, 0, 1, 2, 3$ dentro do lóbulo central!)*

---

### PARTE D — Conclusões Prontas (Para Gabaritar o "Conclua a respeito")

Escreva estes **4 pontos objetivos**:
1. **Amostragem da Envoltória:** Os coeficientes da Série de Fourier $a_k$ são exatamente amostras da Transformada de Fourier $X(j\omega)$ tomadas nas frequências harmônicas $\omega = k\omega_0$, escaladas por $\frac{1}{T_0}$, isto é, $a_k = \frac{1}{T_0} X(jk\omega_0)$ (para $T_0 = 1$, $a_k = X(j2\pi k)$).
2. **Periodicidade no Tempo $\leftrightarrow$ Discretização na Frequência:** O pulso aperiódico possui espectro **contínuo** ($X(j\omega)$), enquanto sua versão periódica possui espectro **discreto** ($a_k$). Quando $T_0 \to \infty$, o espaçamento $\omega_0 = \frac{2\pi}{T_0}$ entre as raias tende a zero e a envoltória da série converge para a Transformada de Fourier.
3. **Propriedade de Escala Tempo-Frequência:** A largura do lóbulo principal é inversamente proporcional à duração $T$ do pulso (zeros em $\pm\frac{2\pi}{T}$). Pulsos mais estreitos no tempo ocupam uma faixa mais larga em frequência, e vice-versa.
4. **Simetria Real e Par:** Como o pulso retangular centrado na origem é **real e par**, tanto $X(j\omega)$ quanto $a_k$ são **reais e pares**, resultando em fase nula ($0$) nos lóbulos positivos e saltos de $\pi$ nos lóbulos negativos.

---

## TIPO 3 — Converter Coeficientes $a_k$ para Forma de Cossenos $\sum A_k \cos(\omega_k t + \phi_k)$
**Cai em:** *Lista 3 Q5 — Oppenheim Ex. 3.1 e Ex. 3.21*.

### Receita de 4 Passos

- **Passo 1:** Calcule $\omega_0 = \dfrac{2\pi}{T}$.
- **Passo 2:** Liste apenas os índices **$k \ge 0$** onde $a_k \ne 0$ (os negativos $k < 0$ já vêm casados com os positivos porque o sinal é real e $a_{-k} = a_k^*$!).
- **Passo 3:** Para cada $k$ positivo, transforme $a_k$ para a **forma polar** ($|a_k| e^{j\theta_k}$) usando a Rosa dos Ventos (Módulo 0.2).
- **Passo 4:** Monte cada termo usando o **Atalho Relâmpago** (provado no Tipo 1!):
  - Se $k = 0$: termo é apenas $a_0$ (ou $a_0 \cos(0\cdot t + 0)$).
  - Se $k \ge 1$:
    $$\boxed{A_k = 2|a_k|, \qquad \omega_k = k\omega_0, \qquad \phi_k = \measuredangle a_k}$$
    Termo: $A_k \cos(k\omega_0 t + \phi_k)$.

*(Modo "Sem Cortar Caminho": substitua os $a_k$ diretamente em $x(t) = \sum a_k e^{jk\omega_0 t}$, junte os pares $+k$ e $-k$, passe para polar e aplique $e^{j\alpha}+e^{-j\alpha} = 2\cos\alpha$!)*

---

### Resolução Passo a Passo — Oppenheim Ex. 3.1

> **Enunciado:** $x(t)$ é real, período fundamental $T = 8$. Coeficientes não nulos: $a_1 = a_{-1} = 2$ e $a_3 = a_{-3}^* = 4j$. Expresse $x(t) = \sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$.

1. **Frequência fundamental:**
   $$\omega_0 = \frac{2\pi}{T} = \frac{2\pi}{8} = \frac{\pi}{4}$$
2. **Escrevendo a série aberta (jeito completo sem cortar caminho):**
   Observe que $a_3 = 4j \implies a_{-3} = a_3^* = -4j$.
   $$x(t) = \left(a_1 e^{j\omega_0 t} + a_{-1} e^{-j\omega_0 t}\right) + \left(a_3 e^{j3\omega_0 t} + a_{-3} e^{-j3\omega_0 t}\right)$$
   $$x(t) = \left(2 e^{j\frac{\pi}{4}t} + 2 e^{-j\frac{\pi}{4}t}\right) + \left(4j e^{j\frac{3\pi}{4}t} - 4j e^{-j\frac{3\pi}{4}t}\right)$$
3. **Convertendo cada par para cosseno:**
   - **Par $k = 1$:** $a_1 = 2 = 2 e^{j0}$ ($|a_1|=2$, $\phi_1 = 0$):
     $$2\left(e^{j\frac{\pi}{4}t} + e^{-j\frac{\pi}{4}t}\right) = 2 \cdot 2\cos\left(\frac{\pi}{4}t\right) = 4\cos\left(\frac{\pi}{4}t\right)$$
   - **Par $k = 3$:** $a_3 = 4j = 4 e^{j\pi/2}$ e $a_{-3} = -4j = 4 e^{-j\pi/2}$ ($|a_3|=4$, $\phi_3 = \frac{\pi}{2}$):
     $$4\left(e^{j\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)} + e^{-j\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)}\right) = 8\cos\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)$$
4. **Resposta Final:**
   $$\boxed{x(t) = 4\cos\left(\frac{\pi}{4}t\right) + 8\cos\left(\frac{3\pi}{4}t + \frac{\pi}{2}\right)}$$
   *(Conferindo pelo atalho: $k=1 \to A_1=2(2)=4, \omega_1=\frac{\pi}{4}, \phi_1=0$; $k=3 \to A_3=2(4)=8, \omega_3=\frac{3\pi}{4}, \phi_3=\frac{\pi}{2}$. Bateu!)*

---

### Resolução Passo a Passo — Oppenheim Ex. 3.21

> **Enunciado:** $x(t)$ é real, período fundamental $T = 8$. Coeficientes não nulos: $a_1 = a_{-1}^* = j$ e $a_5 = a_{-5} = 2$. Expresse $x(t) = \sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$.

1. **Frequência fundamental:**
   $$\omega_0 = \frac{2\pi}{8} = \frac{\pi}{4}$$
2. **Série aberta:** Note que $a_1 = j \implies a_{-1} = a_1^* = -j$.
   $$x(t) = \left(j e^{j\frac{\pi}{4}t} - j e^{-j\frac{\pi}{4}t}\right) + \left(2 e^{j\frac{5\pi}{4}t} + 2 e^{-j\frac{5\pi}{4}t}\right)$$
3. **Convertendo cada par:**
   - **Par $k = 1$:** $a_1 = j = 1 \cdot e^{j\pi/2}$ e $a_{-1} = -j = 1 \cdot e^{-j\pi/2}$ ($|a_1|=1, \phi_1 = \frac{\pi}{2}$):
     $$e^{j\left(\frac{\pi}{4}t + \frac{\pi}{2}\right)} + e^{-j\left(\frac{\pi}{4}t + \frac{\pi}{2}\right)} = 2\cos\left(\frac{\pi}{4}t + \frac{\pi}{2}\right)$$
   - **Par $k = 5$:** $a_5 = 2 = 2 e^{j0}$ ($|a_5|=2, \phi_5 = 0$):
     $$2\left(e^{j\frac{5\pi}{4}t} + e^{-j\frac{5\pi}{4}t}\right) = 4\cos\left(\frac{5\pi}{4}t\right)$$
4. **Resposta Final:**
   $$\boxed{x(t) = 2\cos\left(\frac{\pi}{4}t + \frac{\pi}{2}\right) + 4\cos\left(\frac{5\pi}{4}t\right)}$$

---

## TIPO 4 — Achar $\omega_0$ e Coeficientes $a_k$ a Partir de Senos e Cossenos (SEM INTEGRAL!)
**Cai em:** *Lista 3 Q5 — Oppenheim Ex. 3.3*.

> **Regra de ouro:** Se o sinal já é uma soma finita de constantes, senos e cossenos, **NUNCA faça integral!** Use Euler e compare com $\sum a_k e^{jk\omega_0 t}$.

### Receita de 4 Passos

- **Passo 1 — Achar $\omega_0$ (Macete do MDC das frequências):**
  Olhe para todas as frequências $\omega_1, \omega_2, \dots$ multiplicando $t$ dentro dos senos/cossenos. Coloque todas no **mesmo denominador** e calcule:
  $$\omega_0 = \frac{\text{MDC}(\text{numeradores})}{\text{denominador comum}} \cdot \pi$$
  *(Conferência: divida cada frequência por $\omega_0$; todos os resultados têm que dar números **inteiros** $k$ cujo MDC entre si seja $1$!)*
  > 📌 **Nota — Por que é MDC das frequências (e não MMC)?**  
  > Para o sinal somado se repetir, os dois períodos individuais $T_1$ e $T_2$ precisam "se reencontrar" juntos — então o período total $T_0$ é o **MMC** (menor múltiplo comum) de $T_1$ e $T_2$. Como a frequência $\omega = \frac{2\pi}{T}$ é **inversa** do período, inverter um MMC vira **MDC**! Em outras palavras: $\omega_0$ precisa caber um número inteiro de vezes dentro de $\omega_1$ e de $\omega_2$ ($\omega_1 = k_1\omega_0$ e $\omega_2 = k_2\omega_0$), logo $\omega_0$ é o **maior divisor comum** delas.
- **Passo 2 — Abrir cada termo usando Euler:**
  - Constante $C \longrightarrow C \cdot e^{j0}$
  - $A\cos(\theta) \longrightarrow \dfrac{A}{2}e^{j\theta} + \dfrac{A}{2}e^{-j\theta}$
  - $B\operatorname{sen}(\theta) \longrightarrow \dfrac{B}{2j}e^{j\theta} - \dfrac{B}{2j}e^{-j\theta} = \left(-\dfrac{B}{2}j\right)e^{j\theta} + \left(+\dfrac{B}{2}j\right)e^{-j\theta}$
    *(Usamos $\frac{1}{j} = -j$!)*
- **Passo 3 — Reescrever os expoentes como $j(k)\omega_0 t$** para identificar o índice $k$ de cada exponencial.
- **Passo 4 — Ler os $a_k$ direto** da frente de cada $e^{jk\omega_0 t}$ (e dizer que todos os demais $a_k = 0$).

---

### Resolução Passo a Passo — Oppenheim Ex. 3.3

> **Enunciado:** Para $x(t) = 2 + \cos\left(\frac{2\pi}{3}t\right) + 4\operatorname{sen}\left(\frac{5\pi}{3}t\right)$, determine $\omega_0$ e os coeficientes $a_k$.

1. **Achar $\omega_0$:**
   As frequências presentes são $\omega_1 = \frac{2\pi}{3}$ e $\omega_2 = \frac{5\pi}{3}$.
   Ambas já têm denominador $3$. Como $\text{MDC}(2, 5) = 1$:
   $$\boxed{\omega_0 = \frac{\pi}{3}}$$
   *(Conferindo pelos períodos: $T_1 = \frac{2\pi}{2\pi/3} = 3$ e $T_2 = \frac{2\pi}{5\pi/3} = \frac{6}{5}$. O menor múltiplo comum é $T_0 = 6$ (pois $6 = 2 \cdot T_1 = 5 \cdot T_2$), logo $\omega_0 = \frac{2\pi}{6} = \frac{\pi}{3}$. Perfeito!)*

2. **Abrir usando Euler:**
   $$x(t) = 2 + \frac{e^{j\frac{2\pi}{3}t} + e^{-j\frac{2\pi}{3}t}}{2} + 4 \cdot \frac{e^{j\frac{5\pi}{3}t} - e^{-j\frac{5\pi}{3}t}}{2j}$$

   Simplificando $4/(2j) = 2/j = -2j$:
   $$x(t) = 2 + \frac{1}{2}e^{j\frac{2\pi}{3}t} + \frac{1}{2}e^{-j\frac{2\pi}{3}t} - 2j\,e^{j\frac{5\pi}{3}t} + 2j\,e^{-j\frac{5\pi}{3}t}$$

3. **Identificar os índices $k$ (lembrando que $\omega_0 = \frac{\pi}{3}$):**
   - $0 = 0 \cdot \omega_0 \implies k = 0$
   - $\pm \frac{2\pi}{3} = (\pm 2)\cdot \omega_0 \implies k = \pm 2$
   - $\pm \frac{5\pi}{3} = (\pm 5)\cdot \omega_0 \implies k = \pm 5$

   $$x(t) = 2 e^{j(0)\omega_0 t} + \frac{1}{2}e^{j(2)\omega_0 t} + \frac{1}{2}e^{j(-2)\omega_0 t} - 2j\,e^{j(5)\omega_0 t} + 2j\,e^{j(-5)\omega_0 t}$$

4. **Ler os coeficientes $a_k$:**
   $$\boxed{a_0 = 2, \quad a_2 = a_{-2} = \frac{1}{2}, \quad a_5 = -2j, \quad a_{-5} = 2j, \quad \text{e } a_k = 0 \text{ para os demais } k}$$

*(Conferência rápida: $x(t)$ é real $\implies$ precisa valer $a_{-k} = a_k^*$. Aqui $a_{-2} = \frac{1}{2} = a_2^*$ e $a_{-5} = 2j = (-2j)^* = a_5^*$. Tudo certo!)*

---

## TIPO 5 — Calcular $a_k$ pela Integral de Análise (Sinal Definido por Partes)
**Cai em:** *Lista 3 Q5 — Oppenheim Ex. 3.4*.

### Receita de 5 Passos
1. **Achar $T$ e $\omega_0$:** Se der $\omega_0$, ache $T = \frac{2\pi}{\omega_0}$ (e vice-versa).
2. **Calcular $a_0$ SEPARADO** (média geométrica = $\frac{\text{área total em 1 período}}{T}$).
3. **Montar a integral para $k \ne 0$** dividindo nos trechos onde a fórmula de $x(t)$ muda.
4. **Integrar usando $\int e^{-jk\omega_0 t} dt = \frac{e^{-jk\omega_0 t}}{-jk\omega_0}$** e substituir os limites.
5. **Simplificar** usando $e^{-j2k\pi} = 1$ e $e^{-jk\pi} = (-1)^k$, e separar o resultado para **$k$ par** e **$k$ ímpar**.

---

### Resolução Passo a Passo — Oppenheim Ex. 3.4

> **Enunciado:** Use a Equação de análise (3.39) para calcular $a_k$ de:
> $$x(t) = \begin{cases} 1{,}5, & 0 \le t < 1 \\ -1{,}5, & 1 \le t < 2 \end{cases}$$
> com frequência fundamental $\omega_0 = \pi$.

1. **Período fundamental:**
   $$T = \frac{2\pi}{\omega_0} = \frac{2\pi}{\pi} = 2$$

2. **Caso $k = 0$ (componente DC):**
   $$a_0 = \frac{1}{2} \int_{0}^{2} x(t) \, dt = \frac{1}{2} \left( \int_{0}^{1} 1{,}5 \, dt + \int_{1}^{2} (-1{,}5) \, dt \right) = \frac{1}{2} (1{,}5 - 1{,}5) = 0$$
   *(Macete visual: o retângulo de cima tem área $+1{,}5$ e o de baixo tem área $-1{,}5$, então a média é zero!)*

3. **Caso $k \ne 0$:**
   $$a_k = \frac{1}{2} \left( \int_{0}^{1} 1{,}5\, e^{-jk\pi t} \, dt - \int_{1}^{2} 1{,}5\, e^{-jk\pi t} \, dt \right)$$

   Colocando $\frac{1{,}5}{2} = \frac{3}{4}$ em evidência e integrando:
   $$a_k = \frac{3}{4} \left( \left[ \frac{e^{-jk\pi t}}{-jk\pi} \right]_{0}^{1} - \left[ \frac{e^{-jk\pi t}}{-jk\pi} \right]_{1}^{2} \right)$$

   Tirando a constante $\frac{1}{-jk\pi}$ para fora dos colchetes:
   $$a_k = \frac{3}{-j4k\pi} \Big[ \left(e^{-jk\pi} - e^{0}\right) - \left(e^{-j2k\pi} - e^{-jk\pi}\right) \Big]$$

4. **Aplicando os macetes de exponenciais ($e^{0} = 1$, $e^{-j2k\pi} = 1$, $e^{-jk\pi} = (-1)^k$):**
   $$a_k = \frac{3}{-j4k\pi} \Big[ \left((-1)^k - 1\right) - \left(1 - (-1)^k\right) \Big]$$
   $$a_k = \frac{3}{-j4k\pi} \Big[ 2(-1)^k - 2 \Big] = \frac{3 \cdot (-2)\left(1 - (-1)^k\right)}{-j4k\pi}$$

   Cancelando o sinal de menos e simplificando $\frac{2}{4} = \frac{1}{2}$:
   $$a_k = \frac{3\left(1 - (-1)^k\right)}{j2k\pi}$$

5. **Separando $k$ par e $k$ ímpar:**
   - Se **$k$ é par** ($k = 0, \pm 2, \pm 4, \dots$): $(-1)^k = 1 \implies 1 - 1 = 0 \implies \mathbf{a_k = 0}$.
   - Se **$k$ é ímpar** ($k = \pm 1, \pm 3, \pm 5, \dots$): $(-1)^k = -1 \implies 1 - (-1) = 2$:
     $$a_k = \frac{3 \cdot 2}{j2k\pi} = \frac{3}{jk\pi} = -\frac{3j}{k\pi}$$

   **Resposta Final:**
   $$\boxed{a_k = \begin{cases} 0, & k \text{ par (incluindo } k = 0\text{)} \\[6pt] \dfrac{3}{jk\pi} = -\dfrac{3j}{k\pi}, & k \text{ ímpar} \end{cases}}$$

> **Macete de conferência por simetria (vale para qualquer questão!):**
> - Sinal **real e par** $\implies a_k$ é **real e par** (ex: pulso retangular $\Pi(t/T)$).
> - Sinal **real e ímpar** $\implies a_k$ é **imaginário puro e ímpar**! Aqui a onda quadrada $x(t)$ é ímpar, e nosso resultado $-\frac{3j}{k\pi}$ deu **imaginário puro** e troca de sinal ao trocar $k \to -k$. Conferido!
>
> 📌 **Nota — Por que isso acontece?**  
> Abra $e^{-jk\omega_0 t} = \cos(k\omega_0 t) - j\operatorname{sen}(k\omega_0 t)$ dentro da integral de análise em um período simétrico $[-T/2, T/2]$:
> $$a_k = \frac{1}{T}\int_{-T/2}^{T/2} x(t)\cos(k\omega_0 t)\,dt - \frac{j}{T}\int_{-T/2}^{T/2} x(t)\operatorname{sen}(k\omega_0 t)\,dt$$
> Lembre da regra de integrais simétricas (a integral de uma função **ímpar** em $[-A, A]$ é sempre **ZERO**!):
> - Se $x(t)$ é **par**: $x(t)\cdot\operatorname{sen}$ é ímpar $\implies$ a parte com $j$ **zera** $\implies a_k$ sobra **puramente real**!
> - Se $x(t)$ é **ímpar**: $x(t)\cdot\cos$ é ímpar $\implies$ a parte real **zera** $\implies a_k$ sobra **imaginário puro**!

---

## TIPO 6 — Resposta em Frequência em Tempo Discreto $H(e^{j\Omega})$
**Cai em:** *Lista 3 Q2* (Caso A: muitas amostras $0 \le n \le N-1$) e *Lista 3 Q6 / Oppenheim Ex. 3.38* (Caso B: poucas amostras).

---

### TIPO 6A — $h[n]$ com $N$ amostras iguais (Soma de PG + Macete da Metade do Expoente)
**Questão 2 da 3ª Lista:**
$$h[n] = \begin{cases} 1, & 0 \le n \le N - 1 \\ 0, & \text{caso contrário} \end{cases}$$
*Calcular $H(e^{j\Omega})$, construir gráficos de magnitude e fase em função de $\Omega$, e concluir a respeito.*

#### Passo a Passo Completo

**Passo 1:** Escrever a definição de resposta em frequência discreta (DTFT):
$$H(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} h[n] e^{-j\Omega n} = \sum_{n=0}^{N-1} 1 \cdot e^{-j\Omega n} = \sum_{n=0}^{N-1} \left(e^{-j\Omega}\right)^n$$

**Passo 2:** Tratar o caso $\Omega = 0$ (e múltiplos de $2\pi$, onde $e^{-j\Omega} = 1$):
$$H(e^{j0}) = \sum_{n=0}^{N-1} 1 = N$$

**Passo 3:** Para $\Omega \ne 2\pi m$, aplicar a fórmula da **soma de PG finita** ($\sum_{n=0}^{N-1} r^n = \frac{1 - r^N}{1 - r}$) com $r = e^{-j\Omega}$:
$$H(e^{j\Omega}) = \frac{1 - e^{-j\Omega N}}{1 - e^{-j\Omega}}$$

**Passo 4:** Aplicar o **Macete da Metade do Expoente** no numerador e no denominador!
- Numerador (fatora metade de $-\Omega N$, ou seja, $e^{-j\Omega N/2}$):
  $$1 - e^{-j\Omega N} = e^{-j\Omega N/2} \left(e^{+j\Omega N/2} - e^{-j\Omega N/2}\right) = e^{-j\Omega N/2} \cdot 2j\operatorname{sen}\left(\frac{\Omega N}{2}\right)$$
- Denominador (fatora metade de $-\Omega$, ou seja, $e^{-j\Omega/2}$):
  $$1 - e^{-j\Omega} = e^{-j\Omega/2} \left(e^{+j\Omega/2} - e^{-j\Omega/2}\right) = e^{-j\Omega/2} \cdot 2j\operatorname{sen}\left(\frac{\Omega}{2}\right)$$

**Passo 5:** Dividir um pelo outro, cortar o $2j$ e subtrair os expoentes ($\frac{-N}{2} - \frac{-1}{2} = -\frac{N-1}{2}$):
$$\boxed{H(e^{j\Omega}) = e^{-j\Omega\left(\frac{N-1}{2}\right)} \cdot \frac{\operatorname{sen}\left(\dfrac{\Omega N}{2}\right)}{\operatorname{sen}\left(\dfrac{\Omega}{2}\right)}}$$

> **Conferência rápida:** Teste $N = 1$ (sistema identidade $h[n]=\delta[n]$, cuja resposta tem que ser $1$):
> $e^{-j\Omega(0)} \cdot \frac{\operatorname{sen}(\Omega/2)}{\operatorname{sen}(\Omega/2)} = 1$. Teste $N=2$ ($h[n] = \delta[n]+\delta[n-1] \implies 1 + e^{-j\Omega} = e^{-j\Omega/2} 2\cos(\Omega/2)$):
> nossa fórmula dá $e^{-j\Omega/2}\frac{\operatorname{sen}(\Omega)}{\operatorname{sen}(\Omega/2)} = e^{-j\Omega/2} \cdot 2\cos(\Omega/2)$! **100% verificado!**

#### Gráficos de Magnitude e Fase de $H(e^{j\Omega})$ (Basta desenhar de $-\pi$ a $+\pi$, pois repete a cada $2\pi$!)

> 📌 **Nota — Por que $H(e^{j\Omega})$ sempre se repete a cada $2\pi$?**  
> Troque $\Omega$ por $\Omega + 2\pi$ no somatório: $e^{-j(\Omega + 2\pi)n} = e^{-j\Omega n} \cdot \underbrace{e^{-j2\pi n}}_{=1 \text{ (Pilar 3)}} = e^{-j\Omega n}$ (pois $n$ é inteiro!). Logo $H(e^{j(\Omega+2\pi)}) = H(e^{j\Omega})$ para qualquer sistema discreto.

1. **Magnitude:**
   $$|H(e^{j\Omega})| = \left|\frac{\operatorname{sen}\left(\dfrac{\Omega N}{2}\right)}{\operatorname{sen}\left(\dfrac{\Omega}{2}\right)}\right|$$
   - Pico em $\Omega = 0$ (e em $\pm 2\pi, \pm 4\pi, \dots$): altura **$N$**.
   - Zeros dentro de $[-\pi, \pi]$: ocorrem quando $\frac{\Omega N}{2} = m\pi \implies \boxed{\Omega = \frac{2\pi m}{N}}$ ($m = \pm 1, \pm 2, \dots$, até chegar em $\pm \pi$).
   - Formato parecido com a $|\text{sinc}|$, mas **periódico de período $2\pi$**!

```text
|H(e^{jΩ})|    (Exemplo ilustrativo para N = 4; repete a cada 2π)
  ^
N |            _
  |           / \
  |          /   \
  |    _    /     \    _
  |   / \  /       \  / \
--+--+---+----+----+---+--+--> Ω
 -π   -2π/N   0   2π/N    π
```

2. **Fase:**
   Lembre da regra do Módulo 0.3! Temos $H(e^{j\Omega}) = R(\Omega) \cdot e^{-j\Omega\frac{N-1}{2}}$, onde $R(\Omega) = \frac{\operatorname{sen}(\Omega N/2)}{\operatorname{sen}(\Omega/2)}$:
   - Onde $R(\Omega) > 0$: reta linear decrescente com inclinação $-\dfrac{N-1}{2}$:
     $$\measuredangle H(e^{j\Omega}) = -\Omega\left(\frac{N-1}{2}\right)$$
   - Onde $R(\Omega) < 0$: mesma inclinação, porém com um **salto de $\pm \pi$** cada vez que $R(\Omega)$ cruza o zero e muda de sinal!
   - *(Obs: também é periódica com período $2\pi$.)*

```text
∠H(e^{jΩ})   (Reta com inclinação -(N-1)/2 e saltos de π nos zeros de R(Ω))
  ^
π |        \              \
  |         \              \
0 +----------\--------------\---> Ω
  |   \       \      \
-π|    \       \      \
      -2π/N    0    2π/N
```

#### Conclusões Prontas (Para Gabaritar o "Conclua a respeito")
1. **Comportamento de Filtro Passa-Baixas (Suavizador / Média Móvel):** A magnitude é máxima nas baixas frequências ($\Omega = 0$, ganho $N$) e muito atenuada nas altas frequências (próximo de $\Omega = \pm\pi$). Portanto, esse sistema FIR (resposta ao impulso finita) atua como um **filtro passa-baixas** (um somador de janela de tamanho $N$, equivalente à média móvel sem o fator $1/N$).
2. **Periodicidade em $2\pi$:** Por ser um sistema de tempo discreto, tanto $|H(e^{j\Omega})|$ quanto $\measuredangle H(e^{j\Omega})$ são periódicos em $\Omega$ com período $2\pi$.
3. **Fase Linear Generalizada:** A fase varia linearmente com a frequência (inclinação $-\frac{N-1}{2}$, com saltos de $\pi$ nas inversões de sinal), o que implica um **atraso de grupo constante** de $\frac{N-1}{2}$ amostras para todas as frequências na banda de passagem — ou seja, o filtro não causa distorção de fase.
4. **Papel de $N$:** Aumentar $N$ estreita o lóbulo principal (primeiro zero em $\frac{2\pi}{N}$), tornando o filtro mais seletivo em baixas frequências, porém aumentando o atraso $\frac{N-1}{2}$.

---

### TIPO 6B — $h[n]$ com Poucas Amostras (Abrir o Somatório + Agrupar Pares!)
**Questão 6 da 3ª Lista — Oppenheim Ex. 3.38:**
$$h[n] = \begin{cases} 1, & 0 \le n \le 2 \\ -1, & -2 \le n \le -1 \\ 0, & \text{caso contrário} \end{cases}$$
*Calcular a resposta em frequência do sistema.*

#### Passo a Passo Completo (Super Rápido e Zero Erro!)

**Passo 1:** Liste os valores de $h[n]$ explicitamente:
- $h[-2] = -1$
- $h[-1] = -1$
- $h[0] = +1$
- $h[1] = +1$
- $h[2] = +1$

**Passo 2:** Jogue direto na fórmula $H(e^{j\Omega}) = \sum_{n=-2}^{2} h[n] e^{-j\Omega n}$ (CUIDADO com o sinal de $-n$ nos índices negativos: $-(-2) = +2$!):
$$H(e^{j\Omega}) = (-1)e^{-j\Omega(-2)} + (-1)e^{-j\Omega(-1)} + (1)e^{0} + (1)e^{-j\Omega(1)} + (1)e^{-j\Omega(2)}$$
$$H(e^{j\Omega}) = -e^{j2\Omega} - e^{j\Omega} + 1 + e^{-j\Omega} + e^{-j2\Omega}$$

**Passo 3:** Agrupe os pares simétricos ($+1$ com $-1$, $+2$ com $-2$):
$$H(e^{j\Omega}) = 1 + \left(e^{-j\Omega} - e^{j\Omega}\right) + \left(e^{-j2\Omega} - e^{j2\Omega}\right)$$

**Passo 4:** Aplique o macete do seno invertido ($e^{-j\theta} - e^{j\theta} = -2j\operatorname{sen}\theta$):
$$H(e^{j\Omega}) = 1 - 2j\operatorname{sen}(\Omega) - 2j\operatorname{sen}(2\Omega)$$

$$\boxed{H(e^{j\Omega}) = 1 - 2j\Big[\operatorname{sen}(\Omega) + \operatorname{sen}(2\Omega)\Big]}$$

> **Bônus — Se o professor pedir também o resto do Ex. 3.38 (saída $y[n]$ para $x[n] = \sum_{k=-\infty}^{\infty}\delta[n-4k]$):**
> 1. O trem de impulsos $x[n]$ tem período $N = 4 \implies \Omega_0 = \frac{2\pi}{4} = \frac{\pi}{2}$.
> 2. Seus coeficientes de Série de Fourier discreta são:
>    $$a_k = \frac{1}{4}\sum_{n=0}^{3} x[n] e^{-jk(\pi/2)n} = \frac{1}{4}\cdot 1 \cdot e^0 = \frac{1}{4} \quad (\text{para todo } k)$$
> 3. Pela propriedade de autofunção, os coeficientes $b_k$ da saída $y[n]$ são $b_k = a_k \cdot H(e^{jk\Omega_0}) = \frac{1}{4} H(e^{jk\pi/2})$:
>    - $k = 0 \implies H(e^{j0}) = 1 - 2j[0 + 0] = 1 \implies \mathbf{b_0 = \dfrac{1}{4}}$
>    - $k = 1 \implies H(e^{j\pi/2}) = 1 - 2j[1 + 0] = 1 - 2j \implies \mathbf{b_1 = \dfrac{1}{4} - \dfrac{1}{2}j}$
>    - $k = 2 \implies H(e^{j\pi}) = 1 - 2j[0 + 0] = 1 \implies \mathbf{b_2 = \dfrac{1}{4}}$
>    - $k = 3 \implies H(e^{j3\pi/2}) = 1 - 2j[-1 + 0] = 1 + 2j \implies \mathbf{b_3 = \dfrac{1}{4} + \dfrac{1}{2}j}$
>    *(e $b_k$ repete periodicamente com período $4$, ou seja, $b_{k+4} = b_k$!)*

---

## TIPO 7 — Sistema LIT Real com Entrada Cosseno: Ganho $A$ e Atraso $t_0$
**Cai em:** *Lista 3 Q7 — Oppenheim Ex. 6.1*.

> **Enunciado:** Considere um sistema LIT contínuo com resposta em frequência $H(j\omega) = |H(j\omega)| e^{j\measuredangle H(j\omega)}$ e resposta ao impulso real $h(t)$. Aplica-se a entrada $x(t) = \cos(\omega_0 t + \phi_0)$. A saída tem a forma $y(t) = A\,x(t - t_0)$.
> (a) Expresse $A$ em termos de $|H(j\omega_0)|$.
> (b) Expresse $t_0$ em termos de $\measuredangle H(j\omega_0)$.

### Passo a Passo Completo (Sem Cortar Caminho)

**Passo 1:** Abrir a entrada $x(t)$ usando Euler:
$$x(t) = \cos(\omega_0 t + \phi_0) = \frac{1}{2} e^{j(\omega_0 t + \phi_0)} + \frac{1}{2} e^{-j(\omega_0 t + \phi_0)} = \frac{1}{2} e^{j\phi_0} e^{j\omega_0 t} + \frac{1}{2} e^{-j\phi_0} e^{-j\omega_0 t}$$

**Passo 2:** Aplicar a propriedade de **autofunção** do sistema LIT ($e^{j\omega t} \to H(j\omega) e^{j\omega t}$) em cada exponencial:
$$y(t) = \frac{1}{2} e^{j\phi_0} H(j\omega_0) e^{j\omega_0 t} + \frac{1}{2} e^{-j\phi_0} H(-j\omega_0) e^{-j\omega_0 t}$$

**Passo 3 (pausa para preparar $H(j\omega_0)$ e $H(-j\omega_0)$ na forma polar):** Usar o fato de que $h(t)$ é **REAL**!
Se $h(t)$ é real, então $H(-j\omega_0) = H^*(j\omega_0)$, o que significa:
- A magnitude é **par**: $|H(-j\omega_0)| = |H(j\omega_0)|$
- A fase é **ímpar**: $\measuredangle H(-j\omega_0) = -\measuredangle H(j\omega_0)$

> 📌 **Nota — De onde sai $H(-j\omega) = H^*(j\omega)$ quando $h(t)$ é real?**  
> Tire o conjugado da definição $H(j\omega) = \int_{-\infty}^{\infty} h(t) e^{-j\omega t} dt$ (trocando o sinal do $j$):
> $$H^*(j\omega) = \int_{-\infty}^{\infty} \underbrace{h^*(t)}_{=h(t)\text{ pois é real}} e^{+j\omega t}\,dt = \int_{-\infty}^{\infty} h(t) e^{-j(-\omega)t}\,dt = H(-j\omega)$$
> E como um número complexo ($r e^{j\theta}$) e seu conjugado ($r e^{-j\theta}$) têm o **mesmo módulo** ($r$) e **ângulos opostos** ($+\theta$ e $-\theta$), sai automaticamente que $|H(-j\omega)| = |H(j\omega)|$ e $\measuredangle H(-j\omega) = -\measuredangle H(j\omega)$!

Logo, escrevendo os dois na forma polar *(o $\frac{1}{2}$ do $y(t)$ não sumiu — apenas fizemos esse parêntese para substituir no Passo 4!)*:
$$H(j\omega_0) = \lvert H(j\omega_0)\rvert\,e^{+j\measuredangle H(j\omega_0)} \qquad \text{e} \qquad H(-j\omega_0) = \lvert H(j\omega_0)\rvert\,e^{-j\measuredangle H(j\omega_0)}$$

**Passo 4 (em câmera lenta — veja onde o $\frac{1}{2}$ corta!):** Jogar as formas polares de volta na expressão do Passo 2 e fechar em cosseno por Euler:
- Substituindo $H(j\omega_0)$ e $H(-j\omega_0)$ *(os dois $\frac{1}{2}$ continuam lá!)*:
  $$y(t) = \frac{1}{2}\,e^{j\phi_0}\,\Big(\lvert H(j\omega_0)\rvert\,e^{+j\measuredangle H(j\omega_0)}\Big)\,e^{j\omega_0 t} + \frac{1}{2}\,e^{-j\phi_0}\,\Big(\lvert H(j\omega_0)\rvert\,e^{-j\measuredangle H(j\omega_0)}\Big)\,e^{-j\omega_0 t}$$
- Somando os expoentes de cada lado ($e^A\cdot e^B\cdot e^C = e^{A+B+C}$) e colocando $\frac{1}{2}\lvert H(j\omega_0)\rvert$ em evidência:
  $$y(t) = \frac{1}{2}\lvert H(j\omega_0)\rvert\,\Big[\,e^{+j\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)} + e^{-j\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)}\,\Big]$$
- Aplicando Euler ($e^{+j\theta} + e^{-j\theta} = 2\cos\theta$) e **cortando o $\frac{1}{2}$ com o $2$**:
  $$y(t) = \frac{1}{2}\lvert H(j\omega_0)\rvert\cdot\Big[\,2\cos\!\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)\,\Big] = \lvert H(j\omega_0)\rvert\cos\!\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$$

**Passo 5:** Comparar com a forma desejada $y(t) = A\,x(t - t_0)$!
Primeiro escrevemos $A\,x(t - t_0)$ explicitamente:
$$A\,x(t - t_0) = A \cos\big(\omega_0(t - t_0) + \phi_0\big) = A \cos(\omega_0 t + \phi_0 - \omega_0 t_0)$$

Agora basta **comparar termo a termo** as duas expressões de $y(t)$:
$$|H(j\omega_0)| \cos\Big(\omega_0 t + \phi_0 \underbrace{+ \measuredangle H(j\omega_0)}_{\text{deslocamento de fase}}\Big) = A \cos\Big(\omega_0 t + \phi_0 \underbrace{- \omega_0 t_0}_{\text{deslocamento de fase}}\Big)$$

Logo:
- **(a)** $\boxed{A = |H(j\omega_0)|}$
- **(b)** $-\omega_0 t_0 = \measuredangle H(j\omega_0) \implies \boxed{t_0 = -\frac{\measuredangle H(j\omega_0)}{\omega_0}}$
  *(Mais geralmente, como o cosseno repete a cada $2\pi$, $t_0 = -\dfrac{\measuredangle H(j\omega_0) + 2\pi m}{\omega_0}$ para qualquer $m \in \mathbb{Z}$; o valor principal é com $m=0$.)*

> **Macete de Intuição (Para nunca errar o sinal de menos em $t_0$!):**
> Uma **fase negativa** ($\measuredangle H < 0$) significa **atraso positivo** ($t_0 > 0$). Pense assim: se $H(j\omega) = e^{-j\omega t_0}$ (sistema que atrasa $t_0$ segundos), a fase dele é $-\omega t_0$. Dividindo por $-\omega$, recuperamos $+t_0$!

---

## TIPO 8 — Demonstração: Convolução Discreta Vira Produto na DTFT (Q8 da 3ª Lista — NOVA!)
**Cai em:** *Lista 3 Q8 (acrescentada pelo professor como assunto de sala de aula — altíssima chance na prova!)*.

> **Enunciado exato da Lista 3 (Q8):**
> *Mostre que a resposta de um sistema dada pela convolução, $y[n] = x[n] \ast h[n]$, equivale ao produto das respectivas Transformadas de Fourier de Tempo Discreto (DTFT), $Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$.*

### Por que essa demonstração existe? (Intuição em 2 linhas)
Na **Unidade 2** (domínio do tempo), achar a saída de um sistema LIT exigia fazer a soma de convolução $y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n-k]$. Na **Unidade 3** (domínio da frequência), essa propriedade prova que basta **multiplicar** a DTFT da entrada pela resposta em frequência do sistema: $Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$.

### Mapa mental de 5 passos (para nunca dar branco na prova!)
> **1. Definição da DTFT** $\longrightarrow$ **2. Substituir convolução** $\longrightarrow$ **3. Trocar ordem dos $\sum$ e puxar $x[k]$** $\longrightarrow$ **4. Trocar $m = n - k$ ($n = m + k$)** $\longrightarrow$ **5. Quebrar a exponencial e separar os 2 somatórios!**

### Passo a Passo Completo (Em Câmera Lenta — Copie Esse Esqueleto na Prova!)

**Passo 1 — Começar pela definição da DTFT da saída $y[n]$:**
$$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} y[n]\,e^{-j\Omega n}$$

**Passo 2 — Substituir $y[n]$ pela definição da soma de convolução:**
Lembrando da Unidade 2 que $y[n] = x[n] \ast h[n] = \displaystyle\sum_{k=-\infty}^{+\infty} x[k]\,h[n - k]$, jogamos essa expressão no lugar de $y[n]$:
$$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} \left(\sum_{k=-\infty}^{+\infty} x[k]\,h[n - k]\right) e^{-j\Omega n}$$

**Passo 3 — Trocar a ordem dos somatórios e puxar $x[k]$ para fora do somatório em $n$:**
- Primeiro, colocamos o somatório de $k$ do lado de fora e o somatório de $n$ do lado de dentro.
- **Por que podemos puxar $x[k]$ para fora do somatório em $n$?** Porque no somatório interno a única variável que muda é **$n$**; logo, $x[k]$ **não depende de $n$** e se comporta como uma constante multiplicando todos os termos!
$$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k] \left(\sum_{n=-\infty}^{+\infty} h[n - k]\,e^{-j\Omega n}\right)$$

**Passo 4 — Fazer a troca de variável $m = n - k$ no somatório interno:**
Queremos que dentro de $h[\,\cdot\,]$ apareça apenas uma letra simples ($h[m]$) em vez de $h[n - k]$:
- Definimos: **$m = n - k$**.
- Isolando $n$ (passa $-k$ somando para o outro lado): **$n = m + k$**.
- **O que acontece com os limites do somatório?** Dentro do somatório interno, $k$ é um número inteiro fixo. Quando $n$ percorre todos os inteiros de $-\infty$ até $+\infty$, $m = n - k$ também percorre **todos os inteiros de $-\infty$ até $+\infty$** *(somar ou subtrair um número finito de $\pm\infty$ continua sendo $\pm\infty$!)*.

Substituindo $n - k = m$ e $n = m + k$ dentro do somatório interno:
$$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k] \left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega(m + k)}\right)$$

**Passo 5 — Quebrar a exponencial e separar os dois somatórios independentes:**
Usamos a regra de potências $e^{A + B} = e^{A}\cdot e^{B}$ no expoente $-j\Omega(m + k) = -j\Omega m - j\Omega k$:
$$e^{-j\Omega(m + k)} = e^{-j\Omega m}\cdot e^{-j\Omega k}$$
Agora repare: **$e^{-j\Omega k}$ não depende de $m$!** Logo, aos olhos do somatório em $m$, ele também é constante e pode **sair para fora**, indo morar ao lado de $x[k]$:
$$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\,e^{-j\Omega k} \left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega m}\right)$$
Como o somatório entre parênteses em $m$ não depende de $k$ (ele já é um número/função que depende só de $\Omega$), o produto se separa completamente:
$$Y(e^{j\Omega}) = \underbrace{\left(\sum_{k=-\infty}^{+\infty} x[k]\,e^{-j\Omega k}\right)}_{=\,X(e^{j\Omega})} \cdot \underbrace{\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega m}\right)}_{=\,H(e^{j\Omega})}$$
*(Lembre da regra da variável muda: não importa se o contador do somatório se chama $n$, $k$ ou $m$ — $\sum_k x[k]e^{-j\Omega k}$ é a própria definição de $X(e^{j\Omega})$, e $\sum_m h[m]e^{-j\Omega m}$ é a própria definição de $H(e^{j\Omega})$!)*

Portanto:
$$\boxed{Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})} \qquad \text{(C.Q.D.)}$$

> **Bônus de Blindagem — E se na prova o professor pedir a versão em Tempo Contínuo (CTFT)?**
> São **exatamente os mesmos 5 passos**, trocando $\sum \to \int$, $n \to t$, $k \to \tau$, $m = t - \tau$ (com $t = m + \tau$ e $dt = dm$) e $\Omega \to \omega$:
> $$Y(j\omega) = \int_{-\infty}^{\infty}\left(\int_{-\infty}^{\infty} x(\tau)\,h(t-\tau)\,d\tau\right)e^{-j\omega t}\,dt = \int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(t-\tau)\,e^{-j\omega t}\,dt\right)d\tau$$
> Com $m = t - \tau$ ($t = m + \tau$, $dt = dm$):
> $$Y(j\omega) = \underbrace{\left(\int_{-\infty}^{\infty} x(\tau)\,e^{-j\omega\tau}\,d\tau\right)}_{X(j\omega)}\cdot\underbrace{\left(\int_{-\infty}^{\infty} h(m)\,e^{-j\omega m}\,dm\right)}_{H(j\omega)} = X(j\omega)\cdot H(j\omega)$$

---

# MÓDULO 3 — Cola de Bolso Final (Revise 10 min Antes da Prova!)

## Quadro-Resumo de Todas as Fórmulas

| O que você precisa | Fórmula |
| :--- | :--- |
| Frequência fundamental | $\omega_0 = \dfrac{2\pi}{T_0}$ |
| Série de Fourier (Síntese) | $x(t) = \displaystyle\sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$ |
| Série de Fourier (Análise) | $a_k = \dfrac{1}{T_0} \displaystyle\int_{T_0} x(t) e^{-jk\omega_0 t} \, dt$ |
| Série real em cossenos | $x(t) = a_0 + \displaystyle\sum_{k=1}^{\infty} 2\lvert a_k \rvert \cos(k\omega_0 t + \measuredangle a_k)$ |
| Transformada de Fourier (CTFT) | $X(j\omega) = \displaystyle\int_{-\infty}^{\infty} x(t) e^{-j\omega t} \, dt$ |
| Pulso retangular $\Pi(t/T)$ — CTFT | $X(j\omega) = \dfrac{2\operatorname{sen}(\omega T/2)}{\omega} = T\dfrac{\operatorname{sen}(\omega T/2)}{\omega T/2}$ |
| Pulso retangular periódico — CTFS | $a_0 = \dfrac{T}{T_0}, \quad a_k = \dfrac{\operatorname{sen}(k\pi T/T_0)}{k\pi} = \dfrac{1}{T_0} X(jk\omega_0)$ |
| Resp. em frequência discreta | $H(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{\infty} h[n] e^{-j\Omega n}$ |
| Soma de PG finita | $\displaystyle\sum_{n=0}^{N-1} r^n = \dfrac{1 - r^N}{1 - r} \quad (r \ne 1)$ |
| Macete da Metade do Expoente | $1 - e^{-j\theta} = e^{-j\theta/2} \cdot 2j\operatorname{sen}(\theta/2)$ |
| Euler (as 3 essenciais) | $e^{j\theta} + e^{-j\theta} = 2\cos\theta$; $\; e^{j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta$; $\; e^{-j\theta} - e^{j\theta} = -2j\operatorname{sen}\theta$ |
| Entrada cosseno em sistema LIT real | $y(t) = \lvert H(j\omega_0)\rvert \cos\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big) \implies A = \lvert H\rvert$, $t_0 = -\dfrac{\measuredangle H}{\omega_0}$ |
| Propriedade da Convolução (DTFT e CTFT) | $y[n] = x[n] \ast h[n] \iff Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$ *(troca $m = n - k$)*; $\; y(t) = x(t) \ast h(t) \iff Y(j\omega) = X(j\omega)\cdot H(j\omega)$ |

---

## Checklist "Anti-Zero" — Os 7 Erros que Mais Reprovam Nessa Prova

1. **Dividir por zero em $k = 0$ ou $\omega = 0$:** SEMPRE calcule $a_0$ e $X(j0)$ (e $H(e^{j0})$) separado antes de dividir por $k$ ou $\omega$!
2. **Esquecer o fator $2$ ao converter $a_k$ em cosseno:** $A_k = \mathbf{2}|a_k|$, e NÃO $|a_k|$! (Porque existem dois termos, $+k$ e $-k$, que se somam!)
3. **Errar o sinal de $\frac{1}{j}$:** Lembre sempre: $\frac{1}{j} = -j$. Por isso, no seno, o coeficiente de $+k$ fica **negativo** ($-\frac{A}{2}j$) e o de $-k$ fica **positivo** ($+\frac{A}{2}j$).
4. **Esquecer o sinal de menos no expoente da análise:**
   - **Análise** ($a_k$, $X(j\omega)$, $H(e^{j\Omega})$) tem **menos**: $e^{\mathbf{-}j\omega t}$.
   - **Síntese** (reconstruir $x(t)$) tem **mais**: $e^{\mathbf{+}jk\omega_0 t}$.
5. **Esquecer de rebatê-lo para cima no gráfico de magnitude:** Magnitude $|X(j\omega)|$ é **sempre $\ge 0$**! Nunca desenhe lóbulos abaixo do eixo no gráfico de magnitude.
6. **Esquecer os saltos de $\pi$ no gráfico de fase:** Sempre que a parte real $R(\omega)$ fica negativa, a fase pula $\pm\pi$!
7. **Não justificar $a_{-k} = a_k^*$ na demonstração (Q1 da Prova):** Não apenas "jogue" $a_{-k} = a_k^*$ do nada — escreva as 4 linhas tomando $x^*(t)$ e trocando $m = -k$. Isso sozinho costuma valer 1,5 a 2,0 pontos da questão!

---

## Roteiro de Treino Rápido (Faça no Papel Antes da Prova!)

Para fixar de verdade (sem só ler!), pegue uma folha em branco e faça nessa ordem:
1. **Treino 1 (10 min):** Reproduza de cabeça a demonstração do **Tipo 1** (os 6 passos). Se travar, olhe só o título do passo e continue. Repita até sair fluido.
2. **Treino 2 (15 min):** Resolva o **Tipo 2** (Pulso Retangular $\Pi(t/T)$, CTFT + CTFS com $T_0=1\text{ s}$ + esboço de magnitude e fase + 4 conclusões) sem olhar. Confira com $a_k = \frac{1}{T_0}X(jk\omega_0)$.
3. **Treino 3 (10 min):** Faça os **Exs. 3.1, 3.21 e 3.3** seguidos (são rápidos e treinam muito Euler e forma polar).
4. **Treino 4 (15 min):** Faça o **Tipo 6A** (Lista 3 Q2 — PG + metade do expoente + gráficos) e o **Ex. 3.4** (integral por partes da onda quadrada).
5. **Treino 5 (10 min):** Faça o **Ex. 3.38** (5 amostras) e o **Ex. 6.1** (cosseno no sistema LIT).
6. **Treino 6 (5 min — NOVO!):** Reproduza de cabeça os **5 passos do Tipo 8** (Lista 3 Q8: provar $y[n] = x[n] \ast h[n] \implies Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$ usando $m = n - k$). É rápido e pode valer muitos pontos!
