---
title: "Prova Final — Apostila Completa de Revisão + 11 Simulados Fechados (TEC 412)"
instituicao: "Universidade Estadual de Feira de Santana (UEFS) — DTEC"
disciplina: "TEC 412 - Sinais e Sistemas"
professor: "Prof. Dr. Edgar Silva Júnior"
tags:
  - sinais-e-sistemas
  - tec412
  - prova-final
  - revisao-completa
  - simulados
  - multipla-escolha
status: em-pratica
---

# Prova Final (TEC 412) — Guia Completo de Revisão + 11 Simulados Fechados

> [!info] Como usar este documento completo no Obsidian
> Este documento reúne **três peças num só lugar**:
> 1. **Apostila Completa de Revisão Pré-Simulado (Unidades 1, 2 e 3):** escrita em formato de livro-texto comentado, com contexto, intuição, deduções completas e exemplos resolvidos em câmera lenta (sem spoiler dos simulados!).
> 2. **Simulados 1 a 10 (40 questões × 2,5 pts):** seguem exatamente o padrão da 2ª e 3ª Avaliações do Prof. Dr. Edgar Silva Júnior (**4 questões × 2,5 pts = 10,00**, alternativas **A–E**), cobrindo as **3 provas reais** e as **3 listas oficiais**.
> 3. **Simulado 11 — Revisão Final Especial da Unidade 3 (12 questões em 6 blocos):** somente os tipos reais da **3ª Lista (Q2–Q8)** e da **3ª Prova (Q1–Q4)**, com guia de reconhecimento e fórmulas antes de cada bloco!
>
> - **Para simular a prova real sem spoiler:** use o PDF limpo `Simulados_Prova_Final_Caderno_de_Provas.pdf` (ou resolva direto daqui sem abrir as caixas recolhidas).
> - **Conferência em 2 etapas:** abra primeiro `Conferir Apenas o Gabarito` e só depois abra `Ver Resolução Passo a Passo e Análise (A–E)`.
> - **Arquivos PDF de apoio na mesma pasta:** `Simulados_Prova_Final_Caderno_de_Provas.pdf` (11 simulados sem gabarito) e `Simulados_Prova_Final_Gabarito_Comentado.pdf` (gabarito + resoluções das 52 questões).

---

## Mapa dos 11 Simulados (52 Questões — Cobertura Total do Semestre)

| Simulado | Perfil / Origem | Q1 (2,5 pts) | Q2 (2,5 pts) | Q3 (2,5 pts) | Q4 (2,5 pts) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [[#Simulado 1 — Espelho Direto das 3 Provas\|Simulado 1]] | Espelho das Provas 1–3 | **U1:** Energia de integral de impulsos | **U2:** Convolução discreta exponencial $\times$ degrau | **U3:** Pulso retangular CTFT vs. CTFS | **U3:** DTFT de filtro FIR atrasado (PG) |
| [[#Simulado 2 — Demonstrações & Passos Intermediários\|Simulado 2]] | Estilo Prova 3 (Q3–Q4) | **U1:** Periodicidade discreta | **U2:** Causalidade e estabilidade BIBO ($h[n]$) | **U3:** Série compacta sob reversão $\tilde{x}(-t)$ | **U3:** Demonstração da convolução na CTFT |
| [[#Simulado 3 — Foco U1 + Convolução Contínua\|Simulado 3]] | U1 pesada + U2/U3 | **U1:** Impulsos $\to u[Mn - n_0]$ | **U1:** Potência média e valor RMS | **U2:** Convolução contínua por intervalos | **U3:** Série de Fourier via Euler e MDC |
| [[#Simulado 4 — SLITs, Interconexões & Cosseno\|Simulado 4]] | Foco SLITs (U2 + U3) | **U1:** Propriedades de $y(t) = x(2t)$ | **U2:** Convolução discreta finita ($0 \le n \le 4$) | **U2:** Interconexão série-paralelo de SLITs | **U3:** EDO + entrada cosseno ($A$ e $t_0$) |
| [[#Simulado 5 — Simulado Final Boss (Mix Completo)\|Simulado 5]] | Mix completo 1 | **U1:** Propriedades do acumulador discreto | **U2:** Convolução contínua (dois pulsos) | **U3:** DTFT (3 amostras) + saída periódica | **U2+U3:** Gráficos de magnitude e fase (FIR) |
| [[#Simulado 6 — Par/Ímpar, Convolução Esquerda, Onda Quadrada e Blocos\|Simulado 6]] | Clássicos das Listas 1–3 | **U1:** Decomposição par/ímpar e energia | **U2:** Convolução esquerda $2^n u[-n] \ast u[n-1]$ | **U3:** Integral da CTFS (onda quadrada) | **U2:** Diagramas Forma Direta I vs. II |
| [[#Simulado 7 — Transformações, Exponenciais, Cossenos e Passa-Altas\|Simulado 7]] | Listas 1–3 (Oppenheim) | **U1:** Peneiragem de $\delta$ + $x(2t - 4)$ | **U2:** Convolução de duas exponenciais causais | **U3:** Converter $a_k$ em soma de cossenos | **U3:** DTFT do diferenciador (passa-altas) |
| [[#Simulado 8 — Conceitos A/D, BIBO Contínuo, CTFT e Parseval\|Simulado 8]] | Conceitual + Teoremas | **U1:** Contínuo/Discreto, A/D, Energia/Potência | **U2:** Causalidade e BIBO em 3 SLITs contínuos | **U3:** CTFT de exponencial deslocada | **U3:** Teorema de Parseval ($P_\infty$ e RMS) |
| [[#Simulado 9 — Sistema Afim, Teste LIT, Demonstração Real e Cosseno Discreto\|Simulado 9]] | Pegadinhas + Provas | **U1:** Propriedades de $y(t) = x(t - 2) + 3$ | **U2:** Teste LIT + superposição de impulsos | **U3:** Passos da demonstração da série real | **U3:** SLIT discreto com entrada cosseno |
| [[#Simulado 10 — Maratona Final Oficial (Mix dos 4 Grandes Clássicos)\|Simulado 10]] | Prova Final completa | **U1:** Soma de senoides ($T_0$, $P_\infty$ e RMS) | **U2:** Convolução contínua $e^{-2t}u(t-1) \ast u(t+2)$ | **U3:** DTFT de pulso simétrico (fase zero) | **U3:** Convolução via produto na DTFT |
| [[#Simulado 11 — Revisão Final Especial da Unidade 3 (Separado por Origem + Blocos!)\|Simulado 11 ★]] | **Especial U3 (3 Partes / 12 questões)** | **Parte I (Q1–Q4):** 4 questões OFICIAIS da 3ª Prova | **Parte II (Q5–Q7):** 3 questões OFICIAIS da 3ª Lista | **Parte III (Q8–Q12):** 5 variações adaptadas (números novos) | **Guias de método** em todos os blocos |

---

# Guia Completo de Revisão Pré-Simulado — Apostila de Estudo (Unidades 1, 2 e 3)

> [!tip] Leia com calma — este guia foi escrito para você entender o "porquê" de cada conta!
> Não é um formulário seco: cada seção explica **o contexto do assunto**, **a intuição física/matemática**, **as fórmulas deduzidas passo a passo**, **as armadilhas mais comuns nas alternativas erradas** e **exemplos resolvidos em câmera lenta** (com números diferentes dos 10 simulados, para você testar seu aprendizado de verdade depois!).
>
> **Sumário da Apostila:**
> - **Parte 1 (Unidade 1):** [[#1.1 Sinais, Sistemas e os Dois Eixos (Contínuo/Discreto vs. Analógico/Digital)\|1.1 Conceitos e Eixos]] · [[#1.2 Transformações da Variável Independente ($x(at + b)$)\|1.2 Transformações]] · [[#1.3 Decomposição em Parte Par e Parte Ímpar\|1.3 Par/Ímpar]] · [[#1.4 Funções Singulares: Degrau $u$ e Impulso $\delta$\|1.4 Degrau e Impulso]] · [[#1.5 Energia ($E_\infty$), Potência ($P_\infty$), RMS e Classificação\|1.5 Energia/Potência/RMS]] · [[#1.6 Periodicidade em Tempo Contínuo vs. Tempo Discreto\|1.6 Periodicidade]] · [[#1.7 As 5 Propriedades Fundamentais de Sistemas\|1.7 Propriedades de Sistemas]]
> - **Parte 2 (Unidade 2):** [[#2.1 O que é um SLIT e Por que a Convolução Existe\|2.1 Origem da Convolução]] · [[#2.2 Memória, Causalidade e Estabilidade BIBO Direto de $h$\|2.2 Propriedades por h]] · [[#2.3 Convolução em Tempo Discreto (PG Geral e os 3 Modelos de Prova)\|2.3 Convolução Discreta]] · [[#2.4 Convolução em Tempo Contínuo (Método e os 4 Modelos de Prova)\|2.4 Convolução Contínua]] · [[#2.5 Propriedades da Convolução e Interconexões Série-Paralelo\|2.5 Interconexões]] · [[#2.6 Diagramas em Blocos: Forma Direta I e Forma Direta II\|2.6 Forma Direta I e II]]
> - **Parte 3 (Unidade 3):** [[#3.1 Visão Geral do Domínio da Frequência e Autofunções de SLITs\|3.1 Mapa de Fourier]] · [[#3.2 Números Complexos Essenciais para Fourier\|3.2 Complexos]] · [[#3.3 Série de Fourier Contínua (CTFS): MDC+Euler, Integral e Parseval\|3.3 CTFS e Parseval]] · [[#3.4 Forma Compacta em Cossenos, Demonstração Real e $\tilde{x}(t-\tau)$ / $\tilde{x}(-t)$\|3.4 Série Compacta]] · [[#3.5 Transformada de Fourier Contínua (CTFT) e Ponte CTFT $\leftrightarrow$ CTFS no Pulso $\Pi(t/T)$\|3.5 CTFT e Pulso]] · [[#3.6 DTFT / Resposta em Frequência Discreta $H(e^{j\Omega})$ e Gráficos\|3.6 DTFT e Gráficos]] · [[#3.7 EDO + Entrada Cosseno ($A$ e $t_0$) e Demonstração da Convolução ($Y = X\cdot H$)\|3.7 EDO e Convolução]]
> - **Parte 4:** [[#4. Estratégia Ninja para Prova Fechada (8 Testes Relâmpago)\|4. 8 Testes Relâmpago para Prova Fechada]]

---

# PARTE 1 — UNIDADE 1: Sinais, Operações, Energia/Potência/RMS, Periodicidade e Sistemas

A Unidade 1 constrói toda a linguagem da disciplina. Antes de calcular convoluções ou transformadas de Fourier, precisamos saber **o que é um sinal**, **como manipulá-lo no tempo**, **como medir seu "tamanho" (energia/potência/RMS)**, **quando ele se repete** e **como classificar um sistema**.

---

## 1.1 Sinais, Sistemas e os Dois Eixos (Contínuo/Discreto vs. Analógico/Digital)

### O que é um sinal e o que é um sistema?
- Um **sinal** é uma função que carrega informação sobre algum fenômeno físico ou matemático — por exemplo, a tensão elétrica em um circuito ao longo do tempo $v(t)$, a onda sonora captada por um microfone, ou o valor de fechamento de uma ação a cada dia $x[n]$.
- Um **sistema** é qualquer processo, circuito ou algoritmo que recebe um ou mais sinais de **entrada** ($x(t)$ ou $x[n]$) e produz um ou mais sinais de **saída** ($y(t)$ ou $y[n]$). Escrevemos simbolicamente $x(t) \longrightarrow \boxed{\text{Sistema}} \longrightarrow y(t)$.

### A confusão nº 1 de prova: Contínuo/Discreto NÃO é o mesmo que Analógico/Digital!
No dia a dia as pessoas usam "contínuo" como sinônimo de "analógico" e "discreto" como sinônimo de "digital". Em Sinais e Sistemas, isso é **errado** e gera pegadinhas clássicas de prova! A chave para nunca errar é separar mentalmente os **dois eixos do gráfico**:

| Classificação | Qual eixo define? | Definição rigorosa | Como enxergar no gráfico | Exemplos reais |
| :--- | :--- | :--- | :--- | :--- |
| **Tempo Contínuo $x(t)$** | **Eixo horizontal (tempo / domínio)** | Definido para **todo** instante real $t \in \mathbb{R}$ (entre quaisquer dois instantes existem infinitos outros instantes). | Uma curva traçada sem "buracos" no eixo horizontal (pode até ter saltos verticais, como o degrau!). | Tensão na tomada, temperatura de uma sala, som no ar. |
| **Tempo Discreto $x[n]$** | **Eixo horizontal (tempo / domínio)** | Definido **apenas** em instantes isolados indexados por inteiros $n \in \mathbb{Z}$. Entre $n = 1$ e $n = 2$, o sinal simplesmente **não existe** (não é zero — é indefinido!). | Gráfico de hastes (*stem* / pirulitos) apenas nos inteiros $n = \dots, -1, 0, 1, 2, \dots$. | Amostras de áudio $x[n] = x(nT_s)$, saldo bancário diário. |
| **Sinal Analógico** | **Eixo vertical (amplitude / imagem)** | A amplitude pode assumir **infinitos valores contínuos** dentro de um intervalo real (ex.: qualquer número real entre $-5\text{ V}$ e $+5\text{ V}$, como $1{,}4142135\dots\text{ V}$). | As alturas podem cair em qualquer ponto da régua vertical, sem degraus pré-fixados. | Saída direta de um microfone ou termopar. |
| **Sinal Digital** | **Eixo vertical (amplitude / imagem)** *(e na prática também discreto no tempo)* | A amplitude só pode assumir um **conjunto finito (quantizado) de valores** — por exemplo, $2^B$ níveis possíveis representados por $B$ bits. | As alturas só podem cair sobre linhas horizontais fixas (níveis de quantização). | Áudio MP3/WAV, imagem PNG, bits num microcontrolador. |

> [!important] Por que a conversão Analógico $\to$ Digital (A/D) prova que os dois conceitos são independentes?
> Para transformar um sinal analógico contínuo (como sua voz no microfone) em um arquivo digital no computador, o conversor A/D faz **duas etapas separadas**:
> 1. **Amostragem (discretiza o eixo horizontal):** mede o sinal a cada $T_s$ segundos. O resultado logo após a amostragem é um sinal de **tempo discreto**, porém ainda de **amplitude analógica** (pois a tensão medida ainda pode ser qualquer número real)!
> 2. **Quantização e Codificação (discretiza o eixo vertical):** arredonda cada amostra para o nível mais próximo dentre $2^B$ níveis possíveis e atribui uma palavra binária. Só agora o sinal se torna **digital**!

### Analogia Definitiva + As 4 Combinações Possíveis (Para Nunca Mais Confundir!)
Pense no gráfico de qualquer sinal como respondendo a **duas perguntas totalmente independentes**:
- **Eixo horizontal (Tempo $\to$ Contínuo vs. Discreto):** *"Em quais instantes o sinal existe?"*
  - **Tempo Contínuo $x(t)$:** como um **vídeo contínuo da realidade** — existe em todos os instantes ($t = 1\text{ s}$, $1{,}5\text{ s}$, $1{,}00001\text{ s}\dots$), sem buracos.
  - **Tempo Discreto $x[n]$:** como **tirar uma foto a cada $1$ segundo** ($n = 0, 1, 2, 3\dots$) — entre a foto $1$ e a foto $2$ não existe dado (não é zero; é indefinido!).
- **Eixo vertical (Amplitude $\to$ Analógico vs. Digital):** *"Quais alturas (valores) o sinal pode assumir?"*
  - **Analógico:** funciona como uma **rampa** (ou um botão giratório antigo de volume) — pode assumir **infinitos valores reais** entre dois limites (ex.: $2{,}314159\dots\text{ V}$).
  - **Digital:** funciona como uma **escada com degraus fixos** — só pode assumir um **conjunto finito de níveis permitidos** (ex.: apenas $0\text{ V}$ ou $5\text{ V}$, ou $2^B$ degraus em $B$ bits). Nada entre um degrau e outro é permitido!

Como cada eixo decide sua própria regra, existem **4 combinações possíveis** (por isso "discreto" e "digital" **não** são sinônimos!):

| Combinação (Horizontal + Vertical) | Eixo do Tempo | Eixo da Amplitude | Exemplo concreto do dia a dia / engenharia |
| :--- | :---: | :---: | :--- |
| **1. Tempo Contínuo + Analógico** | Contínuo ($t \in \mathbb{R}$) | Infinitos valores (rampa) | Sua voz no ar; tensão senoidal na tomada. |
| **2. Tempo Discreto + Analógico** | Discreto ($n \in \mathbb{Z}$) | Infinitos valores (rampa) | Medir a temperatura real da sala 1 vez por hora sem arredondar ($24{,}7381\dots^\circ\text{C}$); saída de um circuito **amostrador** antes da quantização! |
| **3. Tempo Contínuo + Digital (quantizado)** | Contínuo ($t \in \mathbb{R}$) | Níveis fixos (escada) | Interruptor de luz ou pino de saída de um microcontrolador visto no osciloscópio: só vale $0\text{ V}$ ou $5\text{ V}$, mas existe em todo instante real $t \in \mathbb{R}$! |
| **4. Tempo Discreto + Digital** | Discreto ($n \in \mathbb{Z}$) | Níveis fixos (escada) | Arquivo de áudio MP3/WAV no computador: existe só nas amostras $n = 0, 1, 2, \dots$ **e** cada amostra está arredondada em $B$ bits. |

> [!tip] Resumo de 1 frase para a prova
> - **Contínuo / Discreto** olha **da esquerda para a direita** (eixo do **tempo**).
> - **Analógico / Digital** olha **de baixo para cima** (eixo da **amplitude**).

---

## 1.2 Transformações da Variável Independente ($x(at + b)$)

Transformar a variável independente significa mexer **no eixo horizontal do tempo** ($t$ ou $n$) — sem alterar as alturas verticais do sinal. Existem três operações básicas:

1. **Deslocamento temporal — $x(t - t_0)$:**
   - Se **$t_0 > 0$** (ex.: $x(t - 3)$): **atrasa** o sinal, movendo o gráfico **$3$ unidades para a DIREITA**.
   - Se **$t_0 < 0$** (ex.: $x(t + 3)$): **adianta** o sinal, movendo o gráfico **$3$ unidades para a ESQUERDA**.
   - **Por que o sinal parece "ao contrário"?** Pense no evento que acontecia em $t = 0$ no sinal original $x(\cdot)$ (ou seja, quando o argumento dentro dos parênteses era $0$). No novo sinal $y(t) = x(t - 3)$, quando é que o argumento dentro dos parênteses zera? Quando $t - 3 = 0 \iff \mathbf{t = +3}$! Ou seja, o que acontecia em $0$ agora só acontece em $t = +3$ (mais tarde $\to$ deslocou para a direita!).

2. **Escalonamento temporal — $x(at)$ (com $a > 0$):**
   - Se **$a > 1$** (ex.: $x(2t)$): **comprime** (acelera) o sinal por um fator $a$. Imagine assistir a um vídeo em velocidade **2x**: um vídeo que durava $4$ segundos passa a durar apenas $4 / 2 = 2$ segundos!
   - Se **$0 < a < 1$** (ex.: $x(t/2)$): **expande** (desacelera) o sinal (vídeo em câmera lenta **0,5x**: $4$ segundos viram $8$ segundos).

3. **Reversão temporal — $x(-t)$:**
   - Espelha o gráfico em relação ao eixo vertical ($t = 0$). O que estava em $t = +3$ vai para $t = -3$, e vice-versa (como tocar um áudio de trás para frente).

### A grande pegadinha: operações combinadas $y(t) = x(at + b)$!
Quando há **deslocamento E escalonamento juntos**, como em $y(t) = x(2t - 4)$, a **ordem importa**! Se você comprimir primeiro e depois deslocar $4$ para a direita, você chega em $x(2(t - 4)) = x(2t - 8)$, que está **ERRADO**!

Existem **dois jeitos 100% infalíveis** de nunca errar $y(t) = x(at + b)$:
- **Jeito 1 (Regra da Ordem Correta):** **SEMPRE faça o deslocamento ($+b$) PRIMEIRO, e o escalonamento/reversão ($a$) POR ÚLTIMO!**
  - Em $x(2t - 4)$: (1º) desloca $4$ para a direita $\to x(t - 4)$; (2º) comprime por $2$ (divide o eixo horizontal por $2$) $\to x(2t - 4)$.
- **Jeito 2 (O Método da Inequação — IMPOSSÍVEL ERRAR EM PROVA!):**
  Se o sinal original $x(\cdot)$ existe no intervalo $\alpha \le (\text{argumento}) \le \beta$, basta substituir o argumento por $at + b$ e isolar $t$ algebricamente!

> [!example] Exemplo Resolvido 1.1 — Transformação Combinada $y(t) = x(3t - 6)$ e $z(t) = x(-2t + 4)$
> **Problema:** Suponha que $x(t)$ seja não nulo apenas no intervalo $-3 \le t \le 6$. Determine onde $y(t) = x(3t - 6)$ e $z(t) = x(-2t + 4)$ são não nulos.
>
> - **Para $y(t) = x(3t - 6)$:** exigimos que o argumento fique entre $-3$ e $6$:
>   $$-3 \le 3t - 6 \le 6$$
>   Somando $6$ em tudo: $3 \le 3t \le 12$. Dividindo por $3$:
>   $$\mathbf{1 \le t \le 4}$$
>   *(Note a lógica: a largura original era $6 - (-3) = 9$; após comprimir por $3$, a nova largura é $9/3 = 3$, exatamente $4 - 1 = 3$! E note que se tivéssemos colocado $3$ em evidência: $x(3(t - 2))$, primeiro comprimimos $[-3,6] \to [-1,2]$ e depois deslocamos $+2 \to [1,4]$ — bate exatamente!)*
>
> - **Para $z(t) = x(-2t + 4)$:** exigimos $-3 \le -2t + 4 \le 6$:
>   Subtraindo $4$: $-7 \le -2t \le 2$. Dividindo por $-2$ *(ATENÇÃO: dividir inequação por número negativo **INVERTE** os sinais $\le$!)*:
>   $$3{,}5 \ge t \ge -1 \iff \mathbf{-1 \le t \le 3{,}5}$$
>   *(A largura original $9$ dividida por $\lvert -2\rvert = 2$ dá $4{,}5$, exatamente $3{,}5 - (-1) = 4{,}5$!)*

---

## 1.3 Decomposição em Parte Par e Parte Ímpar

### O que são sinais pares e ímpares?
- Um sinal é **par** (*even*) quando é simétrico como um espelho em torno do eixo vertical ($t = 0$):
  $$x(-t) = x(t) \qquad \text{(ex.: } \cos(\omega t),\; t^2,\; \lvert t\rvert,\; \text{pulso simétrico } \Pi(t/T)\text{)}$$
- Um sinal é **ímpar** (*odd*) quando é antissimétrico em torno da origem:
  $$x(-t) = -x(t) \qquad \text{(ex.: } \sin(\omega t),\; t,\; t^3\text{)}$$
  *(Consequência imediata: todo sinal ímpar em $t = 0$ **precisa valer zero**, pois $x(0) = -x(0) \implies 2x(0) = 0 \implies x(0) = 0$! O mesmo vale no discreto: $x_o[0] = 0$ sempre!)*

### Todo sinal qualquer pode ser quebrado em (Parte Par) + (Parte Ímpar)!
Mesmo que um sinal $x(t)$ não seja nem par nem ímpar (por exemplo, um pulso que só existe em $t > 0$), existe uma **única** maneira de escrevê-lo como $x(t) = x_e(t) + x_o(t)$:

$$x_e(t) = \mathcal{E}v\{x(t)\} = \frac{x(t) + x(-t)}{2} \qquad\text{e}\qquad x_o(t) = \mathcal{O}d\{x(t)\} = \frac{x(t) - x(-t)}{2}$$

*(No tempo discreto, exatamente a mesma fórmula trocando $t$ por $n$: $x_e[n] = \frac{x[n] + x[-n]}{2}$ e $x_o[n] = \frac{x[n] - x[-n]}{2}$.)*

**Por que essas fórmulas funcionam?**
1. Some as duas: $x_e(t) + x_o(t) = \frac{x(t)+x(-t)+x(t)-x(-t)}{2} = \frac{2x(t)}{2} = x(t)$ (recupera o sinal original!).
2. Teste a paridade de $x_e$: $x_e(-t) = \frac{x(-t)+x(t)}{2} = x_e(t)$ (sempre par!).
3. Teste a paridade de $x_o$: $x_o(-t) = \frac{x(-t)-x(t)}{2} = -x_o(t)$ (sempre ímpar!).

### Propriedade de Ouro da Energia (Ortogonalidade Par/Ímpar!)
Como o produto de uma função par por uma função ímpar é sempre uma função **ímpar**, e a integral de qualquer função ímpar num intervalo simétrico $(-\infty, +\infty)$ é **ZERO** ($\int_{-\infty}^{\infty} x_e(t)x_o(t)\,dt = 0$), ao calcular a energia de $x(t) = x_e(t) + x_o(t)$ o termo cruzado desaparece:
$$E_x = \int_{-\infty}^{+\infty} \big(x_e(t) + x_o(t)\big)^2\,dt = \int_{-\infty}^{+\infty} x_e^2(t)\,dt + \underbrace{2\int_{-\infty}^{+\infty} x_e(t)x_o(t)\,dt}_{=\,0} + \int_{-\infty}^{+\infty} x_o^2(t)\,dt = \mathbf{E_{x_e} + E_{x_o}}$$

> [!example] Exemplo Resolvido 1.2 — Decomposição Par/Ímpar e Conservação de Energia
> **Problema:** Considere o pulso causal $x(t) = 6$ para $0 < t < 3$ ($0$ fora). Encontre $x_e(t)$, $x_o(t)$ e verifique $E_x = E_{x_e} + E_{x_o}$.
>
> 1. **Escrever $x(-t)$:** rebatendo o intervalo $(0, 3)$ em relação a $t = 0$, temos $x(-t) = 6$ para $-3 < t < 0$ ($0$ fora).
> 2. **Calcular a parte par $x_e(t) = \frac{1}{2}[x(t) + x(-t)]$ trecho por trecho:**
>    - Em $-3 < t < 0$: $x(t) = 0$ e $x(-t) = 6 \implies x_e(t) = \frac{0 + 6}{2} = \mathbf{+3}$.
>    - Em $0 < t < 3$: $x(t) = 6$ e $x(-t) = 0 \implies x_e(t) = \frac{6 + 0}{2} = \mathbf{+3}$.
>    - Fora de $(-3, 3)$: $x_e(t) = 0$. *(Logo $x_e(t)$ é um pulso simétrico de altura $+3$ em $-3 < t < 3$!)*
> 3. **Calcular a parte ímpar $x_o(t) = \frac{1}{2}[x(t) - x(-t)]$ trecho por trecho:**
>    - Em $-3 < t < 0$: $x_o(t) = \frac{0 - 6}{2} = \mathbf{-3}$.
>    - Em $0 < t < 3$: $x_o(t) = \frac{6 - 0}{2} = \mathbf{+3}$.
>    - Fora de $(-3, 3)$ (e em $t = 0$): $x_o(t) = 0$.
> 4. **Conferir somando os dois:** em $(-3, 0)$ dá $+3 + (-3) = 0$; em $(0, 3)$ dá $+3 + 3 = 6$ — recuperou $x(t)$ perfeitamente!
> 5. **Conferir as energias:**
>    - $E_x = \int_{0}^{3} 6^2\,dt = 36\cdot 3 = \mathbf{108}$.
>    - $E_{x_e} = \int_{-3}^{3} 3^2\,dt = 9\cdot 6 = \mathbf{54}$.
>    - $E_{x_o} = \int_{-3}^{0} (-3)^2\,dt + \int_{0}^{3} 3^2\,dt = 9\cdot 3 + 9\cdot 3 = \mathbf{54}$.
>    - $E_{x_e} + E_{x_o} = 54 + 54 = \mathbf{108} = E_x$! *(Note o padrão para sinais causais: sempre metade da energia vai para $x_e$ e metade vai para $x_o$!)*

---

## 1.4 Funções Singulares: Degrau $u$ e Impulso $\delta$

Duas funções especiais são os "tijolos" com que construímos quase todos os sinais e sistemas do curso: o **degrau unitário** e o **impulso unitário**.

### 1. O Degrau Unitário ($u[n]$ e $u(t)$)
O degrau funciona como uma **chave liga/desliga** matemática:
- **Regra universal de leitura:** $u(\text{argumento}) = 1$ sempre que **$\text{argumento} \ge 0$**, e vale **$0$** quando **$\text{argumento} < 0$**.
  - $u(t + 5) = 1 \iff t + 5 \ge 0 \iff t \ge -5$ *(liga em $t = -5$ e fica ligado até $+\infty$)*.
  - $u(t - 2) = 1 \iff t - 2 \ge 0 \iff t \ge +2$ *(liga em $t = +2$)*.
  - $u(-t + 4) = 1 \iff -t + 4 \ge 0 \iff t \le 4$ *(degrau invertido: fica ligado de $-\infty$ até $t = 4$, e desliga depois!)*.
- **Como construir um pulso retangular (janela) usando degraus?**
  Subtraindo dois degraus! Por exemplo, $u(t - a) - u(t - b)$ (com $a < b$):
  - Antes de $a$: $0 - 0 = 0$.
  - Entre $a$ e $b$: o primeiro já ligou ($1$) e o segundo ainda está desligado ($0$) $\implies 1 - 0 = \mathbf{1}$.
  - Depois de $b$: ambos estão ligados $\implies 1 - 1 = \mathbf{0}$.
  - **Cuidado no tempo discreto!** $u[n - a] - u[n - b]$ vale $1$ para **$a \le n \le b - 1$** (em $n = b$ o segundo degrau já ligou e cancela!). Logo a quantidade de amostras iguais a $1$ é exatamente $b - a$. Exemplo: $u[n - 2] - u[n - 6]$ vale $1$ apenas em $n = 2, 3, 4, 5$ ($4$ amostras!).

### 2. O Impulso Unitário ($\delta[n]$ no discreto vs. $\delta(t)$ no contínuo)
- **No tempo discreto ($\delta[n]$ — Delta de Kronecker):** é super simples! É apenas uma amostra igual a $1$ na origem e $0$ em todo o resto:
  $$\delta[n] = \begin{cases} 1, & n = 0 \\ 0, & n \ne 0 \end{cases} \qquad\implies\qquad \delta[n - n_0] = \begin{cases} 1, & n = n_0 \\ 0, & n \ne n_0 \end{cases}$$
  **Relações fundamentais com o degrau discreto:**
  $$\delta[n] = u[n] - u[n - 1] \qquad\text{e}\qquad u[n] = \sum_{k=0}^{+\infty} \delta[n - k] = \sum_{m=-\infty}^{n} \delta[m]$$
  *(Pense visualmente: se você somar um impulso em $0$, outro em $1$, outro em $2$, outro em $3\dots$, você constrói a "escada" de uns do degrau $u[n]$! E se subtrair $u[n - 1]$ de $u[n]$, todos os uns de $n \ge 1$ se cancelam e sobra apenas o $1$ em $n = 0$, ou seja, $\delta[n]$!)*

- **No tempo contínuo ($\delta(t)$ — Delta de Dirac):** aqui **não** é uma função comum de altura $1$! Pense em um retângulo de largura $\Delta \to 0$ e altura $1/\Delta \to \infty$, de modo que sua **ÁREA total seja sempre igual a $1$**:
  $$\delta(t) = 0 \text{ para } t \ne 0 \qquad\text{e}\qquad \int_{-\infty}^{+\infty} \delta(t)\,dt = 1$$
  - **Propriedade da Peneiragem / Amostragem (cai MUITO em prova!):** quando um impulso deslocado $\delta(t - t_0)$ multiplica uma função contínua $f(t)$ dentro de uma integral, ele "peneira" (extrai) o valor da função exatamente no ponto onde o argumento do impulso zera ($t = t_0$):
    $$\int_{-\infty}^{+\infty} f(t)\,\delta(t - t_0)\,dt = f(t_0)$$
    *(Cuidado com os limites da integral! Se a integral for $\int_a^b f(t)\delta(t - t_0)\,dt$, o resultado só dá $f(t_0)$ se o ponto $t_0$ estiver **dentro** de $[a, b]$; se $t_0$ estiver fora, a integral vale **$0$**!)*
  - **Relação integral/derivada com o degrau contínuo:** a integral acumulada de um impulso deslocado liga um degrau exatamente na posição do impulso:
    $$\int_{-\infty}^{t} \delta(\tau - t_0)\,d\tau = u(t - t_0) \qquad\text{e}\qquad \frac{d}{dt}u(t - t_0) = \delta(t - t_0)$$
    *(Por quê? Enquanto $t < t_0$, a integral de $-\infty$ até $t$ ainda não passou pelo pico em $t_0$, logo a área acumulada é $0$. No instante em que $t$ ultrapassa $t_0$, a integral engloba toda a área unitária do impulso e pula instantaneamente para $1$ — exatamente o degrau $u(t - t_0)$!)*

> [!example] Exemplo Resolvido 1.3 — Integral de Impulsos, Energia $E_\infty$ e Peneiragem
> **Problema A:** Seja $x(t) = 3\delta(t + 1) - 3\delta(t - 4)$. Calcule $E_\infty$ para $y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$.
> 1. **Integrar os impulsos usando $\int_{-\infty}^{t} \delta(\tau - t_0)\,d\tau = u(t - t_0)$:**
>    $$y(t) = 3u(t + 1) - 3u(t - 4) = \begin{cases} 3, & -1 \le t < 4 \\ 0, & \text{caso contrário} \end{cases}$$
>    *(Em $t = -1$, o sinal sobe para $+3$; em $t = +4$, o segundo termo subtrai $3$ e devolve o sinal para $0$. Temos um retângulo de altura $3$ e base $4 - (-1) = 5$.)*
> 2. **Calcular a energia total $E_\infty = \int_{-\infty}^{\infty} \lvert y(t)\rvert^2\,dt$:**
>    *(NUNCA esqueça de elevar a altura $3$ ao quadrado! Energia é integral do **quadrado**, não da área simples!)*
>    $$E_\infty = \int_{-1}^{4} 3^2\,dt = \int_{-1}^{4} 9\,dt = 9\cdot\big(4 - (-1)\big) = 9\cdot 5 = \mathbf{45}$$
>
> **Problema B:** Calcule $I = \displaystyle\int_{-\infty}^{+\infty} (2t^2 - 5t + 4)\,\delta(t - 3)\,dt$.
> - O argumento do impulso zera em $t - 3 = 0 \iff t = 3$ (que pertence a $(-\infty, +\infty)$).
> - Pela propriedade da peneiragem, basta substituir $t = 3$ na função:
>   $$I = 2(3)^2 - 5(3) + 4 = 18 - 15 + 4 = \mathbf{7}$$

> [!example] Exemplo Resolvido 1.4 — Reescrever Somatório de Impulsos como $u[Mn - n_0]$ (Passo a Passo!)
> **Problema:** Escreva $x[n] = 1 - \displaystyle\sum_{k=2}^{+\infty} \delta[n - 1 - k]$ na forma $x[n] = u[Mn - n_0]$ e determine $M$ e $n_0$.
>
> 1. **Descobrir para quais $n$ o somatório vale $1$:**
>    Um termo $\delta[n - 1 - k]$ só vale $1$ quando seu argumento é zero: $n - 1 - k = 0 \iff k = n - 1$.
>    Como o somatório só corre para $k = 2, 3, 4, \dots$ (ou seja, $k \ge 2$), existirá um $k$ que faz o impulso disparar **se e somente se** $n - 1 \ge 2 \iff \mathbf{n \ge 3}$.
>    *(Confira testando na mão! Para $n = 2$: $\sum_{k=2}^\infty \delta[1 - k] = \delta[-1] + \delta[-2] + \dots = 0$. Para $n = 3$: $\delta[2-2] + \delta[2-3] + \dots = \delta[0] + 0 = 1$!)*
> 2. **Subtrair de $1$:**
>    - Para $n \ge 3$: $x[n] = 1 - 1 = 0$.
>    - Para $n \le 2$: $x[n] = 1 - 0 = 1$.
> 3. **Reescrever a condição $n \le 2$ no formato $(\text{expressão}) \ge 0$:**
>    Passe o $n$ para a direita (ou multiplique por $-1$):
>    $$n \le 2 \iff 2 - n \ge 0 \iff -n + 2 \ge 0 \implies x[n] = u[-n + 2]$$
> 4. **Extrair $M$ e $n_0$ comparando $-n + 2$ com $Mn - n_0$:**
>    - Quem multiplica $n$? **$M = -1$**.
>    - Quem ocupa o lugar de $-n_0$? $-n_0 = +2 \implies \mathbf{n_0 = -2}$ *(CUIDADO com esse sinal de menos na frente de $n_0$! Teste substituindo de volta: $u[(-1)n - (-2)] = u[-n + 2]$. Em $n = 2$ dá $u[0] = 1$; em $n = 3$ dá $u[-1] = 0$. Perfeito!)*

---

## 1.5 Energia ($E_\infty$), Potência ($P_\infty$), RMS e Classificação

### Por que existem duas medidas diferentes (Energia e Potência)?
Pense na física elétrica: se um sinal $x(t)$ for a tensão aplicada sobre um resistor de $1\,\Omega$, a potência instantânea dissipada é $p(t) = \lvert x(t)\rvert^2$.
- Se o sinal tiver **duração finita** (ou decair rápido para zero, como um pulso retangular ou $e^{-t}u(t)$), a **energia total** gasta em toda a eternidade é um número finito:
  $$E_\infty = \int_{-\infty}^{+\infty} \lvert x(t)\rvert^2\,dt \qquad\text{(contínuo)} \qquad\qquad E_\infty = \sum_{n=-\infty}^{+\infty} \lvert x[n]\rvert^2 \qquad\text{(discreto)}$$
- Mas e se o sinal **nunca acabar** (por exemplo, uma senoide $\cos(\omega_0 t)$ que oscila de $-\infty$ até $+\infty$, ou uma constante DC)? A energia acumulada de $-\infty$ a $+\infty$ será **infinita** ($E_\infty = \infty$)! Para medir o tamanho desses sinais eternos, calculamos a **potência média** (energia dividida pelo tempo):
  $$P_\infty = \lim_{T \to \infty} \frac{1}{2T}\int_{-T}^{+T} \lvert x(t)\rvert^2\,dt \qquad\text{e, se } x(t) \text{ for periódico de período } T_0:\qquad P_\infty = \frac{1}{T_0}\int_{0}^{T_0} \lvert x(t)\rvert^2\,dt$$

### Classificação oficial (cai muito em questão conceitual!)
| Tipo de sinal | Condição em $E_\infty$ | Condição em $P_\infty$ | Exemplos típicos |
| :--- | :---: | :---: | :--- |
| **Sinal de Energia** | $0 < E_\infty < \infty$ (finita) | **$P_\infty = 0$** (energia finita dividida por tempo infinito = $0$!) | Pulso retangular, $e^{-2t}u(t)$, $(1/2)^n u[n]$. |
| **Sinal de Potência** | **$E_\infty = \infty$** (infinita) | $0 < P_\infty < \infty$ (finita) | Qualquer sinal periódico não nulo ($\cos(\omega_0 t)$), constante DC, degrau $u(t)$ ($P_\infty = 1/2$). |
| **Nem de energia nem de potência** | $E_\infty = \infty$ | $P_\infty = \infty$ | Sinais que crescem sem limite: rampa $t\,u(t)$, exponencial crescente $e^{t}u(t)$. |

### Valor RMS (*Root Mean Square*) — Dedução Completa!
O valor RMS de um sinal periódico responde à pergunta: *"qual tensão contínua (DC) constante entregaria a mesma potência média no resistor?"*. Matematicamente, basta tirar a raiz quadrada da potência média:
$$x_{\text{RMS}} = \sqrt{P_\infty} = \sqrt{\frac{1}{T_0}\int_{0}^{T_0} \lvert x(t)\rvert^2\,dt}$$

**Dedução para uma senoide pura $x(t) = A\sin(2\pi f_0 t + \phi)$ (Questão clássica da 1ª Prova!):**
1. Elevamos ao quadrado usando a identidade trigonométrica $\sin^2\theta = \dfrac{1 - \cos(2\theta)}{2}$ *(ou $\cos^2\theta = \frac{1 + \cos(2\theta)}{2}$)*:
   $$P_\infty = \frac{1}{T_0}\int_{0}^{T_0} A^2\sin^2(2\pi f_0 t + \phi)\,dt = \frac{A^2}{2T_0}\int_{0}^{T_0} \Big(1 - \cos(4\pi f_0 t + 2\phi)\Big)\,dt$$
2. Como $T_0 = \frac{1}{f_0}$, o termo $\cos(4\pi f_0 t + 2\phi)$ completa **exatamente 2 ciclos inteiros** entre $0$ e $T_0$ — a área positiva cancela exatamente a área negativa, então sua integral é **ZERO**!
3. Sobra apenas a integral de $1$ de $0$ até $T_0$, que vale $T_0$:
   $$P_\infty = \frac{A^2}{2T_0}\cdot T_0 = \frac{A^2}{2} \implies \boxed{x_{\text{RMS}} = \frac{A}{\sqrt{2}} \approx 0{,}707\,A}$$
   *(Conclusão importantíssima: o valor RMS de uma senoide depende **APENAS** da amplitude de pico $A$ — **independe da frequência $f_0$ e da fase $\phi$**!)*

### Potência e RMS de uma SOMA de DC + Senoides de Frequências Distintas (Ortogonalidade!)
Suponha que temos $x(t) = A_0 + A_1\cos(\omega_1 t + \phi_1) + A_2\sin(\omega_2 t + \phi_2) + \dots$ com **todas as frequências $\omega_1, \omega_2, \dots$ distintas entre si e diferentes de zero**.
Ao elevar $x(t)$ ao quadrado, aparecem os quadrados individuais **mais** os termos cruzados do tipo $2A_0 A_1\cos(\omega_1 t)$ ou $2A_1 A_2\cos(\omega_1 t)\sin(\omega_2 t)$.
Pelas identidades de produto-em-soma ($\cos\alpha\sin\beta = \frac{1}{2}[\sin(\alpha+\beta) - \sin(\alpha-\beta)]$), como $\omega_1 \ne \omega_2$, **nenhum** termo cruzado tem frequência zero — todos são oscilações puras cuja média no tempo é **ZERO**! (Dizemos que senoides de frequências distintas são **ortogonais**.)

Logo, as **POTÊNCIAS** (e **NÃO** as amplitudes nem os valores RMS!) se somam diretamente:
$$\boxed{P_\infty = A_0^2 + \frac{A_1^2}{2} + \frac{A_2^2}{2} + \dots} \qquad\text{e só no final:}\qquad \boxed{x_{\text{RMS}} = \sqrt{P_\infty}}$$

> [!warning] As 3 armadilhas clássicas de prova em RMS de soma!
> 1. **Dividir o termo DC ($A_0^2$) por $2$:** ERRADO! A constante $A_0$ não oscila — seu valor médio ao quadrado é $A_0^2$ inteiro (sem dividir por $2$!).
> 2. **Esquecer de dividir os termos senoidais ($A_k^2$) por $2$:** ERRADO! Cada senoide entra com $A_k^2 / 2$.
> 3. **Somar os valores RMS diretamente ($A_0 + \frac{A_1}{\sqrt{2}} + \frac{A_2}{\sqrt{2}}$):** ERRADO! Raiz da soma **não** é soma das raízes ($\sqrt{a + b} \ne \sqrt{a} + \sqrt{b}$)!

> [!example] Exemplo Resolvido 1.5 — Potência Média e RMS de Soma Ortogonal
> **Problema:** Calcule $P_\infty$ e $x_{\text{RMS}}$ de $x(t) = 4 + 6\cos(5\pi t) + 2\sqrt{2}\sin(15\pi t)$.
> 1. Verificamos as frequências: $0$ (DC), $5\pi$ e $15\pi$ — todas distintas (ortogonais!).
> 2. Somamos as potências individuais (DC sem $\div 2$; senoides com $\div 2$):
>    $$P_\infty = 4^2 + \frac{6^2}{2} + \frac{(2\sqrt{2})^2}{2} = 16 + \frac{36}{2} + \frac{4\cdot 2}{2} = 16 + 18 + 4 = \mathbf{38}$$
> 3. Tiramos a raiz quadrada apenas no final:
>    $$x_{\text{RMS}} = \sqrt{38} \approx 6{,}16$$

---

## 1.6 Periodicidade em Tempo Contínuo vs. Tempo Discreto

### 1. Tempo Contínuo: $x(t + T) = x(t)$ para todo $t \in \mathbb{R}$
- O menor $T > 0$ que satisfaz isso é o **período fundamental $T_0$**.
- **Para uma única senoide $\cos(\omega_0 t + \phi)$ ou $e^{j\omega_0 t}$:** é **SEMPRE periódica** para qualquer $\omega_0 \ne 0$ real, com período:
  $$T_0 = \frac{2\pi}{\lvert\omega_0\rvert}$$
- **Para uma SOMA de duas ou mais senoides contínuas** (ex.: $x(t) = A\cos(\omega_1 t) + B\sin(\omega_2 t)$):
  Para a soma inteira se repetir após $T_0$, é preciso que tanto a primeira quanto a segunda completem um número **inteiro** de ciclos em $T_0$: $T_0 = k_1 T_1 = k_2 T_2$.
  - **Condição de existência:** a razão $\dfrac{T_1}{T_2} = \dfrac{\omega_2}{\omega_1}$ precisa ser um **número racional** (por exemplo, $\cos(t) + \cos(\pi t)$ **não** é periódico porque $\frac{\pi}{1}$ é irracional!).
  - **Como achar $T_0$ sem errar (2 métodos equivalentes!):**
    - **Via Períodos (MMC):** ache $T_1 = \frac{2\pi}{\omega_1}$ e $T_2 = \frac{2\pi}{\omega_2}$, escreva como frações irredutíveis e pegue o menor múltiplo comum: $T_0 = \text{MMC}(T_1, T_2) = \frac{\text{MMC}(\text{numeradores})}{\text{MDC}(\text{denominadores})}$.
    - **Via Frequências (MDC — igual na Série de Fourier!):** coloque $\omega_1$ e $\omega_2$ no mesmo denominador, ache a frequência fundamental $\omega_0 = \text{MDC}(\omega_1, \omega_2)$ e faça $T_0 = \dfrac{2\pi}{\omega_0}$!

### 2. Tempo Discreto: $x[n + N] = x[n]$ para todo $n \in \mathbb{Z}$
Aqui mora uma das maiores diferenças de toda a disciplina! No tempo discreto, o deslocamento $N$ **precisa obrigatoriamente ser um NÚMERO INTEIRO POSITIVO** ($N \in \{1, 2, 3, \dots\}$), pois $x[n + 2{,}7]$ nem faz sentido!

Por que $\cos(5t)$ contínuo **É** periódico, mas $\cos(5n)$ discreto **NÃO É**?
Queremos $\cos(5(n + N)) = \cos(5n) \iff 5N = 2\pi m$ para algum inteiro $m \ge 1 \iff N = \dfrac{2\pi m}{5}$. Como $\pi$ é irracional, **nenhum** inteiro $m \ge 1$ consegue tornar $\frac{2\pi m}{5}$ inteiro! Logo as amostras de $\cos(5n)$ nunca mais caem exatamente nos mesmos valores — ele **não** é periódico!

**Receita infalível de 3 passos para $\cos(\Omega_0 n + \phi)$, $\sin(\Omega_0 n + \phi)$ ou $e^{j\Omega_0 n}$:**
1. Divida a frequência $\Omega_0$ por $2\pi$: calcule a razão $\dfrac{\Omega_0}{2\pi}$.
2. Se o $\pi$ **não cancelar** (resultado irracional) $\implies$ **NÃO é periódico!**
3. Se o $\pi$ cancelar (resultado racional), simplifique até a **fração irredutível** $\dfrac{m}{N_0}$ ($\text{MDC}(m, N_0) = 1$) $\implies$ **É periódico**, e o período fundamental é exatamente o **denominador $N_0$**!

*(E para trens de impulsos como $x[n] = \sum_{k=-\infty}^{\infty} \{\delta[n - P k] + c\,\delta[n - d - P k]\}$: troque $n \to n + P$, faça a mudança de índice $m = k - 1$ para provar algebricamente que $x[n + P] = x[n]$, e liste um bloco de $P$ amostras $n = 0, 1, \dots, P - 1$ para confirmar que não há repetição num divisor menor de $P$!)*

> [!example] Exemplo Resolvido 1.6 — 4 Casos de Periodicidade (Contínuo e Discreto)
> 1. **Contínuo (soma):** $x(t) = 3\cos(10\pi t) + 5\sin(15\pi t)$.
>    - $\omega_1 = 10\pi$, $\omega_2 = 15\pi \implies \omega_0 = \text{MDC}(10\pi, 15\pi) = 5\pi\text{ rad/s}$.
>    - Período fundamental: $T_0 = \dfrac{2\pi}{5\pi} = \mathbf{0{,}4\text{ s}}$. *(Conferência: $T_1 = 0{,}2\text{ s}$ e $T_2 = \frac{2}{15}\text{ s}$; em $0{,}4\text{ s}$ cabem $2$ ciclos do $1^\circ$ e $3$ ciclos do $2^\circ$!)*
> 2. **Discreto (periódico com pegadinha de metade do período):** $x_a[n] = \cos\!\left(\dfrac{5\pi}{6}n\right)$.
>    - $\dfrac{\Omega_0}{2\pi} = \dfrac{5\pi/6}{2\pi} = \dfrac{5}{12}$ (fração irredutível, pois $\text{MDC}(5, 12) = 1$) $\implies$ **periódico**, **$N_0 = 12$** *(Cuidado: $N = 6$ dá $\cos(5\pi) = -1 \ne \cos(0) = +1$!)*
> 3. **Discreto (aperiódico):** $x_b[n] = \cos(5n)$.
>    - $\dfrac{5}{2\pi}$ é **irracional** $\implies$ **NÃO é periódico!**
> 4. **Discreto (trem de impulsos):** $x_c[n] = \displaystyle\sum_{k=-\infty}^{\infty} \big\{\delta[n - 5k] - \delta[n - 2 - 5k]\big\}$.
>    - Trocando $n \to n + 5$: $n + 5 - 5k = n - 5(k - 1)$. Com $m = k - 1$, $x_c[n + 5] = x_c[n]$.
>    - Bloco de $n = 0,1,2,3,4$: $\{+1, 0, -1, 0, 0\}$ (não repete antes de $5$) $\implies$ **periódico**, **$N_0 = 5$**.

---

## 1.7 As 5 Propriedades Fundamentais de Sistemas

Classificar um sistema dado por uma equação entrada-saída (como $y(t) = t\,x(t)$, $y(t) = x(2t)$, $y(t) = x(t - 2) + 3$ ou $y[n] = \sum_{k=-\infty}^{n} x[k]$) é **questão garantida** de Unidade 1. Entenda o algoritmo exato de cada uma das 5 propriedades:

### 1. Memória (Sem Memória vs. Com Memória)
- **Definição:** um sistema é **sem memória (estático)** se a saída no instante atual ($t$ ou $n$) depender **exclusivamente** da entrada **nesse mesmo instante** ($t$ ou $n$). Se depender de qualquer instante passado ($t - 1$, $\sum_{k \le n}$) ou futuro ($t + 1$, $2t$), é **com memória (dinâmico)**.
- **Atenção:** $y(t) = t\cdot x(t)$ é **SEM memória**! O $t$ na frente é apenas um ganho que varia com o relógio, mas para saber $y(5)$ você só precisa de $x(5)$ — não precisa lembrar de nenhum outro instante! Já $y(t) = x(2t)$ é **COM memória**, pois para saber $y(5)$ você precisa de $x(10)$ ($10 \ne 5$).

### 2. Causalidade (Causal vs. Não Causal)
- **Definição:** um sistema é **causal** se a saída em qualquer instante $t$ (ou $n$) depender apenas do **presente e do passado** ($\le t$ ou $\le n$), **nunca do futuro** ($> t$ ou $> n$). Todo sistema físico em tempo real precisa ser causal (não pode adivinhar o futuro!).
- **Regra útil:** todo sistema **sem memória** é automaticamente **causal**!
- **Como provar que é NÃO causal:** basta exibir **um único instante** em que a saída precisa do futuro! Ex.: em $y(t) = x(2t)$, para $t = 1$ temos $y(1) = x(2)$ ($2 > 1$ $\to$ futuro $\implies$ **não causal**!).

### 3. Linearidade (Linear vs. Não Linear)
- **Definição (Princípio da Superposição):** se $x_1 \to y_1$ e $x_2 \to y_2$, então para quaisquer constantes $a, b$:
  $$x_3 = a x_1 + b x_2 \quad\Longrightarrow\quad y_3 = a y_1 + b y_2$$
- **Teste relâmpago nº 1 (Entrada Nula $\implies$ Saída Nula!):** em **TODO** sistema linear, se você colocar $x(t) \equiv 0$, a saída **TEM QUE SER** $y(t) \equiv 0$ (basta tomar $a = b = 0$ na superposição!).
  - **Exemplo matador (armadilha de prova!):** considere $y(t) = x(t - 2) + 3$. Parece uma "reta" $y = x + 3$, então muita gente acha que é linear — **NÃO É!** (É um sistema *afim*, não linear!) Teste $x(t) \equiv 0$: dá $y(t) = 0 + 3 = 3 \ne 0$! Falhou na entrada nula $\implies$ **NÃO LINEAR!**
- **O que QUEBRA linearidade:** constantes somadas ($+3$), potências ($x^2(t)$), módulo ($\lvert x(t)\rvert$), funções não lineares aplicadas a $x$ ($\cos(x(t))$, $e^{x(t)}$).
- **O que MANTÉM linearidade:** multiplicar $x$ por função do tempo ($t\cdot x(t)$, $\cos(t)\cdot x(t)$), atrasar ou escalar o tempo ($x(2t)$, $x(t-5)$), derivar, integrar, somar versões deslocadas de $x$.

### 4. Invariância no Tempo (Invariante vs. Variante no Tempo)
- **Intuição:** um sistema é invariante no tempo se o comportamento dele hoje for idêntico ao comportamento dele amanhã — se você atrasar a entrada em $t_0$ segundos, a saída simplesmente atrasa exatamente os mesmos $t_0$ segundos, sem mudar de forma nem de amplitude.
- **O Teste de 2 Linhas (infalível — NUNCA confunda o $t$ do coeficiente com o $t$ de $x$!):**
  - **Linha 1 ($y_1(t)$ — resposta à entrada atrasada $x_1(t) = x(t - t_0)$):** na fórmula do sistema, substitua a **função** $x(\text{arg})$ por $x(\text{arg} - t_0)$. (O que está fora de $x(\cdot)$ **NÃO muda**!)
  - **Linha 2 ($y(t - t_0)$ — saída original atrasada):** pegue a expressão pronta de $y(t)$ e troque **TODO $t$ que aparecer** (dentro e fora de $x$) por $(t - t_0)$.
  - **Compare:** se Linha 1 $=$ Linha 2 para todo $t$ e $t_0$ $\implies$ **Invariante no Tempo**. Se forem diferentes $\implies$ **Variante no Tempo**!
- **Veja funcionando em dois exemplos:**
  - $y(t) = t\,x(t)$: Linha 1 dá $t\,x(t - t_0)$; Linha 2 dá $(t - t_0)\,x(t - t_0)$ $\implies$ diferentes $\implies$ **Variante no Tempo!**
  - $y(t) = x(2t)$: Linha 1 dá $x_1(2t) = x(2t - t_0)$; Linha 2 dá $x(2(t - t_0)) = x(2t - 2t_0)$ $\implies$ diferentes $\implies$ **Variante no Tempo!**
  - $y(t) = x(t - 2) + 3$: Linha 1 dá $x_1(t - 2) + 3 = x(t - 2 - t_0) + 3$; Linha 2 dá $x((t - t_0) - 2) + 3 = x(t - t_0 - 2) + 3$ $\implies$ idênticos $\implies$ **Invariante no Tempo!**

### 5. Estabilidade BIBO (*Bounded-Input, Bounded-Output*)
- **Definição:** se TODA entrada limitada ($\lvert x(t)\rvert \le M < \infty$ para todo $t$) produzir obrigatoriamente uma saída limitada ($\lvert y(t)\rvert \le M_y < \infty$ para todo $t$), o sistema é **estável BIBO**.
- **Como provar que é ESTÁVEL:** suponha $\lvert x(t)\rvert \le M$ e ache um teto finito $M_y$ para $\lvert y(t)\rvert$ (ex.: em $y(t) = x(t - 2) + 3$, $\lvert y(t)\rvert \le \lvert x(t - 2)\rvert + 3 \le M + 3 < \infty \implies$ **estável**!).
- **Como provar que é INSTÁVEL:** basta **um único contraexemplo** de entrada limitada (quase sempre **$x(t) = 1$** ou **$x[n] = u[n]$**) cuja saída vá para $\infty$! Ex.: em $y(t) = t\,x(t)$, jogue $x(t) = 1$ (limitada por $M = 1$) $\to y(t) = t \to \infty$ $\implies$ **instável!**

### Quadro Comparativo dos 5 Sistemas Clássicos de Prova (Domine Todos!)

| Sistema | Memória | Causal? | Linear? | Invariante no Tempo? | Estável BIBO? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $y(t) = t\cdot x(t)$ | Sem memória | **SIM** | **SIM** | **NÃO** ($t\,x(t-t_0) \ne (t-t_0)x(t-t_0)$) | **NÃO** ($x(t)=1 \to y(t)=t \to \infty$) |
| $y(t) = x(3t)$ | Com memória | **NÃO** ($y(1)=x(3)$) | **SIM** | **NÃO** ($x(3t-t_0) \ne x(3t-3t_0)$) | **SIM** ($\lvert x(3t)\rvert \le M$) |
| $y(t) = x(t - 2) + 3$ | Com memória | **SIM** ($t-2 \le t$) | **NÃO** ($x=0 \to y=3 \ne 0$) | **SIM** | **SIM** ($\lvert y\rvert \le M + 3$) |
| $y[n] = \sum_{k=-\infty}^{n} x[k]$ | Com memória | **SIM** ($k \le n$) | **SIM** | **SIM** (SLIT, $h[n]=u[n]$) | **NÃO** ($x[n]=u[n] \to n+1 \to \infty$) |
| $y(t) = x^2(t)$ | Sem memória | **SIM** | **NÃO** ($(a x)^2 = a^2 x^2 \ne a x^2$) | **SIM** | **SIM** ($\lvert y\rvert \le M^2$) |

---

# PARTE 2 — UNIDADE 2: Sistemas LIT (SLITs) no Domínio do Tempo

A Unidade 2 foca na família mais importante da Engenharia: os **Sistemas Lineares e Invariantes no Tempo (SLITs / LTI)**. O "superpoder" de um SLIT é que **uma única função** — sua **resposta ao impulso $h[n]$ ou $h(t)$** — determina completamente a saída para **qualquer** entrada do universo!

---

## 2.1 O que é um SLIT e Por que a Convolução Existe

### A intuição por trás da soma/integral de convolução
Qualquer sinal discreto $x[n]$ pode ser escrito como uma soma de impulsos deslocados, cada um multiplicado pela altura da amostra naquele instante:
$$x[n] = \sum_{k=-\infty}^{+\infty} x[k]\,\delta[n - k]$$
Agora passe esse sinal por um sistema **Linear e Invariante no Tempo (SLIT)** cuja resposta ao impulso na origem $\delta[n]$ chamamos de **$h[n]$**:
1. Por **Invariância no Tempo**, se $\delta[n] \longrightarrow h[n]$, então o impulso atrasado $\delta[n - k]$ obrigatoriamente gera a resposta atrasada **$h[n - k]$**!
2. Por **Linearidade (Superposição)**, a saída para a soma ponderada de impulsos é simplesmente a soma ponderada das respostas atrasadas:
   $$y[n] = x[n] \ast h[n] = \sum_{k=-\infty}^{+\infty} x[k]\,h[n - k]$$
No tempo contínuo, o mesmo raciocínio trocando a soma por integral produz a **integral de convolução**:
$$y(t) = x(t) \ast h(t) = \int_{-\infty}^{+\infty} x(\tau)\,h(t - \tau)\,d\tau$$

> [!example] Exemplo Resolvido 2.1 — Testando se um Sistema é LIT pelas Respostas a Impulsos (Estilo Oppenheim 2.7)
> **Problema:** Um sistema **linear** $S$ produz $y_1[n] = \left(\frac{1}{3}\right)^n u[n - 1]$ quando a entrada é $\delta[n - 1]$, e produz $y_2[n] = \left(\frac{1}{3}\right)^n u[n - 2]$ quando a entrada é $\delta[n - 2]$. O sistema $S$ é LIT?
>
> **Raciocínio:** Se $S$ fosse **invariante no tempo**, ao atrasar a entrada de $\delta[n - 1]$ para $\delta[n - 2]$ (atraso de $1$ amostra), a saída $y_2[n]$ teria que ser exatamente $y_1[n - 1]$:
> $$y_1[n - 1] = \left(\frac{1}{3}\right)^{n - 1} u[n - 2]$$
> Compare com o $y_2[n]$ dado pelo enunciado: $\left(\frac{1}{3}\right)^{n} u[n - 2] \ne \left(\frac{1}{3}\right)^{n - 1} u[n - 2]$! (O expoente da base $\frac{1}{3}$ não acompanhou o atraso!)
> **Conclusão:** O sistema é linear (dado), mas **NÃO é invariante no tempo** — portanto **NÃO é LIT**!
>
> **E se o sistema FOSSE LIT** com resposta ao impulso $h[n] = \left(\frac{1}{3}\right)^n u[n]$ e aplicássemos $x[n] = 5\delta[n] - 2\delta[n - 1]$?
> Pela superposição de impulsos, nem precisa fazer soma de convolução:
> $$y[n] = 5\,h[n] - 2\,h[n - 1] = 5\left(\frac{1}{3}\right)^n u[n] - 2\left(\frac{1}{3}\right)^{n-1} u[n - 1]$$

---

## 2.2 Memória, Causalidade e Estabilidade BIBO Direto de $h$

Quando você já sabe que o sistema é **SLIT**, você **não** precisa testar entradas genéricas — todas as propriedades podem ser lidas diretamente na resposta ao impulso $h[n]$ ou $h(t)$:

1. **Sem Memória:** $h[n] = 0$ para todo $n \ne 0$ (ou seja, $h[n] = c\,\delta[n]$) / $h(t) = c\,\delta(t)$. Se $h$ tiver qualquer valor fora da origem, o sistema tem **memória**.
2. **Causalidade:** o sistema não pode responder antes de o impulso $\delta$ chegar em $0$, logo:
   $$h[n] = 0 \text{ para todo } n < 0 \qquad \text{(discreto)} \qquad\qquad h(t) = 0 \text{ para todo } t < 0 \qquad \text{(contínuo)}$$
   - **PEGADINHA FATAL (caiu na 2ª Prova Q3!):** se $h(t)$ só existe para $t \le 0$ (ou $t \le -1$), dizemos que ele é **anticausal** — e anticausal significa **NÃO CAUSAL**! Para ser causal, $h(t)$ tem que ser **zero à esquerda de $0$** (para todo $t < 0$)!
   - **Outra pegadinha:** $h(t) = e^{-2t}u(t + 1)$ vale não zero em $-1 \le t < 0$ (tem um pedaço antes do zero!), logo também é **NÃO CAUSAL**! Já $h(t) = e^{-2t}u(t - 2)$ só existe para $t \ge 2$ (zero para todo $t < 0$), logo **É CAUSAL**!
3. **Estabilidade BIBO:** a soma (ou integral) do **módulo** de $h$ tem que ser finita (absolutamente somável / absolutamente integrável):
   $$\sum_{n=-\infty}^{+\infty} \lvert h[n]\rvert < \infty \qquad \text{(discreto)} \qquad\qquad \int_{-\infty}^{+\infty} \lvert h(t)\rvert\,dt < \infty \qquad \text{(contínuo)}$$

### A Maior Pegadinha da Unidade 2: Exponenciais à Esquerda!
Muita gente olha $h[n] = 4^n u[-n - 1]$ ou $h(t) = e^{3t}u(-2 - t)$, vê a base $4 > 1$ ou o expoente positivo $+3t$, e marca "INSTÁVEL" no susto. **ERRADO!**
Quando o degrau está invertido ($u[-n - 1]$ ou $u(-2 - t)$), o tempo $n$ ou $t$ está indo para **$-\infty$** (números cada vez mais negativos!). E um número maior que $1$ elevado a um expoente **negativo** enorme fica **minúsculo** ($4^{-100} \approx 0$, $e^{3(-100)} = e^{-300} \approx 0$)! Portanto, **exponencial "crescente" restrita à esquerda CONVERGE e é ESTÁVEL BIBO!**

> [!example] Exemplo Resolvido 2.2 — Testando 3 Respostas ao Impulso (Discreto + Contínuo)
> 1. **$h_1[n] = 4^n\,u[-n - 1]$:**
>    - **Suporte:** $-n - 1 \ge 0 \iff \mathbf{n \le -1}$. Existe para $n < 0 \implies$ **NÃO causal**.
>    - **Estabilidade BIBO:** faça a troca $m = -n$. Quando $n = -1, -2, -3, \dots$, temos $m = 1, 2, 3, \dots$, e $4^n = 4^{-m} = (1/4)^m$:
>      $$\sum_{n=-\infty}^{-1} 4^n = \sum_{m=1}^{+\infty} \left(\frac{1}{4}\right)^m = \frac{\text{1º termo}}{1 - \text{razão}} = \frac{1/4}{1 - 1/4} = \frac{1/4}{3/4} = \mathbf{\frac{1}{3}} < \infty \implies \textbf{ESTÁVEL BIBO!}$$
>      *(Atenção: o termo $n = 0$ **NÃO** entra porque $u[-0 - 1] = u[-1] = 0$! Por isso o primeiro termo da PG é $m = 1$, não $m = 0$!)*
>
> 2. **$h_2(t) = e^{3t}\,u(-2 - t)$:**
>    - **Suporte:** $-2 - t \ge 0 \iff \mathbf{t \le -2}$. Existe para $t < 0 \implies$ **NÃO causal**.
>    - **Estabilidade BIBO:**
>      $$\int_{-\infty}^{-2} e^{3t}\,dt = \left[\frac{e^{3t}}{3}\right]_{-\infty}^{-2} = \frac{e^{3(-2)} - e^{-\infty}}{3} = \frac{e^{-6} - 0}{3} = \mathbf{\frac{e^{-6}}{3}} < \infty \implies \textbf{ESTÁVEL BIBO!}$$
>
> 3. **$h_3(t) = e^{3t}\,u(t - 2)$:**
>    - **Suporte:** $t - 2 \ge 0 \iff \mathbf{t \ge 2}$. É zero para todo $t < 0 \implies$ **CAUSAL**.
>    - **Estabilidade BIBO:** aqui $t$ vai para $+\infty$, logo $\int_{2}^{+\infty} e^{3t}\,dt = \left[\frac{e^{3t}}{3}\right]_{2}^{+\infty} = \infty \implies$ **INSTÁVEL BIBO!**

---

## 2.3 Convolução em Tempo Discreto (PG Geral e os 3 Modelos de Prova)

Na prova de Sinais e Sistemas, calcular $y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k]$ se resume a **duas etapas**:
1. Descobrir quais valores de $k$ tornam o produto $x[k]h[n - k]$ diferente de zero (lendo os degraus ou intervalos!).
2. Somar a **Progressão Geométrica (PG)** resultante sem errar o primeiro termo nem a quantidade de termos!

### A Ferramenta Obrigatória: As 3 Fórmulas de PG que Resolvem TUDO
1. **PG Finita de $k = a$ até $k = b$ ($a \le b$):**
   Quantos termos existem de $a$ até $b$ (incluindo os dois extremos)? **$M = b - a + 1$**! *(Teste rápido: de $k = 2$ até $k = 5$ há $2, 3, 4, 5 \implies 4$ termos $= 5 - 2 + 1$!)*
   $$\sum_{k=a}^{b} r^k = r^a\cdot\frac{1 - r^{M}}{1 - r} = \frac{r^{b+1} - r^a}{r - 1}, \qquad \text{com } M = b - a + 1 \text{ e } r \ne 1$$
   *(As duas formas são **algebricamente idênticas**! A 1ª é melhor para $\lvert r\rvert < 1$; a 2ª é melhor para $r > 1$ para evitar sinais negativos em cima e embaixo!)*
2. **PG Infinita à Direita ($\lvert r\rvert < 1$):**
   $$\sum_{k=a}^{+\infty} r^k = \frac{r^a}{1 - r} \qquad \left(\text{sempre } \frac{\text{primeiro termo}}{1 - \text{razão}}!\right)$$
3. **PG Infinita à Esquerda ($r > 1$, indo de $-\infty$ até $b$):**
   Como $k \to -\infty$, os termos $r^k$ vão encolhendo por um fator $1/r$ para a esquerda! Basta chamar o maior termo ($r^b$) de primeiro termo e usar a razão de decaimento $1/r$:
   $$\sum_{k=-\infty}^{b} r^k = r^b + r^{b-1} + r^{b-2} + \dots = \frac{r^b}{1 - 1/r} = \frac{r^{b+1}}{r - 1} \qquad (\text{válida para } \lvert r\rvert > 1!)$$
   *(Verifique com $r = 2, b = 0$: $1 + \frac{1}{2} + \frac{1}{4} + \dots = \frac{1}{1 - 1/2} = 2 = \frac{2^1}{2 - 1}$!)*

> [!example] Exemplo Resolvido 2.3 — Modelo 1: Exponencial à Direita $\times$ Degrau Deslocado (Estilo Prova 2 Q1)
> **Problema:** $x[n] = (1/3)^n u[n - 2]$ e $h[n] = u[n + 3]$. Calcule $y[n] = x[n] \ast h[n]$.
> 1. **Montar a soma:** $y[n] = \sum_{k=-\infty}^{+\infty} (1/3)^k\,u[k - 2]\,u[n - k + 3]$.
> 2. **Ler as duas desigualdades dos degraus para isolar $k$:**
>    - Do $u[k - 2]$: $k - 2 \ge 0 \implies \mathbf{k \ge 2}$ *(limite inferior $a = 2$)*.
>    - Do $u[n - k + 3]$: $n - k + 3 \ge 0 \implies \mathbf{k \le n + 3}$ *(limite superior $b = n + 3$)*.
> 3. **Achar o suporte de $n$:** a soma só tem termos se o limite inferior for $\le$ limite superior:
>    $$2 \le n + 3 \iff \mathbf{n \ge -1} \implies \text{degrau externo } \mathbf{u[n + 1]}$$
> 4. **Aplicar a PG finita** ($a = 2$, $b = n + 3$, $M = (n + 3) - 2 + 1 = \mathbf{n + 2}$, $r = 1/3$):
>    $$y[n] = \left(\frac{1}{3}\right)^2\cdot\frac{1 - (1/3)^{n+2}}{1 - 1/3}\,u[n + 1] = \frac{1}{9}\cdot\frac{3}{2}\left(1 - \left(\frac{1}{3}\right)^{n+2}\right)u[n + 1] = \mathbf{\frac{1}{6}\left(1 - \left(\frac{1}{3}\right)^{n+2}\right)u[n + 1]}$$
> 5. **Conferência relâmpago no 1º ponto ($n = -1$):** só existe $k = 2$, logo $y[-1] = x[2]h[-3] = (1/3)^2\cdot 1 = \frac{1}{9}$. Na nossa fórmula: $\frac{1}{6}(1 - \frac{1}{3}) = \frac{1}{6}\cdot\frac{2}{3} = \frac{1}{9}$! **100% verificado!**

> [!warning] ARMADILHA Nº 1 DE CONVOLUÇÃO DISCRETA — Não confunda o eixo $k$ com o eixo $n$ no degrau final!
> Um erro super comum é pensar: *"a sobreposição só começa em $k = 2$, então o degrau no final deve ser $u[n - 2]$"*. **CUIDADO — isso só valeria se $h[n]$ começasse em $0$!**
> - O degrau no final de $y[n]$ realmente indica onde começa a sobreposição — **mas no eixo de $n$, NÃO no eixo de $k$!**
> - No Exemplo 2.3 acima, $x[k]$ está parado começando em **$k = 2$**, mas a janela deslizante $h[n - k] = u[n - k + 3]$ tem a ponta direita em **$k = n + 3$** (ou seja, $3$ passos **à frente** de $n$!).
>   - Em $n = -2$: a ponta direita vai só até $k = -2 + 3 = 1$ (ainda não alcançou $k = 2 \implies y[-2] = 0$).
>   - Em **$n = -1$**: a ponta direita chega em $k = -1 + 3 = 2$ (**ENCOSTOU EM $k = 2$!** $\implies y[-1] = x[2]h[-3] = \frac{1}{9} \ne 0$!).
> - Portanto, o primeiro ponto de sobreposição ocorre em $k = 2$, mas isso já acontece quando **$n = -1$** $\implies$ o degrau final **tem** que ligar em $n \ge -1$, ou seja, **$u[n + 1]$**!
>
> **Atalho infalível — Regra da Soma dos Inícios (confira o degrau final em 3 segundos!):**
> Se $x[n]$ começa em $n_1$ (fator $u[n - n_1]$) e $h[n]$ começa em $n_2$ (fator $u[n - n_2]$), então a convolução $y[n] = x[n] \ast h[n]$ começa **SEMPRE** em **$n_{\text{ini}} = n_1 + n_2$**, gerando o degrau **$u[n - (n_1 + n_2)]$**!
> - No Exemplo 2.3: $u[n - 2]$ começa em $n_1 = +2$; $u[n + 3]$ começa em $n_2 = -3$ $\implies n_{\text{ini}} = 2 + (-3) = \mathbf{-1} \implies \mathbf{u[n + 1]}$!
> - Na 2ª Prova Q1 ($u[n - 4] \ast u[n + 2]$): $n_1 = +4$, $n_2 = -2 \implies n_{\text{ini}} = 4 + (-2) = \mathbf{+2} \implies \mathbf{u[n - 2]}$!
> *(A mesma regra vale no tempo contínuo: $u(t - 1) \ast u(t + 2) \implies 1 + (-2) = -1 \implies u(t + 1)$!)*

> [!example] Exemplo Resolvido 2.4 — Modelo 2: Dois Sinais Finitos (Estilo Prova 2 Q2)
> **Problema:** $x[n] = 1$ em $0 \le n \le 3$ ($0$ fora) e $h[n] = a^n$ em $0 \le n \le 3$ ($0$ fora), com $a > 1$. Calcule $y[n]$.
> 1. **Escolha estratégica (Comutatividade):** deixe $h[k] = a^k$ ($0 \le k \le 3$) **parado** e deslize o pulso $x[n - k]$ ($0 \le n - k \le 3 \iff n - 3 \le k \le n$).
> 2. **Suporte total:** soma dos extremos dos suportes $\implies$ de $0 + 0 = 0$ até $3 + 3 = \mathbf{6}$ ($y[n] = 0$ para $n < 0$ ou $n > 6$).
> 3. **Interseção dos dois intervalos $[0, 3]$ e $[n - 3, n]$:**
>    - **Entrada ($0 \le n \le 3$):** a janela vai entrando pela esquerda $\implies k$ vai de $0$ até $n$:
>      $$y[n] = \sum_{k=0}^{n} a^k = \frac{a^{n+1} - 1}{a - 1}$$
>    - **Saída ($3 < n \le 6$):** a janela vai saindo pela direita $\implies k$ vai de $n - 3$ até $3$:
>      $$y[n] = \sum_{k=n-3}^{3} a^k = \frac{a^{3+1} - a^{n-3}}{a - 1} = \frac{a^4 - a^{n-3}}{a - 1}$$
> 4. **Teste das Bordas (elimina erradas em 5 segundos!):**
>    - Em $n = 0$: $y[0] = x[0]h[0] = 1$. Fórmula: $\frac{a^1 - 1}{a - 1} = 1$!
>    - Em $n = 6$: $y[6] = x[3]h[3] = a^3$. Fórmula: $\frac{a^4 - a^3}{a - 1} = \frac{a^3(a - 1)}{a - 1} = a^3$!

> [!example] Exemplo Resolvido 2.5 — Modelo 3: Exponencial Lateral Esquerda $\times$ Degrau (Estilo Lista 2 / Oppenheim 2.6)
> **Problema:** $x[n] = 3^n\,u[-n]$ e $h[n] = u[n - 2]$. Calcule $y[n] = x[n] \ast h[n]$ para todos os valores de $n$.
> 1. **Ler as duas desigualdades dos degraus em $y[n] = \sum_k 3^k\,u[-k]\,u[n - k - 2]$:**
>    - Do $u[-k]$: $-k \ge 0 \implies \mathbf{k \le 0}$.
>    - Do $u[n - k - 2]$: $n - k - 2 \ge 0 \implies \mathbf{k \le n - 2}$.
> 2. **Notar o segredo:** os DOIS degraus impõem **limites SUPERIORES** para $k$! Logo $k$ vai sempre de **$-\infty$** até o **MENOR** entre $0$ e $n - 2$ ($\min(0, n - 2)$)! Isso divide $n$ em **2 regiões**:
>    - **Região 1 ($n - 2 \le 0 \iff n \le 2$):** o teto mais apertado é $b = n - 2$. Usando a PG infinita à esquerda ($r = 3 > 1$):
>      $$y[n] = \sum_{k=-\infty}^{n-2} 3^k = \frac{3^{(n-2)+1}}{3 - 1} = \mathbf{\frac{3^{n-1}}{2}}$$
>    - **Região 2 ($n - 2 > 0 \iff n > 2$):** o teto mais apertado é $b = 0$ (toda a exponencial já está dentro do degrau!):
>      $$y[n] = \sum_{k=-\infty}^{0} 3^k = \frac{3^{0+1}}{3 - 1} = \mathbf{\frac{3}{2}} \quad (\text{constante!})$$
> 3. **Conferência na fronteira $n = 2$:** na Região 1, $\frac{3^{2-1}}{2} = \frac{3}{2}$, que bate exatamente com a Região 2!

---

## 2.4 Convolução em Tempo Contínuo (Método e os 4 Modelos de Prova)

Na integral $y(t) = \int_{-\infty}^{+\infty} x(\tau)\,h(t - \tau)\,d\tau$, a variável de integração é **$\tau$** (e o instante **$t$** funciona como um **parâmetro fixo**, como se fosse uma constante numérica enquanto você integra em $\tau$!).

### As 4 Regras de Ouro da Convolução Contínua
1. **Regra do Suporte:** se $x(t)$ só existe em $[a_1, b_1]$ e $h(t)$ só existe em $[a_2, b_2]$, então $y(t)$ só pode existir em **$[a_1 + a_2,\; b_1 + b_2]$**!
2. **Comutatividade Estratégica:** como $x \ast h = h \ast x$, deixe sempre a função mais complicada ($e^{-at}$ ou rampa) **parada em $\tau$** e deslize o pulso retangular ou degrau!
3. **Continuidade Obrigatória (Macete de Prova Fechada!):** a convolução de sinais limitados (sem impulsos $\delta$) é **SEMPRE uma função contínua**! Em toda fronteira entre dois trechos, o limite pela esquerda **tem que empatar** com o limite pela direita; e nas bordas do suporte finito, $y(t)$ **tem que zerar**!
4. **Convolução com Impulso Deslocado:** $x(t) \ast \delta(t - t_0) = x(t - t_0)$ *(o impulso deslocado apenas "copia e cola" o sinal $x$ deslocado em $t_0$!)*.

> [!example] Exemplo Resolvido 2.6 — Modelo 1: Pulso $\times$ Exponencial Causal
> **Problema:** $x(t) = 1$ em $0 < t < 3$ ($0$ fora) e $h(t) = e^{-2t}u(t)$. Calcule $y(t) = x(t) \ast h(t)$.
> 1. Condições em $\tau$: $0 < \tau < 3$ e $t - \tau \ge 0 \iff \tau \le t$.
> 2. **Os 3 trechos de $t$:**
>    - **$t \le 0$:** sem interseção $\implies y(t) = 0$.
>    - **$0 < t \le 3$:** $\tau$ vai de $0$ até $t$:
>      $$y(t) = \int_{0}^{t} e^{-2(t-\tau)}\,d\tau = e^{-2t}\left[\frac{e^{2\tau}}{2}\right]_{0}^{t} = \frac{e^{-2t}(e^{2t} - 1)}{2} = \mathbf{\frac{1 - e^{-2t}}{2}}$$
>    - **$t > 3$:** $\tau$ vai de $0$ até $3$ (pulso inteiro dentro da exponencial):
>      $$y(t) = \int_{0}^{3} e^{-2(t-\tau)}\,d\tau = e^{-2t}\left[\frac{e^{2\tau}}{2}\right]_{0}^{3} = \frac{e^{-2t}(e^{6} - 1)}{2} = \mathbf{\frac{e^{-2(t-3)} - e^{-2t}}{2}}$$
> 3. **Conferência:** em $t = 3$, ambos os trechos dão $\frac{1 - e^{-6}}{2}$ (contínuo!), e quando $t \to \infty$, $y(t) \to 0$!

> [!example] Exemplo Resolvido 2.7 — Modelo 2: Dois Pulsos de Larguras Diferentes (Trapézio!)
> **Problema:** $x(t) = 3$ em $0 < t < T$ e $h(t) = 1$ em $0 < t < 2T$ ($0$ fora).
> - Suporte total: $0$ até $T + 2T = \mathbf{3T}$.
> - **$0 < t \le T$ (subida linear):** integra de $0$ até $t \implies \int_{0}^{t} 3\,d\tau = \mathbf{3t}$.
> - **$T < t \le 2T$ (patamar constante):** o pulso menor está 100% dentro do maior $\implies \int_{0}^{T} 3\,d\tau = \mathbf{3T}$.
> - **$2T < t < 3T$ (descida linear):** a borda traseira $t - 2T$ atravessa $[0, T] \implies \int_{t-2T}^{T} 3\,d\tau = 3\big(T - (t - 2T)\big) = \mathbf{9T - 3t}$.
> - **Conferência de continuidade:** em $t = T$: $3T = 3T$; em $t = 2T$: $9T - 6T = 3T$; em $t = 3T$: $9T - 9T = 0$!

> [!example] Exemplo Resolvido 2.8 — Modelo 3: Duas Exponenciais Causais Distintas (Oppenheim 2.22a)
> **Problema:** $x(t) = e^{-2t}u(t)$ e $h(t) = e^{-5t}u(t)$. Calcule $y(t) = x(t) \ast h(t)$.
> 1. Condições: $\tau \ge 0$ e $t - \tau \ge 0 \iff 0 \le \tau \le t$ (logo só existe para $t \ge 0$, fator $u(t)$).
> 2. Integral (puxe $e^{-5t}$ para fora pois não depende de $\tau$, e junte as exponenciais em $\tau$: $e^{-2\tau}e^{+5\tau} = e^{+3\tau}$!):
>    $$y(t) = \int_{0}^{t} e^{-2\tau}\,e^{-5(t-\tau)}\,d\tau = e^{-5t}\int_{0}^{t} e^{3\tau}\,d\tau = e^{-5t}\left[\frac{e^{3\tau}}{3}\right]_{0}^{t} = \frac{e^{-5t}(e^{3t} - 1)}{3} = \mathbf{\frac{1}{3}\big(e^{-2t} - e^{-5t}\big)u(t)}$$
> *(Conferência: em $t = 0$, dá $\frac{1}{3}(1 - 1) = 0$ — contínua! E para $t > 0$, como $e^{-2t} > e^{-5t}$, $y(t) > 0$, como tem que ser pois $x$ e $h$ são positivas! Regra geral para $a \ne b$: $e^{-at}u(t) \ast e^{-bt}u(t) = \frac{1}{b - a}(e^{-at} - e^{-bt})u(t)$!)*

> [!example] Exemplo Resolvido 2.9 — Modelo 4: Exponencial $\times$ Degrau Deslocado (Gêmeo Contínuo da Prova 2 Q1)
> **Problema:** $x(t) = e^{-3t}u(t - 2)$ e $h(t) = u(t + 1)$. Calcule $y(t) = x(t) \ast h(t)$.
> 1. Condições dos degraus em $\tau$: $\tau - 2 \ge 0 \implies \mathbf{\tau \ge 2}$; e $t - \tau + 1 \ge 0 \implies \mathbf{\tau \le t + 1}$.
> 2. Suporte de $t$: exigir $2 \le t + 1 \iff \mathbf{t \ge 1}$ (degrau externo **$u(t - 1)$**!).
> 3. Integral de $\tau = 2$ até $t + 1$:
>    $$y(t) = \left(\int_{2}^{t+1} e^{-3\tau}\,d\tau\right)u(t - 1) = \left[-\frac{e^{-3\tau}}{3}\right]_{2}^{t+1} u(t - 1) = \mathbf{\frac{1}{3}\big(e^{-6} - e^{-3(t+1)}\big)u(t - 1)}$$
> *(Conferência na borda $t = 1$: $\frac{1}{3}(e^{-6} - e^{-6}) = 0$ — contínua! Para $t \to \infty$: tende à área total $\frac{e^{-6}}{3}$!)*

---

## 2.5 Propriedades da Convolução e Interconexões Série-Paralelo

A convolução obedece às mesmas propriedades algébricas da multiplicação comum:
- **Comutativa:** $x \ast h = h \ast x$
- **Associativa:** $(x \ast h_1) \ast h_2 = x \ast (h_1 \ast h_2)$
- **Distributiva:** $x \ast (h_1 + h_2) = (x \ast h_1) + (x \ast h_2)$
- **Elemento Neutro:** $x[n] \ast \delta[n] = x[n]$ e $x[n] \ast \delta[n - n_0] = x[n - n_0]$

### Como reduzir blocos de SLITs interconectados:
- **Sistemas em Paralelo** (mesma entrada entra nos dois e as saídas são somadas): **SOMA** as respostas ao impulso $\implies h_p = h_2 + h_3$.
- **Sistemas em Série / Cascata** (saída de $h_1$ entra em $h_2$): **CONVOLUI** as respostas ao impulso $\implies h_{\text{eq}} = h_1 \ast h_2$. *(A ordem em série de SLITs NÃO importa graças à comutatividade!)*
- **Identidade mágica do cancelamento:** o diferenciador $h_1[n] = \delta[n] - \delta[n - 1]$ é o sistema **inverso** do acumulador $h_2[n] = u[n]$, porque:
  $$\big(\delta[n] - \delta[n - 1]\big) \ast u[n] = u[n] - u[n - 1] = \mathbf{\delta[n]}$$

> [!example] Exemplo Resolvido 2.10 — Interconexão Série-Paralelo com Cancelamento de Instabilidade
> **Problema:** $h_1[n] = \delta[n] - \delta[n - 1]$ em **série** com o **paralelo** de $h_2[n] = u[n]$ e $h_3[n] = 2\delta[n - 1]$. Ache $h_{\text{eq}}[n]$ e classifique o sistema composto.
> 1. Paralelo: $h_p[n] = u[n] + 2\delta[n - 1]$.
> 2. Série (usando a propriedade distributiva!):
>    $$h_{\text{eq}}[n] = \big(\delta[n] - \delta[n - 1]\big) \ast \big(u[n] + 2\delta[n - 1]\big) = \underbrace{(u[n] - u[n - 1])}_{=\,\delta[n]} + \big(2\delta[n - 1] - 2\delta[n - 2]\big)$$
>    $$h_{\text{eq}}[n] = \mathbf{\delta[n] + 2\delta[n - 1] - 2\delta[n - 2]}$$
> 3. Classificação: embora $h_2[n] = u[n]$ sozinho fosse instável, o sistema equivalente só tem $3$ impulsos em $n = 0, 1, 2$ ($h_{\text{eq}}[n] = 0$ para $n < 0$ e $\sum\lvert h_{\text{eq}}\rvert = 1 + 2 + 2 = 5 < \infty$) $\implies$ **CAUSAL e ESTÁVEL BIBO**!

---

## 2.6 Diagramas em Blocos: Forma Direta I e Forma Direta II

Um SLIT causal de ordem finita pode ser descrito por uma **equação de diferenças** (no discreto) ou **equação diferencial** (no contínuo):
$$y[n] + a_1 y[n - 1] + \dots + a_N y[n - N] = b_0 x[n] + b_1 x[n - 1] + \dots + b_M x[n - M]$$
Primeiro, **isole $y[n]$** passando os termos $a_k y[n - k]$ para a direita com o **sinal trocado**:
$$y[n] = \underbrace{b_0 x[n] + b_1 x[n - 1] + \dots + b_M x[n - M]}_{\text{Parte direta / FIR (ordem } M\text{)}} \;\underbrace{- a_1 y[n - 1] - \dots - a_N y[n - N]}_{\text{Parte recursiva / IIR (ordem } N\text{)}}$$

Existem **duas arquiteturas clássicas** para montar esse sistema com somadores, multiplicadores e blocos de atraso ($z^{-1}$ no discreto, ou integradores $\int$ no contínuo):

| Característica | **Forma Direta I** | **Forma Direta II (Canônica)** |
| :--- | :--- | :--- |
| **Ideia estrutural** | Coloca a cadeia de atrasos de $x[n]$ (parte FIR, $M$ atrasos) **em série** com a cadeia de realimentação de $y[n]$ (parte IIR, $N$ atrasos). | Usa a **comutatividade dos SLITs** para trocar a ordem dos dois blocos (coloca a parte recursiva IIR *primeiro* e a parte FIR *depois*), fazendo as duas cadeias de atrasos compartilharem a **mesma** variável intermediária $w[n]$! |
| **Nº de blocos de memória (atrasadores / integradores)** | **$M + N$** (não é econômico!) | **$\max(M, N)$** (número **mínimo** possível $\to$ forma canônica!) |
| **Equações do nó central $w[n]$** | $v[n] = \sum_{k=0}^{M} b_k x[n - k]$ e $y[n] = v[n] - \sum_{k=1}^{N} a_k y[n - k]$ | **1º (recursiva em $w$):** $w[n] = x[n] - \sum_{k=1}^{N} a_k w[n - k]$<br>**2º (combinação direta):** $y[n] = \sum_{k=0}^{M} b_k w[n - k]$ |

> [!example] Exemplo Resolvido 2.11 — Forma Direta I vs. Forma Direta II (Estilo Lista 2 Q1.3)
> **Problema:** Considere $y[n] + 0{,}6\,y[n - 1] - 0{,}2\,y[n - 2] = 2x[n] + 5x[n - 1]$.
> 1. Isolando $y[n]$ (trocando sinais dos $y$ atrasados!):
>    $$y[n] = 2x[n] + 5x[n - 1] - 0{,}6\,y[n - 1] + 0{,}2\,y[n - 2]$$
> 2. Identificando as ordens: maior atraso em $x$ é **$M = 1$**; maior atraso em $y$ é **$N = 2$**.
> 3. **Forma Direta I:** precisa de $M + N = 1 + 2 = \mathbf{3}$ atrasadores.
> 4. **Forma Direta II (canônica):** precisa de apenas $\max(1, 2) = \mathbf{2}$ atrasadores, com equações da variável intermediária $w[n]$:
>    $$w[n] = x[n] - 0{,}6\,w[n - 1] + 0{,}2\,w[n - 2] \qquad\text{e}\qquad y[n] = 2w[n] + 5w[n - 1]$$
>    *(Atenção à pegadinha nas alternativas: na Forma Direta II, os coeficientes $-a_k$ realimentam **$w[n]$** na entrada, e os coeficientes $b_k$ multiplicam $w[n], w[n-1], \dots$ para formar **$y[n]$** na saída!)*

---

# PARTE 3 — UNIDADE 3: Domínio da Frequência (Séries, Transformadas e Resposta em Frequência)

Na Unidade 2, para achar a saída de um SLIT, precisávamos calcular a **convolução** (somas e integrais trabalhosas por intervalos). A grande revolução da Unidade 3 é trocar de óculos: **olhar o sinal no domínio da frequência**, onde a convolução complicada vira uma **simples multiplicação**!

---

## 3.1 Visão Geral do Domínio da Frequência e Autofunções de SLITs

### Por que exponenciais complexas $e^{j\omega t}$ e $e^{j\Omega n}$ são tão especiais?
Jogue a entrada $x(t) = e^{j\omega t}$ em qualquer SLIT contínuo com resposta ao impulso $h(t)$:
$$y(t) = \int_{-\infty}^{+\infty} h(\tau)\,e^{j\omega(t - \tau)}\,d\tau = e^{j\omega t}\underbrace{\int_{-\infty}^{+\infty} h(\tau)\,e^{-j\omega\tau}\,d\tau}_{=\,H(j\omega)} = \mathbf{H(j\omega)\,e^{j\omega t}}$$
Olha que absurdo de bonito: entra $e^{j\omega t}$, sai **a MESMA exponencial $e^{j\omega t}$** apenas multiplicada por um número complexo $H(j\omega)$ (chamado **Resposta em Frequência** do sistema)! Em álgebra linear, isso significa que $e^{j\omega t}$ (e $e^{j\Omega n}$ no discreto) são **autofunções** de **todo** SLIT!

Portanto, se você consegue quebrar **qualquer sinal** $x(t)$ ou $x[n]$ numa receita de exponenciais complexas (análise de Fourier), basta multiplicar cada frequência por $H(j\omega)$ ou $H(e^{j\Omega})$!

### Mapa das 4 Ferramentas de Fourier (Nunca mais troque as letras!)

| Tipo de Sinal | **Tempo Contínuo ($t \in \mathbb{R}$, freq. $\omega$ em rad/s)** | **Tempo Discreto ($n \in \mathbb{Z}$, freq. $\Omega$ em rad/amostra)** |
| :--- | :--- | :--- |
| **Periódico** (repete a cada $T_0$ ou $N$) | **CTFS — Série de Fourier Contínua**<br>$x(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$ ($\omega_0 = \frac{2\pi}{T_0}$)<br>$a_k = \frac{1}{T_0}\int_{T_0} x(t)e^{-jk\omega_0 t}\,dt$<br>*(Espectro discreto e aperiódico em $k$)* | **DTFS — Série de Fourier Discreta**<br>$x[n] = \sum_{k=\langle N\rangle} a_k e^{jk\Omega_0 n}$ ($\Omega_0 = \frac{2\pi}{N}$)<br>$a_k = \frac{1}{N}\sum_{n=\langle N\rangle} x[n]e^{-jk\Omega_0 n}$<br>*(Espectro discreto e periódico em $N$)* |
| **Aperiódico** (energia finita / $h(t)$ / $h[n]$) | **CTFT — Transformada de Fourier Contínua**<br>$X(j\omega) = \int_{-\infty}^{\infty} x(t)e^{-j\omega t}\,dt$<br>$x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(j\omega)e^{j\omega t}\,d\omega$<br>*(Espectro contínuo e aperiódico em $\omega$)* | **DTFT — Transformada de Fourier Discreta**<br>$X(e^{j\Omega}) = \sum_{n=-\infty}^{\infty} x[n]e^{-j\Omega n}$<br>$x[n] = \frac{1}{2\pi}\int_{2\pi} X(e^{j\Omega})e^{j\Omega n}\,d\Omega$<br>*(Espectro contínuo e **sempre periódico de período $2\pi$** em $\Omega$!)* |

> [!note] A relação entre $H$ e $X$
> A **Resposta em Frequência** $H(j\omega)$ ou $H(e^{j\Omega})$ **É literalmente a Transformada de Fourier** da resposta ao impulso $h(t)$ ou $h[n]$! Só muda a letra ($x \to h$, $X \to H$); as fórmulas e propriedades são 100% idênticas!

---

## 3.2 Números Complexos Essenciais para Fourier

Sem domínio sólido dessas 5 regrinhas de complexos, a Unidade 3 trava; dominando-as, ela fica mecânica:

1. **Forma Retangular vs. Polar:** todo número complexo $z = a + jb$ pode ser escrito como $z = r\,e^{j\theta}$, onde:
   - **Módulo (sempre $\ge 0$):** $r = \lvert z\rvert = \sqrt{a^2 + b^2}$.
   - **Fase (ângulo):** $\theta = \measuredangle z$ (cuidado com o quadrante no plano complexo — não use $\arctan(b/a)$ no piloto automático quando $a < 0$!).
2. **Rosa dos Ventos (os 4 eixos que aparecem em 90% das questões):**
   $$+A = A\,e^{j0} \qquad\quad +Aj = A\,e^{+j\pi/2} \qquad\quad -A = A\,e^{\pm j\pi} \qquad\quad -Aj = A\,e^{-j\pi/2}$$
   *(Para um número **real puro** $X$: se $X > 0$, fase $= 0$; se $X < 0$, fase $= \pm\pi\text{ rad}$!)*
3. **Inverso de $j$:** $\dfrac{1}{j} = -j$ *(multiplique em cima e embaixo por $j$: $\frac{j}{j^2} = \frac{j}{-1} = -j$!)*.
4. **Módulo Unitário da Exponencial Imaginária Pura:** para **qualquer** $\alpha \in \mathbb{R}$,
   $$\lvert e^{j\alpha}\rvert = \sqrt{\cos^2\alpha + \sin^2\alpha} = \mathbf{1} \qquad\text{SEMPRE!}$$
   Logo, multiplicar qualquer coeficiente ou transformada por $e^{-j\omega t_0}$ **NUNCA altera o módulo** — apenas subtrai $\omega t_0$ da fase!
5. **Fórmulas de Euler (nos dois sentidos):**
   $$\cos\theta = \frac{e^{j\theta} + e^{-j\theta}}{2} \qquad\qquad \sin\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j} = -\frac{j}{2}e^{j\theta} + \frac{j}{2}e^{-j\theta}$$
   E o **Macete da Metade do Expoente** (vital na DTFT e em integrais!):
   $$1 - e^{-j\theta} = e^{-j\theta/2}\big(e^{+j\theta/2} - e^{-j\theta/2}\big) = e^{-j\theta/2}\cdot 2j\sin(\theta/2)$$
   $$1 + e^{-j\theta} = e^{-j\theta/2}\big(e^{+j\theta/2} + e^{-j\theta/2}\big) = e^{-j\theta/2}\cdot 2\cos(\theta/2)$$
6. **Conjugado Complexo ($z^{\ast}$):** basta trocar o sinal de **todo $j$**! Se $z = a + jb = r\,e^{j\theta}$, então $z^{\ast} = a - jb = r\,e^{-j\theta}$ (mesmo módulo, fase invertida!).

---

## 3.3 Série de Fourier Contínua (CTFS): MDC+Euler, Integral e Parseval

Para achar os coeficientes $a_k$ de um sinal periódico contínuo $x(t)$, existem **dois caminhos** (e um teorema que liga os $a_k$ diretamente à potência média!):

### Caminho 1 — Soma finita de senos e cossenos (MDC + Euler, SEM integral!)
1. Ignore a constante DC (ela é automaticamente $a_0$!).
2. Coloque todas as frequências oscilatórias no mesmo denominador e calcule $\omega_0 = \dfrac{\text{MDC}(\text{numeradores})}{\text{denominador comum}}\pi$.
3. Abra cada $\cos$ e $\sin$ por Euler, simplifique $\frac{1}{j} = -j$, e leia quem multiplica cada $e^{jk\omega_0 t}$.

> [!example] Exemplo Resolvido 3.1 — MDC + Euler (Sem Integral)
> **Problema:** $x(t) = 5 + 4\cos\!\left(\frac{2\pi}{5}t\right) + 8\sin\!\left(\frac{3\pi}{5}t\right)$.
> 1. $\text{MDC}(2, 3) = 1 \implies \omega_0 = \dfrac{\pi}{5}\text{ rad/s}$ (logo $\frac{2\pi}{5} = 2\omega_0$ e $\frac{3\pi}{5} = 3\omega_0$).
> 2. Abrindo por Euler:
>    $$x(t) = 5 + 4\left(\frac{e^{j2\omega_0 t} + e^{-j2\omega_0 t}}{2}\right) + 8\left(\frac{e^{j3\omega_0 t} - e^{-j3\omega_0 t}}{2j}\right) = 5 + 2e^{j2\omega_0 t} + 2e^{-j2\omega_0 t} - 4j\,e^{j3\omega_0 t} + 4j\,e^{-j3\omega_0 t}$$
> 3. Leitura direta: $a_0 = 5$, $a_{\pm 2} = 2$, $a_3 = -4j$, $a_{-3} = +4j$ (demais $0$). *(Note $a_{-3} = a_3^{\ast}$ — conferência de sinal real!)*

### Caminho 2 — Sinal por partes (ex.: Onda Quadrada) $\to$ Integral de Análise Direta!
Quando o sinal é definido por trechos num período $T_0$, usamos a **equação de análise**:
$$a_0 = \frac{1}{T_0}\int_{T_0} x(t)\,dt \qquad\text{e (para } k \ne 0\text{):}\qquad a_k = \frac{1}{T_0}\int_{T_0} x(t)\,e^{-jk\omega_0 t}\,dt$$
*(Regra obrigatória: calcule $a_0$ **separadamente**! Porque na fórmula de $a_k$ o $k$ vai parar no denominador, gerando $0/0$ quando $k = 0$! E lembre: $e^{-j\pi k} = (-1)^k$ e $e^{-j2\pi k} = +1$ para todo inteiro $k$!)*

> [!example] Exemplo Resolvido 3.2 — Integral Direta de Onda Quadrada Bipolar (Estilo Oppenheim 3.4)
> **Problema:** Um sinal periódico de período $T_0 = 2\text{ s}$ vale $+3$ em $0 \le t < 1$ e $-3$ em $1 \le t < 2$. Ache $a_0$ e $a_k$.
> 1. $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{2} = \pi\text{ rad/s}$.
> 2. **Componente DC ($k = 0$):** área positiva $+3\cdot 1$ cancela área negativa $-3\cdot 1 \implies \mathbf{a_0 = 0}$.
> 3. **Para $k \ne 0$:** separamos a integral em $[0, 1]$ (onde $x = +3$) e $[1, 2]$ (onde $x = -3$):
>    $$a_k = \frac{1}{2}\left[\int_{0}^{1} 3\,e^{-jk\pi t}\,dt - \int_{1}^{2} 3\,e^{-jk\pi t}\,dt\right] = \frac{3}{2(-jk\pi)}\Big[\big(e^{-jk\pi} - e^{0}\big) - \big(e^{-j2k\pi} - e^{-jk\pi}\big)\Big]$$
>    Substituindo $e^0 = 1$, $e^{-j2k\pi} = 1$ e $e^{-jk\pi} = (-1)^k$:
>    $$a_k = \frac{3}{-2jk\pi}\Big[\big((-1)^k - 1\big) - \big(1 - (-1)^k\big)\Big] = \frac{3}{-2jk\pi}\cdot 2\big((-1)^k - 1\big) = \frac{3\big(1 - (-1)^k\big)}{jk\pi}$$
> 4. **Separar $k$ par vs. $k$ ímpar:**
>    - Se $k$ é **par** ($k = \pm 2, \pm 4, \dots$): $(-1)^k = +1 \implies 1 - 1 = 0 \implies \mathbf{a_k = 0}$!
>    - Se $k$ é **ímpar** ($k = \pm 1, \pm 3, \dots$): $(-1)^k = -1 \implies 1 - (-1) = 2 \implies a_k = \dfrac{6}{jk\pi} = \mathbf{-\dfrac{6j}{k\pi}}$!

### Relação de Parseval (A Ponte entre Fourier e Potência/RMS da Unidade 1!)
A potência média de um sinal periódico pode ser calculada no domínio do tempo **ou** somando os módulos quadrados de **TODOS** os seus coeficientes da Série de Fourier (incluindo $k = 0$, $k > 0$ e $k < 0$!):
$$\boxed{P_\infty = \frac{1}{T_0}\int_{T_0} \lvert x(t)\rvert^2\,dt = \sum_{k=-\infty}^{+\infty} \lvert a_k\rvert^2} \qquad\implies\qquad x_{\text{RMS}} = \sqrt{\sum_{k=-\infty}^{+\infty} \lvert a_k\rvert^2}$$

> [!example] Exemplo Resolvido 3.3 — Potência Média e RMS via Teorema de Parseval
> **Problema:** Um sinal periódico real tem apenas os coeficientes não nulos $a_0 = 3$, $a_1 = 2 + j$, $a_{-1} = 2 - j$ e $a_{\pm 2} = \pm 2j$. Calcule $P_\infty$ e $x_{\text{RMS}}$.
> 1. Módulos ao quadrado individuais *(atenção: $\lvert a + jb\rvert^2 = a^2 + b^2$, **não** $(a + jb)^2$!)*:
>    - $\lvert a_0\rvert^2 = 3^2 = 9$
>    - $\lvert a_1\rvert^2 = 2^2 + 1^2 = 5$, e $\lvert a_{-1}\rvert^2 = 2^2 + (-1)^2 = 5$
>    - $\lvert a_2\rvert^2 = 2^2 = 4$, e $\lvert a_{-2}\rvert^2 = (-2)^2 = 4$
> 2. Somando **todos** os termos (não esqueça os índices negativos $k = -1$ e $k = -2$!):
>    $$P_\infty = 9 + 5 + 5 + 4 + 4 = \mathbf{27} \implies x_{\text{RMS}} = \sqrt{27} = \mathbf{3\sqrt{3}}$$

---

## 3.4 Forma Compacta em Cossenos, Demonstração Real e $\tilde{x}(t-\tau)$ / $\tilde{x}(-t)$

### A Demonstração Clássica (Questão 4 da Lista 3 / 4,5 pts na Prova Antiga!)
**Por que todo sinal contínuo periódico REAL pode ser escrito como $a_0 + \sum_{k=1}^{\infty} A_k\cos(k\omega_0 t + \theta_k)$?**
Acompanhe os **6 passos exatos** (que caem em questões conceituais e de demonstração!):
1. Partimos da síntese exponencial: $x(t) = \sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$.
2. Como **$x(t)$ é REAL**, vale $x(t) = x^{\ast}(t)$. Tomando o conjugado da série: $x^{\ast}(t) = \sum_{k=-\infty}^{+\infty} a_k^{\ast} e^{-jk\omega_0 t}$.
3. Fazemos a troca de índice **$m = -k$** (os limites continuam de $-\infty$ até $+\infty$ pois a soma percorre os mesmos inteiros ao contrário) e renomeamos $m \to k$: $x^{\ast}(t) = \sum_{k=-\infty}^{+\infty} a_{-k}^{\ast} e^{+jk\omega_0 t}$. Igualando os coeficientes de $e^{jk\omega_0 t}$ em $x(t) = x^{\ast}(t)$, provamos a **simetria conjugada**:
   $$\boxed{a_{-k} = a_k^{\ast}} \qquad\text{e, para } k = 0:\quad a_0 = a_0^{\ast} \implies \mathbf{a_0 \in \mathbb{R}}$$
   *(ATENÇÃO — pegadinha nº 1 da 3ª Prova Q3: a simetria conjugada $a_{-k} = a_k^{\ast}$ depende **EXCLUSIVAMENTE** de $x(t)$ ser **REAL**! Ela **NÃO** precisa que $x(t)$ seja par! Se $x(t)$ for real E par, aí os $a_k$ são reais puros; se for apenas real, os $a_k$ podem ser complexos, mas $a_{-k} = a_k^{\ast}$ SEMPRE vale!)*
4. Separamos o termo $k = 0$ e juntamos cada par $(+k, -k)$ para $k \ge 1$:
   $$x(t) = a_0 + \sum_{k=1}^{+\infty} \Big(a_k e^{jk\omega_0 t} + a_k^{\ast} e^{-jk\omega_0 t}\Big)$$
5. Escrevemos $a_k = \lvert a_k\rvert e^{j\theta_k}$ e $a_k^{\ast} = \lvert a_k\rvert e^{-j\theta_k}$ (forma polar!) e somamos os expoentes:
   $$a_k e^{jk\omega_0 t} + a_k^{\ast} e^{-jk\omega_0 t} = \lvert a_k\rvert\Big(e^{+j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\Big)$$
6. Fechamos em cosseno por Euler ($e^{j\alpha} + e^{-j\alpha} = 2\cos\alpha$):
   $$\boxed{x(t) = a_0 + \sum_{k=1}^{+\infty} \underbrace{2\lvert a_k\rvert}_{A_k}\cos(k\omega_0 t + \theta_k), \qquad A_k = 2\lvert a_k\rvert \ge 0,\quad \theta_k = \measuredangle a_k}$$

> [!example] Exemplo Resolvido 3.4 — Converter Coeficientes $a_k$ em Soma de Cossenos (Estilo Oppenheim 3.1 / 3.21)
> **Problema:** Um sinal periódico real $x(t)$ de período $T_0 = 8$ tem apenas os coeficientes não nulos $a_0 = 2$, $a_1 = a_{-1}^{\ast} = 3j$ e $a_3 = a_{-3} = -4$. Escreva $x(t)$ na forma $A_0 + \sum_{k \ge 1} A_k\cos(\omega_k t + \phi_k)$.
> 1. $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{8} = \dfrac{\pi}{4}\text{ rad/s}$.
> 2. **Atenção ao $k = 0$:** $A_0 = a_0 = \mathbf{2}$ *(NÃO multiplica $a_0$ por $2$, pois $k = 0$ não tem par negativo!)*.
> 3. **Par $k = \pm 1$:** olhamos apenas o índice **positivo** $a_1 = +3j = 3\,e^{+j\pi/2}$ (módulo $3$, fase $+\frac{\pi}{2}$; o $a_{-1} = -3j$ já está embutido no fator $2$ do cosseno!):
>    $$A_1 = 2\cdot 3 = 6, \qquad \omega_1 = 1\cdot\frac{\pi}{4} = \frac{\pi}{4}, \qquad \phi_1 = +\frac{\pi}{2} \implies 6\cos\!\left(\frac{\pi}{4}t + \frac{\pi}{2}\right)$$
> 4. **Par $k = \pm 3$:** $a_3 = -4 = 4\,e^{j\pi}$ (módulo $4$, fase $\pi$ — ou escreva $-8\cos(\frac{3\pi}{4}t)$, pois $\cos(\alpha + \pi) = -\cos\alpha$!):
>    $$A_3 = 2\cdot 4 = 8, \qquad \omega_3 = 3\cdot\frac{\pi}{4} = \frac{3\pi}{4}, \qquad \phi_3 = \pi \implies 8\cos\!\left(\frac{3\pi}{4}t + \pi\right)$$
> 5. **Resultado:** $x(t) = 2 + 6\cos\!\left(\frac{\pi}{4}t + \frac{\pi}{2}\right) + 8\cos\!\left(\frac{3\pi}{4}t + \pi\right)$.

### O que acontece com a Série Compacta sob Atraso $\tilde{x}(t - \tau)$ e Reversão $\tilde{x}(-t)$? (Estilo Prova 3 Q3!)
Como o sinal transformado continua sendo **real**, a simetria conjugada **$b_{-k} = b_k^{\ast}$ continua 100% válida** nas duas operações! E como $\lvert e^{-jk\omega_0\tau}\rvert = 1$ e $\lvert a_k^{\ast}\rvert = \lvert a_k\rvert$, **nenhuma das duas operações altera $A_0$ nem as amplitudes $A_k$** — elas mexem **apenas nas fases**!

| Transformação | Novo Coeficiente $b_k$ | Como ficam $B_0, B_k, \phi_k$ | Conferência em 1 linha direto no cosseno! |
| :--- | :--- | :--- | :--- |
| **Atraso** $\tilde{y}(t) = \tilde{x}(t - \tau)$ | $b_k = a_k\,e^{-jk\omega_0\tau}$ | $B_0 = A_0$, $B_k = A_k$, **$\phi_k = \theta_k - k\omega_0\tau$** | $\cos\!\big(k\omega_0(t - \tau) + \theta_k\big) = \cos\!\big(k\omega_0 t + (\theta_k - k\omega_0\tau)\big)$ |
| **Reversão** $\tilde{y}(t) = \tilde{x}(-t)$ | $b_k = a_{-k} = a_k^{\ast}$ | $B_0 = A_0$, $B_k = A_k$, **$\phi_k = -\theta_k$** | $\cos\!\big(k\omega_0(-t) + \theta_k\big) = \cos\!\big(-(k\omega_0 t - \theta_k)\big) = \cos(k\omega_0 t - \theta_k)$ |

---

## 3.5 Transformada de Fourier Contínua (CTFT) e Ponte CTFT $\leftrightarrow$ CTFS no Pulso $\Pi(t/T)$

### Pares e Propriedades Fundamentais da CTFT ($X(j\omega) = \int_{-\infty}^{+\infty} x(t)e^{-j\omega t}\,dt$)
1. **Exponencial Causal ($a > 0$):**
   $$x(t) = e^{-at}u(t) \;\longleftrightarrow\; X(j\omega) = \int_{0}^{+\infty} e^{-(a + j\omega)t}\,dt = \mathbf{\frac{1}{a + j\omega}}, \qquad \lvert X(j\omega)\rvert = \frac{1}{\sqrt{a^2 + \omega^2}}$$
2. **Exponencial Bilateral ($a > 0$):**
   $$x(t) = e^{-a\lvert t\rvert} \;\longleftrightarrow\; X(j\omega) = \frac{1}{a + j\omega} + \frac{1}{a - j\omega} = \mathbf{\frac{2a}{a^2 + \omega^2}}$$
3. **Propriedade do Deslocamento Temporal (cai MUITO!):**
   $$x(t - t_0) \;\longleftrightarrow\; \mathbf{e^{-j\omega t_0}\,X(j\omega)}$$
   *(Exemplo rápido: $x(t) = e^{-4(t - 5)}u(t - 5)$ é o sinal $e^{-4t}u(t)$ atrasado em $t_0 = 5$, logo $X(j\omega) = \dfrac{e^{-j5\omega}}{4 + j\omega}$, e sua magnitude continua sendo $\dfrac{1}{\sqrt{16 + \omega^2}}$ porque $\lvert e^{-j5\omega}\rvert = 1$!)*

### O Pulso Retangular $\Pi(t/T)$ — CTFT vs. CTFS (O Clássico da 3ª Prova Q2!)
Considere um único pulso centrado na origem de largura total $T$: $x(t) = 1$ para $-\frac{T}{2} \le t \le +\frac{T}{2}$ ($0$ fora).
- **Sua CTFT (aperiódico):**
  - Para $\omega = 0$: $X(j0) = \int_{-T/2}^{T/2} 1\,dt = \mathbf{T}$ (a área do pulso!).
  - Para $\omega \ne 0$:
    $$X(j\omega) = \int_{-T/2}^{T/2} e^{-j\omega t}\,dt = \left[\frac{e^{-j\omega t}}{-j\omega}\right]_{-T/2}^{T/2} = \frac{e^{j\omega T/2} - e^{-j\omega T/2}}{j\omega} = \mathbf{\frac{2\sin(\omega T/2)}{\omega}}$$
  - **Zeros do módulo $\lvert X(j\omega)\rvert$:** ocorrem onde $\sin(\omega T/2) = 0$ (com $\omega \ne 0$), isto é, $\frac{\omega T}{2} = m\pi \iff \mathbf{\omega = \dfrac{2\pi m}{T}}$ ($m = \pm 1, \pm 2, \dots$).
- **Sua CTFS quando repetido periodicamente com período $T_0 > T$ ($\omega_0 = \frac{2\pi}{T_0}$):**
  Compare a integral de $a_k$ com a integral de $X(j\omega)$: como o pulso inteiro cabe dentro de um período $[-T_0/2, T_0/2]$, as duas integrais têm **exatamente os mesmos limites** $[-T/2, T/2]$! A única diferença é o fator **$\dfrac{1}{T_0}$** na frente e trocar $\omega \to k\omega_0$:
  $$\boxed{a_0 = \frac{T}{T_0} \qquad\text{e}\qquad a_k = \frac{1}{T_0}\,X(jk\omega_0) = \frac{\sin(k\pi T/T_0)}{k\pi}}$$

**As 4 Conclusões Obrigatórias de Prova sobre o Pulso Retangular:**
1. **Envoltória exata:** a curva contínua $\dfrac{1}{T_0}\lvert X(j\omega)\rvert$ forma a **envoltória** que passa exatamente pelas pontas das hastes $\lvert a_k\rvert$ posicionadas em $\omega = k\omega_0$.
2. **Nulos espectrais ($a_k = 0$):** acontecem quando uma harmônica $k\omega_0$ cai exatamente sobre um zero da envoltória: $k\dfrac{T}{T_0} = m$ ($m \in \mathbb{Z}^{\ast}$). Por exemplo, se $T_0 / T = 5$, o primeiro nulo ocorre em $k = \pm 5$.
3. **Dualidade inversa entre Tempo e Frequência ($T$ vs. $\omega$):**
   - **Diminuir a largura $T$** (pulso mais estreito/rápido no tempo) **AUMENTA** a frequência do 1º zero $\frac{2\pi}{T}$ $\implies$ o espectro fica **MAIS LARGO** (precisa de frequências mais altas para formar transições bruscas!).
   - **Aumentar o período $T_0$** (afastar os pulsos mantendo $T$ fixo) **DIMINUI** o espaçamento $\omega_0 = \frac{2\pi}{T_0}$ entre as hastes (espectro mais denso), **sem** mudar a posição em $\omega$ dos zeros da envoltória!
4. **Fase de sinal real que muda de sinal:** $X(j\omega)$ e $a_k$ são números **reais**, mas alternam entre **positivos e negativos** a cada cruzamento por zero! Onde o valor é positivo, a fase é **$0\text{ rad}$**; onde o valor é negativo (lóbulos secundários ímpares), a fase é **$\pm\pi\text{ rad}$**!

> [!example] Exemplo Resolvido 3.5 — Pulso Retangular com $T_0 = 4\text{ s}$ e $T = 0{,}5\text{ s}$
> - $\omega_0 = \dfrac{2\pi}{4} = \dfrac{\pi}{2}\text{ rad/s}$; $\;a_0 = \dfrac{0{,}5}{4} = \mathbf{0{,}125}$.
> - $a_k = \dfrac{1}{4}X\!\left(jk\frac{\pi}{2}\right) = \dfrac{\sin(k\pi\cdot 0{,}5/4)}{k\pi} = \mathbf{\dfrac{\sin(k\pi/8)}{k\pi}}$.
> - **1º nulo ($k > 0$):** $\frac{k\pi}{8} = \pi \implies \mathbf{k = \pm 8}$.
> - **Fase de $a_9$:** $\sin(9\pi/8) = \sin(202{,}5^\circ) < 0 \implies a_9 < 0 \implies \mathbf{\measuredangle a_9 = \pm\pi\text{ rad}}$!
> - **Se dobrarmos $T$ para $1\text{ s}$:** o 1º nulo cai pela metade para $k = \pm 4$ (pulso mais largo no tempo $\implies$ espectro mais estreito em frequência!).

---

## 3.6 DTFT / Resposta em Frequência Discreta $H(e^{j\Omega})$ e Gráficos

A Transformada de Fourier de Tempo Discreto (ou Resposta em Frequência Discreta) é definida por:
$$H(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} h[n]\,e^{-j\Omega n}$$
**Propriedade fundamental que difere da CTFT:** como $e^{-j(\Omega + 2\pi)n} = e^{-j\Omega n}\cdot\underbrace{e^{-j2\pi n}}_{=\,1} = e^{-j\Omega n}$ para todo inteiro $n$, **TODA DTFT é obrigatoriamente periódica em $\Omega$ com período $2\pi$!**
Por isso só precisamos desenhar o gráfico no intervalo fundamental **$[-\pi, +\pi]$**:
- **$\Omega = 0$** (e múltiplos $\pm 2\pi$) representa **baixas frequências** (sinal constante/lento).
- **$\Omega = \pm\pi$** representa a **máxima frequência possível** no tempo discreto (o sinal alterna de sinal a cada amostra: $+1, -1, +1, -1, \dots$, porque $e^{j\pi n} = (-1)^n$!).

### Os 4 Casos Clássicos de Cálculo de $H(e^{j\Omega})$ (100% dos Simulados!)

1. **Caso 1 — Poucas amostras (2 a 5 amostras):** **NÃO use PG!** Abra o somatório termo a termo! (Lembre que para $n < 0$, o expoente $-j\Omega n$ fica **positivo**!)
   - *Exemplo passa-baixas simétrico:* $h[-1] = 1, h[0] = 4, h[1] = 1 \implies H(e^{j\Omega}) = e^{+j\Omega} + 4 + e^{-j\Omega} = 4 + 2\cos(\Omega)$.
   - *Exemplo passa-altas (diferenciador):* $h[0] = 1, h[1] = -1 \implies H(e^{j\Omega}) = 1 - e^{-j\Omega} = e^{-j\Omega/2}\cdot 2j\sin(\Omega/2) \implies \lvert H(e^{j\Omega})\rvert = 2\lvert\sin(\Omega/2)\rvert$. Em $\Omega = 0$ dá $0$ (bloqueia DC!); em $\Omega = \pm\pi$ dá $2$ (ganho máximo nas altas frequências $\implies$ **filtro passa-altas**!).
   - **Saída para entrada periódica discreta ($a_k$, período $N$, $\Omega_0 = \frac{2\pi}{N}$):** basta multiplicar cada coeficiente pelo ganho naquela harmônica: **$b_k = a_k\cdot H(e^{jk\Omega_0})$**!

2. **Caso 2 — Pulso finito de $N$ amostras iguais ($a \le n \le b$, $N = b - a + 1$ — Estilo Prova 3 Q1 e Lista 3 Q2):**
   - **Caso especial $\Omega = 2\pi k$:** nunca divida por $0$! Volte ao somatório original: $H(e^{j0}) = \sum_{n=a}^{b} 1 = \mathbf{N}$.
   - **Para $\Omega \ne 2\pi k$:** aplique a PG geral + macete da metade do expoente:
     $$H(e^{j\Omega}) = \sum_{n=a}^{b} e^{-j\Omega n} = e^{-ja\Omega}\frac{1 - e^{-j\Omega N}}{1 - e^{-j\Omega}} = e^{-ja\Omega}\frac{e^{-j\Omega N/2}\cdot 2j\sin(\Omega N/2)}{e^{-j\Omega/2}\cdot 2j\sin(\Omega/2)} = \mathbf{e^{-j\left(\frac{a + b}{2}\right)\Omega}\,\frac{\sin(\Omega N/2)}{\sin(\Omega/2)}}$$
   - **Macete de ouro do Ponto Médio:** o expoente da exponencial complexa na frente é **SEMPRE menos o ponto médio do intervalo $[a, b]$** multiplicado por $\Omega$!
     - *Causal ($0 \le n \le N - 1$):* ponto médio $= \frac{N - 1}{2} \implies H(e^{j\Omega}) = e^{-j\frac{N-1}{2}\Omega}\frac{\sin(\Omega N/2)}{\sin(\Omega/2)}$.
     - *Atrasado ($1 \le n \le 4$, $N = 4$):* ponto médio $= \frac{1 + 4}{2} = \frac{5}{2} \implies e^{-j\frac{5}{2}\Omega}\frac{\sin(2\Omega)}{\sin(\Omega/2)}$.
     - *Simétrico centrado na origem ($-M \le n \le +M$, $N = 2M + 1$):* ponto médio $= \frac{-M + M}{2} = \mathbf{0} \implies$ a exponencial **DESAPARECE** ($e^0 = 1$), logo $H(e^{j\Omega}) = \dfrac{\sin(\Omega N/2)}{\sin(\Omega/2)}$ é **puramente real** (fase **$0$** no lóbulo principal e $\pm\pi$ nos lóbulos negativos — filtro de **fase zero**, porém **não causal**!).

3. **Caso 3 — Exponencial Causal ($\lvert r\rvert < 1$):**
   $$x[n] = r^n u[n] \;\longleftrightarrow\; X(e^{j\Omega}) = \sum_{n=0}^{+\infty} (r\,e^{-j\Omega})^n = \mathbf{\frac{1}{1 - r\,e^{-j\Omega}}}$$

4. **Leitura dos Gráficos de Magnitude e Fase de $H(e^{j\Omega})$ (Filtro Média Móvel / FIR $0 \le n \le N - 1$):**
   - **Magnitude $\lvert H(e^{j\Omega})\rvert = \left\lvert\frac{\sin(\Omega N/2)}{\sin(\Omega/2)}\right\rvert$:** é **SEMPRE $\ge 0$** (nunca desce abaixo do eixo!), tem pico máximo **$N$** em $\Omega = 0$ (caráter **passa-baixas**!), e zera em **$\Omega = \pm\frac{2\pi}{N}, \pm\frac{4\pi}{N}, \dots$** dentro de $[-\pi, +\pi]$.
   - **Fase $\measuredangle H(e^{j\Omega})$:** no lóbulo central $\left(-\frac{2\pi}{N}, +\frac{2\pi}{N}\right)$, a fração é positiva, então a fase é uma reta perfeita com inclinação constante **$-\dfrac{N - 1}{2}$** (atraso de grupo constante de $\frac{N - 1}{2}$ amostras!). Toda vez que a fração cruza zero e muda de sinal, a fase sofre um **salto vertical de $\pm\pi\text{ rad}$**!

---

## 3.7 EDO + Entrada Cosseno ($A$ e $t_0$) e Demonstração da Convolução ($Y = X\cdot H$)

### 1. Achar $H(j\omega)$ pela EDO e a Saída para Entrada Cosseno (Lista 3 Q7 / Oppenheim 6.1)
- **Da EDO para $H(j\omega)$:** pela propriedade da derivada na Fourier ($\frac{d}{dt} \leftrightarrow j\omega$, $\frac{d^2}{dt^2} \leftrightarrow (j\omega)^2$), substitua cada derivada por $j\omega$, coloque $Y(j\omega)$ e $X(j\omega)$ em evidência e isole $H(j\omega) = \frac{Y(j\omega)}{X(j\omega)}$.
- **Por que um SLIT REAL com entrada $x(t) = \cos(\omega_0 t + \phi_0)$ devolve outro cosseno na mesma frequência?**
  Abrindo $\cos(\omega_0 t + \phi_0) = \frac{1}{2}e^{j(\omega_0 t + \phi_0)} + \frac{1}{2}e^{-j(\omega_0 t + \phi_0)}$, pela propriedade de autofunção a saída é $\frac{1}{2}H(j\omega_0)e^{j(\omega_0 t + \phi_0)} + \frac{1}{2}H(-j\omega_0)e^{-j(\omega_0 t + \phi_0)}$.
  Como **$h(t)$ é REAL**, vale a simetria conjugada **$H(-j\omega_0) = H^{\ast}(j\omega_0)$**! Escrevendo $H(j\omega_0) = \lvert H(j\omega_0)\rvert e^{j\theta}$ e $H(-j\omega_0) = \lvert H(j\omega_0)\rvert e^{-j\theta}$, os dois termos se fecham por Euler em:
  $$y(t) = \lvert H(j\omega_0)\rvert\cos\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$$
  Colocando $\omega_0$ em evidência dentro do cosseno, escrevemos $y(t) = A\,x(t - t_0)$ com:
  $$\boxed{A = \lvert H(j\omega_0)\rvert \qquad\text{e}\qquad t_0 = -\frac{\measuredangle H(j\omega_0)}{\omega_0}}$$
  *(No tempo discreto, exatamente a mesma lógica! Para $x[n] = \cos(\Omega_0 n + \phi_0)$ num SLIT real com $H(e^{j\Omega})$: $y[n] = \lvert H(e^{j\Omega_0})\rvert\cos\big(\Omega_0 n + \phi_0 + \measuredangle H(e^{j\Omega_0})\big)$!)*

> [!example] Exemplo Resolvido 3.6 — EDO + Entrada Cosseno ($A$ e $t_0$ sem esquecer o $\div \omega_0$!)
> **Problema:** $\dfrac{dy(t)}{dt} + 3y(t) = 3x(t)$, entrada $x(t) = \cos(3t)$. Determine $A$ e $t_0$ em $y(t) = A\,x(t - t_0)$.
> 1. **Achar $H(j\omega)$:** $(j\omega + 3)Y(j\omega) = 3X(j\omega) \implies H(j\omega) = \dfrac{3}{3 + j\omega}$.
> 2. **Avaliar na frequência da entrada $\omega_0 = 3$:**
>    $$H(j3) = \frac{3}{3 + 3j} = \frac{1}{1 + j} = \frac{1}{\sqrt{2}\,e^{+j\pi/4}} = \frac{1}{\sqrt{2}}\,e^{-j\pi/4}$$
> 3. **Extrair $A$ e $t_0$** *(NUNCA esqueça de dividir a fase por $\omega_0 = 3$!)*:
>    $$A = \lvert H(j3)\rvert = \mathbf{\frac{1}{\sqrt{2}}} \qquad\text{e}\qquad t_0 = -\frac{-\pi/4}{3} = \mathbf{+\frac{\pi}{12}\text{ s}}$$
>    *(Conferência: $y(t) = \frac{1}{\sqrt{2}}\cos(3t - \frac{\pi}{4}) = \frac{1}{\sqrt{2}}\cos\!\big(3(t - \frac{\pi}{12})\big) = A\,x(t - t_0)$!)*

### 2. A Demonstração da Propriedade da Convolução (DTFT e CTFT — Lista 3 Q8 e Prova 3 Q4!)
Essa demonstração de **5 passos** prova que convolução no tempo vira **multiplicação na frequência**:
- **Tempo Discreto (DTFT):** $y[n] = x[n] \ast h[n] \;\Longrightarrow\; Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$
- **Tempo Contínuo (CTFT):** $y(t) = x(t) \ast h(t) \;\Longrightarrow\; Y(j\omega) = X(j\omega)\cdot H(j\omega)$

**Os 5 passos lado a lado (decore especialmente o Passo 4 — é o favorito do professor!):**
1. **Definição da Transformada da saída $y$:**
   $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{\infty} y[n]\,e^{-j\Omega n} \qquad\Big|\qquad Y(j\omega) = \int_{-\infty}^{\infty} y(t)\,e^{-j\omega t}\,dt$$
2. **Substituir a definição da convolução:** $y[n] = \sum_{k=-\infty}^{\infty} x[k]h[n - k]$ (ou $y(t) = \int_{-\infty}^{\infty} x(\tau)h(t - \tau)\,d\tau$).
3. **Inverter a ordem dos somatórios/integrais e puxar $x[k]$ (ou $x(\tau)$) para fora** (pois não depende da variável interna $n$ ou $t$):
   $$\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{n=-\infty}^{\infty} h[n - k]\,e^{-j\Omega n}\right) \qquad\Big|\qquad \int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(t - \tau)\,e^{-j\omega t}\,dt\right)d\tau$$
4. **Mudança de variável (O PASSO MAIS COBRADO EM PROVA FECHADA!):**
   - Faça **$m = n - k$** (ou **$m = t - \tau$**).
   - Ao isolar a variável antiga, o sinal vira **MAIS**: **$n = m + k$** (ou **$t = m + \tau$**, $dt = dm$)!
   - Os **limites continuam de $-\infty$ até $+\infty$** (nunca mudam para $-k$ ou $-\tau$!).
   - Expressão exata imediatamente antes de fatorar:
     $$\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m + k)}\right) \qquad\Big|\qquad \int_{-\infty}^{\infty} x(\tau)\left(\int_{-\infty}^{\infty} h(m)\,e^{-j\omega(m + \tau)}\,dm\right)d\tau$$
5. **Quebrar a exponencial e fatorar:** $e^{-j\Omega(m+k)} = e^{-j\Omega m}\cdot e^{-j\Omega k}$ (o fator $e^{-j\Omega k}$ não depende de $m$ e sai para fora, juntando-se a $x[k]$!):
   $$Y(e^{j\Omega}) = \underbrace{\left(\sum_{k=-\infty}^{\infty} x[k]\,e^{-j\Omega k}\right)}_{X(e^{j\Omega})}\cdot\underbrace{\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega m}\right)}_{H(e^{j\Omega})} = X(e^{j\Omega})\cdot H(e^{j\Omega}) \qquad \text{(C.Q.D.)}$$

*(Aplicação prática imediata: se você quiser a DTFT de $y[n] = (1/4)^n u[n] \ast (1/5)^n u[n]$, NÃO precisa fazer convolução no tempo! Basta multiplicar as duas DTFTs: $Y(e^{j\Omega}) = \frac{1}{1 - \frac{1}{4}e^{-j\Omega}}\cdot\frac{1}{1 - \frac{1}{5}e^{-j\Omega}}$!)*

---

# 4. Estratégia Ninja para Prova Fechada (8 Testes Relâmpago)

Antes de marcar a bolinha no gabarito oficial, passe a alternativa escolhida por estes **8 filtros de 10 segundos** — eles derrubam 90% das pegadinhas da prova:

> [!warning] Os 8 Testes Relâmpago de Prova Fechada (TEC 412)
> 1. **Teste da Entrada Nula ($x = 0 \to y = 0$):** se o sistema tem constante somada (como $+3$), ele é **NÃO linear** imediatamente!
> 2. **Teste das Bordas na Convolução Discreta:** confira o primeiro ponto $y[n_{\text{ini}}]$ e o último ponto $y[n_{\text{fim}}]$ (onde só sobra 1 produto $x\cdot h$!).
> 3. **Teste da Continuidade na Convolução Contínua:** nas fronteiras entre trechos, os dois lados **têm que empatar**, e na borda final de um suporte finito tem que dar **$0$**!
> 4. **Teste do $k = 0$ / $\Omega = 0$ / $\omega = 0$:** em $H(e^{j0}) = N$ (ou $0$ no passa-altas!), $X(j0) = T$, $a_0 = T/T_0$ — derruba na hora fatores $1/N$, $T_0$ invertido ou $N + 1$!
> 5. **Teste do Sinal do Atraso:** atrasar no tempo ($t - \tau$, causal $n \ge 0$, EDO passa-baixas) gera sempre fase **negativa** ($-k\omega_0\tau$, $-j\Omega\frac{a+b}{2}$, $-\omega_0 t_0$).
> 6. **Teste do Módulo Unitário:** $\lvert e^{j\alpha}\rvert = 1$ sempre — qualquer alternativa dizendo que $e^{-jk\omega_0\tau}$ ou $e^{-j\omega t_0}$ muda amplitudes é **falsa**!
> 7. **Teste do Contraexemplo BIBO:** para testar estabilidade de um sistema qualquer, jogue $x(t) = 1$ ou $x[n] = u[n]$; para um SLIT, olhe se $h$ decai indo na direção do suporte (atenção às exponenciais à esquerda!).
> 8. **Teste da Ortogonalidade em RMS e Parseval:** em RMS de soma ortogonal, DC **não** divide por $2$ e senoides **dividem** por $2$; em Parseval, some os **dois** lados ($+k$ e $-k$) e tire a raiz só no final!

---

# Simulado 1 — Espelho Direto das 3 Provas

- [x] **S1 — Questão 1 (2,5 pts | Unidade 1 — Energia de Integral de Impulsos)**  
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

- [x] **S1 — Questão 2 (2,5 pts | Unidade 2 — Convolução Discreta Exponencial $\times$ Degrau)**  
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
>    - Do $u[k - 3]$: $k - 3 \ge 0 \implies \mathbf{k \ge 3}$ *(sinal $x[k]$ parado começando em $k = 3$)*.
>    - Do $u[n - k + 1]$: $n - k + 1 \ge 0 \implies \mathbf{k \le n + 1}$ *(a ponta direita da janela está $1$ passo **à frente** de $n$!)*.
>    - **Por que o degrau final é $u[n - 2]$ e NÃO $u[n - 3]$?** *(Não confunda o eixo $k$ com o eixo $n$!)*
>      - Em $n = 1$, a ponta direita vai até $k = 1 + 1 = 2$ (ainda não encosta em $k = 3 \implies y[1] = 0$).
>      - Já em **$n = 2$**, a ponta direita chega em $k = 2 + 1 = 3$ (**ENCOSTOU EM $k = 3$!** $\implies y[2] = x[3]h[-1] = \frac{1}{8} \ne 0$!).
>      - Algebricamente: exigindo limite inferior $\le$ limite superior, $3 \le n + 1 \iff \mathbf{n \ge 2}$ $\implies$ degrau **$u[n - 2]$**!
>      - *(Conferência pela **Regra da Soma dos Inícios**: $x[n]$ começa em $+3$, $h[n]$ começa em $-1$, logo $y[n]$ começa em $3 + (-1) = \mathbf{+2} \implies u[n - 2]$!)*
> 2. **PG finita de $k = 3$ até $n + 1$:** primeiro termo $(1/2)^3 = \frac{1}{8}$, quantidade de termos $M = (n + 1) - 3 + 1 = \mathbf{n - 1}$, razão $r = \frac{1}{2}$:
>    $$y[n] = \frac{1}{8}\cdot\frac{1 - (1/2)^{n-1}}{1 - 1/2}\,u[n - 2] = \frac{1}{8}\cdot 2\left(1 - \left(\frac{1}{2}\right)^{n-1}\right)u[n - 2] = \frac{1}{4}\left(1 - \left(\frac{1}{2}\right)^{n-1}\right)u[n - 2]$$
> - **A) Incorreta:** esqueceu de dividir por $1 - \frac{1}{2} = \frac{1}{2}$ (que dobra $\frac{1}{8}$ para $\frac{1}{4}$).
> - **B) Correta:** todos os fatores e suporte exatos (teste em $n = 2$: $y[2] = \frac{1}{4}(1 - \frac{1}{2}) = \frac{1}{8} = x[3]h[-1]$!).
> - **C) Incorreta:** confunde o início em $k = 3$ com o degrau de $n$ (escreve $u[n - 3]$, zerando $y[2]$!) e erra o expoente ($n$ em vez de $n - 1$).
> - **D) Incorreta:** conta $n + 1$ termos em vez de $n - 1$.
> - **E) Incorreta (2 erros!):** usa $u[n - 3]$ (confundindo $k = 3$ com $n = 3$ e zerando $y[2] = \frac{1}{8}$!) **e** erra o coeficiente da frente ($\frac{1}{2}$ em vez de $\frac{1}{8}\div\frac{1}{2} = \frac{1}{4}$).

---

- [x] **S1 — Questão 3 (2,5 pts | Unidade 3 — Pulso Retangular CTFT vs. CTFS)**  
Um pulso retangular contínuo $x(t) = 1$ para $-T/2 \le t \le T/2$ ($0$ fora), com Transformada de Fourier $X(j\omega) = \dfrac{2\sin(\omega T/2)}{\omega}$, é tornado periódico com período $T_0 = 2\text{ s}$ e largura $T = 0{,}4\text{ s}$ (logo $\omega_0 = \pi\text{ rad/s}$). Sobre os coeficientes $a_k$ da Série Exponencial de Fourier desse sinal periódico, assinale a alternativa **correta**:
- **A)** $a_0 = 0{,}4$, $a_k = X(jk\pi)$ e o primeiro nulo espectral ocorre em $k = \pm 5$.
- **B)** $a_0 = 0{,}2$, $a_k = \dfrac{\sin(k\pi/5)}{k\pi}$ e todos os coeficientes $a_k$ não nulos possuem fase $\angle a_k = 0\text{ rad}$.
- **C)** $a_0 = 0{,}2$, $a_k = \dfrac{1}{2}X(jk\pi)$ e o primeiro nulo espectral ocorre em $k = \pm 2$.
- **D)** $a_0 = 0{,}2$, $a_k = \dfrac{1}{2}X(jk\pi) = \dfrac{\sin(k\pi/5)}{k\pi}$, o primeiro nulo ocorre em $k = \pm 5$ e o coeficiente $a_6$ possui fase $\pm\pi\text{ rad}$.
- **E)** Se reduzirmos $T$ para $0{,}2\text{ s}$ mantendo $T_0 = 2\text{ s}$, o primeiro nulo desloca-se para $k = \pm 2$ (espectro mais estreito).

> [!success]- Conferir Apenas o Gabarito (S1-Q3)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S1-Q3)
> 1. **Componente DC ($k = 0$, ou seja, $a_0$):**
>    - Na fórmula geral $a_k = \frac{1}{T_0}\int_{-T/2}^{T/2} 1\cdot e^{-jk\omega_0 t}\,dt$, **apenas quando $k = 0$** a exponencial vira $e^0 = 1$ e desaparece!
>    - Sobra a área do retângulo de altura $1$ e largura $T$ dividida pelo período $T_0$:
>      $$a_0 = \frac{1}{T_0}\int_{-T/2}^{T/2} 1\,dt = \frac{T}{T_0} = \frac{0{,}4}{2} = \mathbf{0{,}2}$$
>    *(Atenção: não dá para jogar $k = 0$ na fórmula de $a_k$ abaixo porque dá $\frac{\sin(0)}{0} = \frac{0}{0}$ — por isso $a_0$ é sempre calculado separado!)*
> 2. **Relação com a CTFT e expressão de $a_k$ (para $k \ne 0$):**
>    - Comparando a integral da Série $a_k = \frac{1}{T_0}\int_{-T/2}^{T/2} e^{-j(k\omega_0)t}\,dt$ com a da Transformada $X(j\omega) = \int_{-T/2}^{T/2} e^{-j\omega t}\,dt$, vemos que é **exatamente a mesma integral**, só trocando $\omega \to k\omega_0$ e multiplicando por $\frac{1}{T_0}$:
>      $$a_k = \frac{1}{T_0}\,X(jk\omega_0)$$
>    - Substituindo $T_0 = 2$, $T = 0{,}4$, $\omega_0 = \pi$ e $X(j\omega) = \frac{2\sin(\omega T/2)}{\omega}$ (cortando o $2$ de $\frac{1}{2}$ com o $2$ de cima, e fazendo $0{,}4/2 = 0{,}2 = \frac{1}{5}$):
>      $$a_k = \frac{1}{2}\,X(jk\pi) = \frac{1}{2}\cdot\frac{2\sin(k\pi\cdot 0{,}4/2)}{k\pi} = \frac{\sin(0{,}2\,k\pi)}{k\pi} = \mathbf{\frac{\sin(k\pi/5)}{k\pi}}$$
> 3. **Como achar o 1º nulo espectral (passo a passo!):**
>    - "Nulo espectral" significa o índice inteiro $k \ne 0$ que faz o coeficiente valer **zero** ($a_k = 0$).
>    - Na fração $a_k = \dfrac{\sin(k\pi/5)}{k\pi}$, para a fração dar $0$, o **numerador precisa zerar**:
>      $$\sin\!\left(\frac{k\pi}{5}\right) = 0$$
>    - No círculo trigonométrico, o seno vale $0$ nos múltiplos inteiros de $\pi$: $\pm\pi, \pm 2\pi, \pm 3\pi, \dots$, isto é, $\text{ângulo} = m\pi$ ($m = \pm 1, \pm 2, \dots$; $m = 0$ não conta pois $k = 0$ é o pico $a_0 = 0{,}2$!):
>      $$\frac{k\pi}{5} = m\pi \;\xRightarrow{\text{corta }\pi}\; \frac{k}{5} = m \implies \mathbf{k = 5m}$$
>    - Testando um por um ($k = 1, 2, 3, 4, 5$):
>      - $k = 1$: $\sin(\pi/5) = \sin(36^\circ) > 0$ (não zera)
>      - $k = 2$: $\sin(2\pi/5) = \sin(72^\circ) > 0$ (não zera)
>      - $k = 3$: $\sin(3\pi/5) = \sin(108^\circ) > 0$ (não zera)
>      - $k = 4$: $\sin(4\pi/5) = \sin(144^\circ) > 0$ (não zera)
>      - **$k = 5$ ($m = 1$):** $\sin(5\pi/5) = \sin(\pi) = \sin(180^\circ) = \mathbf{0} \implies \mathbf{a_5 = 0}$! (E por simetria, $k = -5 \implies a_{-5} = 0$.)
>    - Logo, o **1º nulo espectral** ocorre em **$k = \pm 5$** (os próximos seriam $k = \pm 10, \pm 15, \dots$). *(Atalho: sempre $k = \pm\frac{T_0}{T} = \pm\frac{2}{0{,}4} = \pm 5$!)*
> 4. **Fase do coeficiente $a_6$ (logo após o 1º nulo!):**
>    - Para $k = 6$, o ângulo dentro do seno passa de $180^\circ$: $\frac{6\pi}{5} = 216^\circ$ (3º quadrante, onde o seno é **negativo**!).
>    - Como $\sin(6\pi/5) < 0$ e o denominador $6\pi > 0$, temos **$a_6 < 0$** (número real negativo!).
>    - Na Rosa dos Ventos, todo número real positivo tem fase $0$ e todo número **real negativo** ($-A = A\,e^{\pm j\pi}$) tem fase **$\angle a_6 = \pm\pi\text{ rad}$**!
> - **A) Incorreta:** esqueceu de dividir por $T_0 = 2$ (colocou $a_0 = 0{,}4$ e $a_k = X(jk\pi)$).
> - **B) Incorreta:** esquece que $a_k$ fica negativo após o 1º nulo (como em $a_6 < 0$, onde $\angle a_6 = \pm\pi$).
> - **C) Incorreta:** erra o primeiro nulo ($k = \pm 5$, não $\pm 2$).
> - **D) Correta:** todos os valores ($a_0 = 0{,}2$, $a_k$, 1º nulo em $k = \pm 5$ e fase de $a_6$ igual a $\pm\pi$) estão exatos.
> - **E) Incorreta:** reduzindo $T$ para $0{,}2\text{ s}$, temos $k = \pm\frac{T_0}{T} = \pm\frac{2}{0{,}2} = \pm 10$ — o 1º nulo **dobra** (espectro fica mais **largo**, nunca mais estreito!).

---

- [x] **S1 — Questão 4 (2,5 pts | Unidade 3 — DTFT de Filtro FIR Atrasado)**  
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

- [x] **S2 — Questão 1 (2,5 pts | Unidade 1 — Periodicidade em Tempo Discreto)**  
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

- [x] **S2 — Questão 2 (2,5 pts | Unidade 2 — Causalidade e Estabilidade BIBO em Tempo Discreto)**  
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

> [!example]- Ver Resolução Passo a Passo e Análise (S2-Q3 — Em Câmera Lenta!)
> 1. **O que o enunciado pede:** temos $\tilde{x}(t) = \sum_{k=-\infty}^{\infty} a_k e^{+jk\omega_0 t}$ (com $a_{-k} = a_k^{\ast}$ e $a_k = \lvert a_k\rvert e^{+j\theta_k}$, gerando $A_0 = a_0$, $A_k = 2\lvert a_k\rvert$, fase $\theta_k$). Criamos o sinal espelhado no tempo $\tilde{y}(t) = \tilde{x}(-t)$ e queremos achar seus coeficientes $b_k$ (exponenciais) e $B_0, B_k, \phi_k$ (forma compacta).
> 2. **Achar $b_k$ pela série exponencial (sem pular nada!):**
>    - Substituímos $t$ por $(-t)$ na série de $\tilde{x}(t)$:
>      $$\tilde{y}(t) = \tilde{x}(-t) = \sum_{k=-\infty}^{+\infty} a_k\,e^{+jk\omega_0(-t)} = \sum_{k=-\infty}^{+\infty} a_k\,e^{-jk\omega_0 t}$$
>    - **Por que ainda não dá para ler $b_k$?** Porque na definição $\tilde{y}(t) = \sum b_k e^{+jk\omega_0 t}$ o expoente precisa ter sinal **POSITIVO** ($+j$), e aqui está **negativo** ($-jk\omega_0 t$)!
>    - **Fazemos a troca de índice $m = -k$** (logo $k = -m$, o expoente $-jk\omega_0 t$ vira $+jm\omega_0 t$, e os limites $-\infty$ a $+\infty$ continuam iguais porque somar todos os inteiros ao contrário dá o mesmo resultado):
>      $$\tilde{y}(t) = \sum_{m=-\infty}^{+\infty} a_{-m}\,e^{+jm\omega_0 t}$$
>    - Renomeando a variável muda $m \to k$ (como trocar o contador de um laço `for`), temos nossa expressão de $\tilde{y}(t)$: $\tilde{y}(t) = \sum_{k=-\infty}^{+\infty} a_{-k}\,e^{+jk\omega_0 t}$.
>    - **Igualando as duas formas de escrever o MESMO $\tilde{y}(t)$** (a definição dada pelo enunciado $\sum b_k e^{+jk\omega_0 t}$ e a que acabamos de achar):
>      $$\sum_{k=-\infty}^{+\infty} \mathbf{b_k}\,e^{+jk\omega_0 t} = \sum_{k=-\infty}^{+\infty} \mathbf{a_{-k}}\,e^{+jk\omega_0 t}$$
>      Igualzinho ao que fazemos com polinômios (se $b_2 x^2 + b_1 x = 5x^2 + 3x$, então $b_2 = 5$ e $b_1 = 3$!): para duas Séries de Fourier representarem o mesmo sinal, **quem multiplica cada $e^{+jk\omega_0 t}$ de um lado ($b_k$) tem que ser igual a quem multiplica o mesmo $e^{+jk\omega_0 t}$ do outro lado ($a_{-k}$)**:
>      $$\mathbf{b_k = a_{-k}}$$
>    - Como $\tilde{x}(t)$ é **real**, já sabemos que $a_{-k} = a_k^{\ast}$, logo:
>      $$\mathbf{b_k = a_{-k} = a_k^{\ast}}$$
> 3. **Por que a simetria conjugada $b_{-k} = b_k^{\ast}$ CONTINUA válida?**
>    - **Intuitivamente:** espelhar um sinal real no tempo ($\tilde{x}(-t)$) gera outro sinal **real** — e todo sinal real obedece a $b_{-k} = b_k^{\ast}$ (**não** precisa ser par!).
>    - **Algebricamente:** $b_{-k} = a_{-(-k)} = a_k$, e $b_k^{\ast} = (a_k^{\ast})^{\ast} = a_k \implies \mathbf{b_{-k} = b_k^{\ast}}$ sempre!
> 4. **Achar $B_0$, $B_k$ e $\phi_k$ passando $b_k$ para forma polar:**
>    - Como $a_k = \lvert a_k\rvert e^{+j\theta_k}$, tirar o conjugado só **troca o sinal do $j$**:
>      $$b_k = a_k^{\ast} = \lvert a_k\rvert e^{-j\theta_k}$$
>    - Lendo direto dessa expressão:
>      - **Componente DC ($k = 0$):** $B_0 = b_0 = a_0 = \mathbf{A_0}$.
>      - **Amplitude ($k \ge 1$):** como $\lvert a_k^{\ast}\rvert = \lvert a_k\rvert$, temos $B_k = 2\lvert b_k\rvert = 2\lvert a_k\rvert = \mathbf{A_k}$ *(não muda e é sempre $\ge 0$!)*.
>      - **Fase ($k \ge 1$):** do expoente $e^{-j\theta_k}$, lemos $\mathbf{\phi_k = -\theta_k}$ *(inverte o sinal da fase!)*.
> 5. **Atalho de 10 segundos direto nos cossenos (conferência infalível!):**
>    Troque $t \to -t$ na forma compacta e use o fato de que o cosseno é função **par** ($\cos(-\alpha) = \cos(\alpha)$):
>    $$\tilde{y}(t) = A_0 + \sum_{k=1}^{\infty} A_k\cos\!\big(k\omega_0(-t) + \theta_k\big) = A_0 + \sum_{k=1}^{\infty} A_k\cos\!\big(-(k\omega_0 t - \theta_k)\big) = A_0 + \sum_{k=1}^{\infty} A_k\cos(k\omega_0 t - \theta_k)$$
>    Comparando diretamente com $B_0 + \sum B_k\cos(k\omega_0 t + \phi_k)$: **$B_0 = A_0$**, **$B_k = A_k$** e **$\phi_k = -\theta_k$**!
> - **A) Incorreta:** $b_k = -a_k$ seria inverter na vertical ($-\tilde{x}(t)$), não no tempo ($\tilde{x}(-t)$).
> - **B) Incorreta:** $b_k = a_k e^{-jk\omega_0}$ seria **atrasar** o sinal ($\tilde{x}(t - 1)$), não reverter!
> - **C) Incorreta:** pegadinha clássica — a simetria conjugada $b_{-k} = b_k^{\ast}$ só exige que o sinal seja **real**, nunca exige que seja par!
> - **D) Correta:** todos os resultados ($b_k = a_{-k} = a_k^{\ast}$, $b_{-k} = b_k^{\ast}$, $B_0 = A_0$, $B_k = A_k$ e $\phi_k = -\theta_k$) estão 100% exatos.
> - **E) Incorreta:** $B_k = 2\lvert b_k\rvert \ge 0$ nunca fica negativo, e a fase inverte para $-\theta_k$ (não se mantém $\theta_k$).

---

- [x] **S2 — Questão 4 (2,5 pts | Unidade 3 — Demonstração da Convolução na CTFT)**  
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

- [x] **S3 — Questão 1 (2,5 pts | Unidade 1 — Soma de Impulsos $\to u[Mn - n_0]$)**  
Considere o sinal discreto $x[n] = 1 - \displaystyle\sum_{k=4}^{+\infty} \delta[n - 1 - k]$. Escrevendo $x[n]$ na forma $x[n] = u[Mn - n_0]$, determine os valores de $M$ e $n_0$:
- **A)** $M = -1$ e $n_0 = -4$
- **B)** $M = -1$ e $n_0 = +4$
- **C)** $M = +1$ e $n_0 = +4$
- **D)** $M = -1$ e $n_0 = -5$
- **E)** $M = +1$ e $n_0 = -5$

> [!success]- Conferir Apenas o Gabarito (S3-Q1)
> **Alternativa A** ($M = -1$ e $n_0 = -4$).

> [!example]- Ver Resolução Passo a Passo e Análise (S3-Q1 — Em Câmera Lenta!)
> 1. **Descobrir o que o somatório $\displaystyle\sum_{k=4}^{+\infty} \delta[n - 1 - k]$ vale (abrindo os termos + álgebra):**
>    - **Abrindo para $k = 4, 5, 6, 7, \dots$:**
>      $$\sum_{k=4}^{+\infty} \delta[n - 1 - k] = \delta[n - 5] + \delta[n - 6] + \delta[n - 7] + \delta[n - 8] + \dots$$
>      Cada termo acende ($= 1$) na sua própria posição: em $n = 5$, em $n = 6$, em $n = 7$, e assim até $+\infty$! *(Ou algebricamente: $\delta[n - 1 - k] = 1 \iff k = n - 1$; como o somatório só inclui $k \ge 4$, ele dispara se e somente se $n - 1 \ge 4 \iff \mathbf{n \ge 5}$!)*
>    - Ou seja, o somatório inteiro nada mais é do que o degrau $u[n - 5]$: vale **$0$ para $n \le 4$** e vale **$1$ para $n \ge 5$**.
> 2. **Fazer a subtração $x[n] = 1 - (\text{somatório})$:**
>    - Para **$n \le 4$** (ex.: $n = 0, 1, 2, 3, 4$): o somatório vale $0 \implies x[n] = 1 - 0 = \mathbf{1}$.
>    - Para **$n \ge 5$** (ex.: $n = 5, 6, 7, \dots$): o somatório vale $1 \implies x[n] = 1 - 1 = \mathbf{0}$.
>    - Resumindo: $x[n]$ fica ligado ($= 1$) **à esquerda até $n = 4$** e desliga ($= 0$) a partir de $n = 5$.
> 3. **Reescrever a região $n \le 4$ na forma de degrau $u[\text{arg}]$ (onde $\text{arg} \ge 0$!):**
>    - Pela definição do degrau, $u[\text{arg}] = 1 \iff \text{arg} \ge 0$.
>    - Queremos transformar $n \le 4$ numa inequação com **$\ge 0$**! Passando $n$ para a direita (ou multiplicando por $-1$ e invertendo $\le$ para $\ge$):
>      $$n \le 4 \iff 4 - n \ge 0 \iff \mathbf{-n + 4 \ge 0} \implies x[n] = \mathbf{u[-n + 4]}$$
> 4. **Extrair $M$ e $n_0$ comparando termo a termo com $u[Mn - n_0]$ (atenção ao sinal de menos!):**
>    - Alinhando os dois argumentos:
>      $$Mn - n_0 \;=\; (-1)n + 4 \;=\; (-1)n - (-4)$$
>    - Coeficiente de $n$: **$M = -1$**.
>    - Termo constante: $-n_0 = +4 \implies \mathbf{n_0 = -4}$!
>    - **Conferência relâmpago na fronteira ($n = 4$ e $n = 5$):** substituindo em $u[(-1)n - (-4)] = u[-n + 4]$:
>      - Em $n = 4$: $u[-4 + 4] = u[0] = 1$ (bate!).
>      - Em $n = 5$: $u[-5 + 4] = u[-1] = 0$ (bate!).
> - **A) Correta:** $u[(-1)n - (-4)] = u[-n + 4]$, vale $1$ para $n \le 4$ e $0$ para $n \ge 5$.
> - **B) Incorreta:** pegadinha clássica de sinal! Daria $u[-n - 4]$, que só liga para $n \le -4$ (em $n = 4$ daria $u[-8] = 0$!).
> - **C) Incorreta:** com $M = +1$, dá $u[n - 4]$ (liga para a **direita** $n \ge 4$, ao contrário de $x[n]$!).
> - **D) Incorreta:** daria $u[-n + 5]$, que ainda vale $1$ em $n = 5$ (mas em $n = 5$ já temos $x[5] = 1 - 1 = 0$!).
> - **E) Incorreta:** dá $u[n + 5]$ (liga para $n \ge -5$, sentido errado e borda errada).

---

- [x] **S3 — Questão 2 (2,5 pts | Unidade 1 — Potência Média e Valor RMS)**  
Considere o sinal contínuo periódico $x(t) = 3 + 4\cos(10\pi t) + 4\sin(30\pi t)$. Determine sua potência média $P_\infty$ e o seu valor RMS $x_{\text{RMS}}$:
- **A)** $P_\infty = 41$ e $x_{\text{RMS}} = \sqrt{41}$
- **B)** $P_\infty = 20{,}5$ e $x_{\text{RMS}} = \sqrt{20{,}5}$
- **C)** $P_\infty = 17$ e $x_{\text{RMS}} = \sqrt{17}$
- **D)** $P_\infty = 25$ e $x_{\text{RMS}} = 5$
- **E)** $P_\infty = 75{,}0$ e $x_{\text{RMS}} = 3 + 4\sqrt{2}$

> [!success]- Conferir Apenas o Gabarito (S3-Q2)
> **Alternativa D** ($P_\infty = 25$ e $x_{\text{RMS}} = 5$).

> [!example]- Ver Resolução Passo a Passo e Análise (S3-Q2 — Atalho + Explicação Completa!)
> **Forma Simplificada (Atalho de 10 segundos na Prova — sem integral!):**
> 1. **Checar as frequências:** $0$ (constante DC $3$), $10\pi$ (no $\cos$) e $30\pi$ (no $\sin$). Como são **todas diferentes**, não há produtos cruzados!
> 2. **Somar as potências direto** *(DC é **ele ao quadrado**, sem $\div 2$; cada senoide é a **amplitude ao quadrado $\div 2$**)*:
>    $$P_\infty = \underbrace{3^2}_{\text{DC}} + \underbrace{\frac{4^2}{2}}_{P_1} + \underbrace{\frac{4^2}{2}}_{P_2} = 9 + 8 + 8 = \mathbf{25}$$
> 3. **Tirar a raiz só no final:** $x_{\text{RMS}} = \sqrt{25} = \mathbf{5}$!
>
> ---
> **Por que o atalho funciona? (Explicação em Câmera Lenta pela Integral):**
> 1. **Achar o período fundamental $T_0$ e montar a definição de potência média:**
>    - As frequências presentes são $\omega = 0$ (constante DC $3$), $\omega_1 = 10\pi\text{ rad/s}$ ($T_1 = \frac{2\pi}{10\pi} = 0{,}2\text{ s}$) e $\omega_2 = 30\pi\text{ rad/s}$ ($T_2 = \frac{2\pi}{30\pi} = \frac{0{,}2}{3}\text{ s}$).
>    - Em $T_0 = 0{,}2\text{ s}$, o 1º termo completa $1$ ciclo e o 2º termo completa $3$ ciclos $\implies$ período fundamental **$T_0 = 0{,}2\text{ s}$**.
>    - Pela definição, $P_\infty = \dfrac{1}{T_0}\displaystyle\int_{0}^{T_0} \lvert x(t)\rvert^2\,dt$ e $x_{\text{RMS}} = \sqrt{P_\infty}$.
> 2. **Abrir o quadrado $x^2(t) = (a + b + c)^2 = a^2 + b^2 + c^2 + 2ab + 2ac + 2bc$:**
>    $$x^2(t) = \underbrace{3^2}_{=\,9} + \underbrace{16\cos^2(10\pi t)}_{\text{termo 2}} + \underbrace{16\sin^2(30\pi t)}_{\text{termo 3}} + \underbrace{24\cos(10\pi t) + 24\sin(30\pi t) + 32\cos(10\pi t)\sin(30\pi t)}_{\text{termos cruzados (ortogonais!)}}$$
> 3. **Por que TODOS os 3 termos cruzados integram para ZERO em $[0, T_0]$?**
>    - $\cos(10\pi t)$ completa $1$ ciclo inteiro em $T_0 = 0{,}2\text{ s}$ $\implies$ área positiva cancela área negativa $\implies$ integral $= 0$.
>    - $\sin(30\pi t)$ completa $3$ ciclos inteiros em $T_0 = 0{,}2\text{ s}$ $\implies$ integral $= 0$.
>    - Pelo produto-em-soma ($\cos\alpha\sin\beta = \frac{1}{2}[\sin(\beta+\alpha) + \sin(\beta-\alpha)]$), temos:
>      $$32\cos(10\pi t)\sin(30\pi t) = 16\sin(40\pi t) + 16\sin(20\pi t)$$
>      Como $40\pi$ e $20\pi$ completam $4$ e $2$ ciclos inteiros em $T_0 = 0{,}2\text{ s}$ (nenhum vira constante porque $10\pi \ne 30\pi$!), ambos integram para **$0$**! *(É exatamente isso que significa dizer que frequências distintas são **ortogonais**!)*
> 4. **Calcular a média de cada um dos 3 quadrados individuais (atenção ao $\div 2$!):**
>    - **Termo DC ($3^2 = 9$):** constante **NÃO oscila**, logo **NÃO divide por $2$**:
>      $$P_{\text{DC}} = \frac{1}{T_0}\int_{0}^{T_0} 9\,dt = \frac{9\cdot T_0}{T_0} = \mathbf{9}$$
>    - **Termo $4\cos(10\pi t)$:** usando $\cos^2\theta = \dfrac{1 + \cos(2\theta)}{2}$ (a parte $\cos(20\pi t)$ integra a $0$!):
>      $$P_1 = \frac{1}{T_0}\int_{0}^{T_0} 16\cdot\frac{1 + \cos(20\pi t)}{2}\,dt = \frac{16}{2} = \frac{4^2}{2} = \mathbf{8}$$
>    - **Termo $4\sin(30\pi t)$:** usando $\sin^2\theta = \dfrac{1 - \cos(2\theta)}{2}$ (a parte $\cos(60\pi t)$ integra a $0$!):
>      $$P_2 = \frac{1}{T_0}\int_{0}^{T_0} 16\cdot\frac{1 - \cos(60\pi t)}{2}\,dt = \frac{16}{2} = \frac{4^2}{2} = \mathbf{8}$$
> 5. **Somar as potências e tirar a raiz quadrada SÓ NO FINAL:**
>    $$P_\infty = P_{\text{DC}} + P_1 + P_2 = 9 + 8 + 8 = \mathbf{25} \implies x_{\text{RMS}} = \sqrt{P_\infty} = \sqrt{25} = \mathbf{5}$$
>    *(Conferência bônus por Parseval da Unidade 3: $a_0 = 3$, $a_{\pm 1} = 2$, $a_{\pm 3} = \mp 2j \implies P_\infty = \lvert 3\rvert^2 + 2\lvert 2\rvert^2 + 2\lvert 2j\rvert^2 = 9 + 8 + 8 = 25$!)*
> - **A) Incorreta:** esqueceu o divisor $2$ nas duas senoides ($9 + 16 + 16 = 41$).
> - **B) Incorreta:** dividiu a constante DC $3^2$ por $2$ indevidamente ($\frac{9}{2} + 8 + 8 = 20{,}5$)!
> - **C) Incorreta:** esqueceu uma das duas senoides ($9 + 8 = 17$).
> - **D) Correta:** $P_\infty = 25$ e $x_{\text{RMS}} = 5$.
> - **E) Incorreta:** somou os valores RMS linearmente ($3 + \frac{4}{\sqrt{2}} + \frac{4}{\sqrt{2}} = 3 + 4\sqrt{2}$), erro clássico porque $\sqrt{a + b + c} \ne \sqrt{a} + \sqrt{b} + \sqrt{c}$!

---

- [x] **S3 — Questão 3 (2,5 pts | Unidade 2 — Convolução Contínua Pulso $\times$ Exponencial)**  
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

- [x] **S3 — Questão 4 (2,5 pts | Unidade 3 — Série de Fourier via Euler e MDC)**  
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

- [x] **S4 — Questão 1 (2,5 pts | Unidade 1 — Propriedades de $y(t) = x(2t)$)**  
Considere o sistema contínuo de compressão temporal definido por $y(t) = x(2t)$. Assinale a alternativa que classifica **corretamente** suas propriedades:
- **A)** Linear, invariante no tempo, causal e estável BIBO.
- **B)** Linear, variante no tempo, causal e estável BIBO.
- **C)** Linear, variante no tempo, não causal e estável BIBO.
- **D)** Não linear, variante no tempo, não causal e estável BIBO.
- **E)** Linear, variante no tempo, não causal e instável BIBO.

> [!success]- Conferir Apenas o Gabarito (S4-Q1)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S4-Q1 — Como Provar Cada Propriedade!)
> 1. **Linearidade (Molde Mecânico de 3 Linhas) $\to$ LINEAR (SIM)**
>    - **Como provar em qualquer sistema:**
>      - **Linha 1:** na fórmula do sistema, substitua $x(\text{o que tiver})$ por $\big(a\,x_1(\text{o que tiver}) + b\,x_2(\text{o que tiver})\big)$.
>      - **Linha 2:** escreva $a\cdot[\text{fórmula com } x_1] + b\cdot[\text{fórmula com } x_2]$ e abra os parênteses.
>      - **Linha 3:** se **Linha 1 $=$ Linha 2** letra por letra $\implies$ **LINEAR**; se der diferente $\implies$ **NÃO LINEAR**.
>    - **Aplicando em $y(t) = x(2t)$:**
>      - **Linha 1** *(trocando $x(2t)$ por $a\,x_1(2t) + b\,x_2(2t)$)*: $\;a\,x_1(2t) + b\,x_2(2t)$.
>      - **Linha 2** *($a\cdot[x_1(2t)] + b\cdot[x_2(2t)]$)*: $\;a\,x_1(2t) + b\,x_2(2t)$.
>      - **Linha 3:** Linha 1 $=$ Linha 2 letra por letra $\implies$ **LINEAR**!
>
> ```mermaid
> flowchart LR
>     subgraph C1["Caminho 1: Mistura ANTES, depois passa no sistema"]
>         direction LR
>         x1a["x1(t)"] --> m1a["x a"]
>         x2a["x2(t)"] --> m2a["x b"]
>         m1a --> sum1["(+) Soma"]
>         m2a --> sum1
>         sum1 -->|"a·x1(t) + b·x2(t)"| sys1["Sistema: troca t por 2t"]
>         sys1 --> out1["Saida 1: a·x1(2t) + b·x2(2t)"]
>     end
>
>     subgraph C2["Caminho 2: Passa no sistema ANTES, depois mistura"]
>         direction LR
>         x1b["x1(t)"] --> sys2a["Sistema: troca t por 2t"]
>         x2b["x2(t)"] --> sys2b["Sistema: troca t por 2t"]
>         sys2a -->|"x1(2t)"| m1b["x a"]
>         sys2b -->|"x2(2t)"| m2b["x b"]
>         m1b --> sum2["(+) Soma"]
>         m2b --> sum2
>         sum2 --> out2["Saida 2: a·x1(2t) + b·x2(2t)"]
>     end
>
>     out1 --> cmp{"Saida 1 == Saida 2?"}
>     out2 --> cmp
>     cmp -->|"SIM (identicas!)"| res["LINEAR!"]
> ```
> 2. **Invariância no Tempo (Regra Direta em 3 Passos) $\to$ VARIANTE NO TEMPO (NÃO)**
>    - **Como provar em qualquer sistema:**
>      - **Passo 1 (atrasa só a entrada $x$):** onde aparecer $x(\text{algo})$, só coloca $-t_0$ lá dentro ($x(\text{algo} - t_0)$). Nada fora de $x$ muda!
>      - **Passo 2 (atrasa a saída $y(t - t_0)$):** na fórmula original de $y(t)$, troca **todo $t$** (dentro e fora de $x$, com parênteses!) por $(t - t_0)$.
>      - **Passo 3:** vê se o Passo 1 bate com o Passo 2. Igual $\implies$ **invariante**; diferente $\implies$ **variante no tempo**!
>    - **Aplicando em $y(t) = x(2t)$:**
>      - **Passo 1** *(só coloca $-t_0$ dentro de $x(2t)$)*: $\;x(2t - t_0)$.
>      - **Passo 2** *(troca $t$ por $(t - t_0)$ em $y(t) = x(2t)$)*: $\;y(t - t_0) = x\big(2(t - t_0)\big) = x(2t - 2t_0)$.
>      - **Passo 3:** $x(2t - t_0) \ne x(2t - 2t_0)$ $\implies$ **VARIANTE NO TEMPO**!
> 3. **Causalidade (Passado/Presente vs. Futuro) $\to$ NÃO CAUSAL (NÃO)**
>    - **Como provar em qualquer sistema:** para ser causal, a saída em **todo** instante $t$ só pode depender da entrada em instantes $\le t$. Para provar que **não é causal**, basta exibir **um único contraexemplo numérico $t$** que exija um instante futuro ($> t$)!
>    - **Aplicando em $y(t) = x(2t)$:** teste $t = 1$:
>      $$y(1) = x(2\cdot 1) = x(2)$$
>      Como o instante $2$ está no **futuro** de $1$ ($2 > 1$), o sistema precisa "adivinhar o futuro" $\implies$ **NÃO CAUSAL**! *(Mesmo que em $t = -1$ dê $x(-2)$ que é passado, falhou em $t = 1$, logo não é causal!)*
> 4. **Estabilidade BIBO (*Bounded-Input, Bounded-Output*) $\to$ ESTÁVEL BIBO (SIM)**
>    - **Como provar em qualquer sistema:** suponha uma entrada limitada qualquer ($\lvert x(t)\rvert \le M < \infty$ para todo $t \in \mathbb{R}$) e mostre que existe um teto finito $M_y$ tal que $\lvert y(t)\rvert \le M_y < \infty$. *(Para provar que é instável, basta exibir uma entrada limitada — ex. $x(t) = 1$ — cuja saída vá para $\infty$.)*
>    - **Aplicando em $y(t) = x(2t)$:** como $\lvert x(\tau)\rvert \le M$ para **todo** número real $\tau$, em particular para $\tau = 2t$:
>      $$\lvert y(t)\rvert = \lvert x(2t)\rvert \le M < \infty \qquad (\text{para todo } t \in \mathbb{R})$$
>      Comprimir o tempo (acelerar o sinal em 2x) nunca altera as alturas verticais $\implies$ **ESTÁVEL BIBO**!
>    *(Bônus — Memória: é **com memória**, pois $y(1) = x(2)$ depende de um instante diferente do atual $t = 1$.)*
> - **A) Incorreta:** diz invariante e causal (ambos falsos).
> - **B) Incorreta:** diz causal (falso, pois $y(1) = x(2)$ usa o futuro).
> - **C) Correta:** linear, variante no tempo, não causal e estável BIBO!
> - **D) Incorreta:** diz não linear (falso, satisfaz superposição).
> - **E) Incorreta:** diz instável BIBO (falso, $\lvert x(2t)\rvert \le M$).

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

> [!example]- Ver Resolução Passo a Passo e Análise (S4-Q3 — Em Câmera Lenta + Diagrama!)
> **Como enxergar a rede do enunciado:** $h_1[n]$ está em **série (cascata)** com o **paralelo** de $h_2[n]$ e $h_3[n]$:
>
> ```mermaid
> flowchart LR
>     X["x[n]"] --> H1["h1[n] = delta[n] - delta[n-1]"]
>     H1 --> SP((" "))
>     SP --> H2["h2[n] = u[n]"]
>     SP --> H3["h3[n] = delta[n-2]"]
>     H2 --> SUM["(+) Soma"]
>     H3 --> SUM
>     SUM --> Y["y[n]"]
> ```
>
> ---
>
> **Regras e atalhos usados (sem precisar fazer somatório!):**
> - **Paralelo = SOMA:**
>   $$h_p[n] = h_2[n] + h_3[n]$$
> - **Série (cascata) = CONVOLUÇÃO:**
>   $$h_{\text{eq}}[n] = h_1[n] \ast h_p[n]$$
> - **Atalho 1 — Convolução com impulso só desloca:**
>   - $f[n] \ast \delta[n] = f[n]$
>   - $f[n] \ast \delta[n - n_0] = f[n - n_0]$
>   - $\delta[n - a] \ast \delta[n - b] = \delta[n - (a + b)]$ *(soma os atrasos!)*
> - **Atalho 2 — Diferença de degraus vira impulso:**
>   - $u[n] - u[n - 1] = \delta[n]$ *(os $1$s de $n \ge 1$ se cancelam e sobra apenas o $1$ em $n = 0$!)*
>
> ---
>
> **Passo 1 — Reduzir o PARALELO (somar $h_2$ e $h_3$):**
> $$h_p[n] = h_2[n] + h_3[n] = u[n] + \delta[n - 2]$$
>
> **Passo 2 — Reduzir a SÉRIE (convoluir $h_1 \ast h_p$ pela distributiva):**
> $$h_{\text{eq}}[n] = \big(\delta[n] - \delta[n - 1]\big) \ast \big(u[n] + \delta[n - 2]\big)$$
>
> Abrindo os **4 termos do "chuveirinho"** um em cada linha (usando o Atalho 1):
> - **1º termo:** $\delta[n] \ast u[n] = \mathbf{u[n]}$
> - **2º termo:** $\delta[n] \ast \delta[n - 2] = \mathbf{\delta[n - 2]}$
> - **3º termo:** $-\delta[n - 1] \ast u[n] = \mathbf{-u[n - 1]}$
> - **4º termo:** $-\delta[n - 1] \ast \delta[n - 2] = \mathbf{-\delta[n - 3]}$ *(atrasos: $-1 - 2 = -3$)*
>
> **Passo 3 — Juntar os 4 termos e simplificar (usando o Atalho 2):**
> $$h_{\text{eq}}[n] = \underbrace{\big(u[n] - u[n - 1]\big)}_{=\,\delta[n]} + \delta[n - 2] - \delta[n - 3]$$
> $$h_{\text{eq}}[n] = \mathbf{\delta[n] + \delta[n - 2] - \delta[n - 3]}$$
>
> **Passo 4 — Classificar Causalidade e Estabilidade BIBO direto de $h_{\text{eq}}[n]$:**
> - **Amostras não nulas:** $h_{\text{eq}}[0] = +1$, $\;h_{\text{eq}}[2] = +1$, $\;h_{\text{eq}}[3] = -1$ *(todas as demais são $0$)*.
> - **Causalidade:** como $h_{\text{eq}}[n] = 0$ para todo $n < 0 \implies$ **CAUSAL!**
> - **Estabilidade BIBO** *(somar os módulos; lembre que $\lvert -1\rvert = +1$)*:
>   $$\sum_{n=-\infty}^{+\infty} \lvert h_{\text{eq}}[n]\rvert = \lvert +1\rvert + \lvert +1\rvert + \lvert -1\rvert = 1 + 1 + 1 = \mathbf{3} < \infty \implies \textbf{ESTÁVEL BIBO!}$$
>   *(Mesmo $h_2[n] = u[n]$ sendo instável sozinho, o diferenciador $h_1[n] = \delta[n] - \delta[n - 1]$ em série **cancelou** a cauda infinita do degrau!)*
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** esqueceu de simplificar $u[n] - u[n - 1] = \delta[n]$ (e classificou como instável por causa do $u[n]$).
> - **B) Incorreta:** acertou $h_{\text{eq}}[n]$, mas disse "não causal" (errado, pois $h_{\text{eq}}[n] = 0$ para todo $n < 0$!).
> - **C) Incorreta:** somou $h_1 + h_2 + h_3$ em vez de **convoluir** $h_1$ com o paralelo!
> - **D) Correta:** $h_{\text{eq}}[n] = \delta[n] + \delta[n - 2] - \delta[n - 3]$, causal e estável BIBO!
> - **E) Incorreta:** inverteu os sinais de $+\delta[n - 2]$ e $-\delta[n - 3]$.

---

- [x] **S4 — Questão 4 (2,5 pts | Unidade 3 — EDO + Entrada Cosseno em SLIT Real)**  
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

- [x] **S5 — Questão 1 (2,5 pts | Unidade 1 — Propriedades do Acumulador Discreto)**  
Considere o sistema acumulador discreto definido por $y[n] = \displaystyle\sum_{k=-\infty}^{n} x[k]$. Assinale a alternativa **correta** sobre suas propriedades:
- **A)** Sem memória, causal, linear, invariante no tempo e instável BIBO.
- **B)** Com memória, causal, linear, invariante no tempo e instável BIBO.
- **C)** Com memória, causal, linear, invariante no tempo e estável BIBO.
- **D)** Com memória, não causal, linear, invariante no tempo e instável BIBO.
- **E)** Com memória, causal, linear, variante no tempo e instável BIBO.

> [!success]- Conferir Apenas o Gabarito (S5-Q1)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S5-Q1 — Em Câmera Lenta!)
> **O que o acumulador faz:** em cada instante $n$, ele **soma todas as amostras que já chegaram até hoje** ($k \le n$):
> $$y[n] = \dots + x[n - 2] + x[n - 1] + x[n]$$
>
> ---
>
> **1. Memória $\to$ COM MEMÓRIA**
> - Para calcular $y[n]$, precisa guardar todos os valores passados ($x[n-1], x[n-2], \dots$), não usa apenas $x[n]$.
>
> **2. Causalidade $\to$ CAUSAL**
> - O somatório para em $k = n$ (usa apenas o passado e o presente $k \le n$, nunca olha para o futuro $k > n$).
>
> ---
>
> **3. Linearidade (Molde Mecânico de 3 Linhas) $\to$ LINEAR**
> - **Linha 1** *(troca $x[k]$ por $a\,x_1[k] + b\,x_2[k]$ dentro do somatório e separa a soma)*:
>   $$\sum_{k=-\infty}^{n} \big(a\,x_1[k] + b\,x_2[k]\big) = a\sum_{k=-\infty}^{n} x_1[k] + b\sum_{k=-\infty}^{n} x_2[k]$$
> - **Linha 2** *($a\cdot[y_1] + b\cdot[y_2]$)*:
>   $$a\sum_{k=-\infty}^{n} x_1[k] + b\sum_{k=-\infty}^{n} x_2[k]$$
> - **Linha 3:** Linha 1 $=$ Linha 2 letra por letra $\implies$ **LINEAR!**
>
> ---
>
> **4. Invariância no Tempo (Regra Direta em 3 Passos) $\to$ INVARIANTE NO TEMPO**
> - **Passo 1** *(atrasa só a entrada: troca $x[k]$ por $x[k - n_0]$; o limite superior $n$ não muda!)*:
>   $$y_1[n] = \sum_{k=-\infty}^{n} x[k - n_0]$$
> - **Passo 2** *(atrasa a saída $y[n - n_0]$: na fórmula original, troca $n$ por $n - n_0$)*:
>   $$y[n - n_0] = \sum_{k=-\infty}^{n - n_0} x[k]$$
> - **Passo 3 — Limpar o Passo 1 trocando $m = k - n_0$ (peça por peça!):**
>   *(Por que $m = k - n_0$? Porque no Passo 2 dentro de $x[\cdot]$ há uma letra só, e no Passo 1 há $k - n_0$ — então batizamos tudo que está lá dentro de $m$ e trocamos os **3 lugares** onde aparece $k$:)*
>   - **Lugar 1 (dentro de $x[\cdot]$):** $x[k - n_0]$ vira **$x[m]$**.
>   - **Lugar 2 (limite inferior $k = -\infty$):** $m = -\infty - n_0 = \mathbf{-\infty}$.
>   - **Lugar 3 (limite superior $k = n$):** $m = \mathbf{n - n_0}$.
>   - Montando o Passo 1 com os 3 pedaços trocados:
>     $$y_1[n] = \sum_{m=-\infty}^{n - n_0} x[m]$$
>   - Como $m$ é só o nome do contador (variável muda, igual ao $k$ do Passo 2!), **Passo 1 $=$ Passo 2** $\implies$ **INVARIANTE NO TEMPO!**
> - **Conferência com números ($n = 5$, $n_0 = 2$):**
>   - Passo 1 ($\sum_{k=-\infty}^{5} x[k - 2]$): para $k = 5, 4, 3, \dots$ dá $\dots + x[1] + x[2] + x[3]$.
>   - Passo 2 ($\sum_{k=-\infty}^{3} x[k]$): para $k = 3, 2, 1, \dots$ dá $\dots + x[1] + x[2] + x[3]$ *(exatamente os mesmos termos!)*.
>
> ---
>
> **5. Estabilidade BIBO (Testando com entrada limitada!) $\to$ INSTÁVEL BIBO**
> - **Passo 1 — Jogar uma entrada limitada:** escolha o degrau **$x[n] = u[n]$** (só vale $0$ ou $1$, então tem teto vertical $\lvert x[n]\rvert \le 1$).
> - **Passo 2 — Ver o que sai na mão:**
>   - Para $n < 0$: só soma zeros $\implies y[n] = 0$.
>   - Em $n = 0$: $y[0] = 1$.
>   - Em $n = 1$: $y[1] = 1 + 1 = 2$.
>   - Em $n = 2$: $y[2] = 1 + 1 + 1 = 3$.
>   - Em geral ($n \ge 0$): soma o número $1$ um total de $(n + 1)$ vezes:
>     $$y[n] = (n + 1)\,u[n]$$
> - **Passo 3 — Conferir se estoura verticalmente:**
>   - Em $n = 1000$, $y[1000] = 1001$; quando $n \to +\infty$, **$y[n] \to +\infty$**!
>   - Como uma entrada presa no teto $1$ gerou uma saída que sobe **sem teto vertical**, o sistema é **INSTÁVEL BIBO!**
> - *(Conferência bônus pela resposta ao impulso: com $x[n] = \delta[n]$, sai $h[n] = u[n]$, e $\sum_{n=0}^{+\infty} \lvert u[n]\rvert = 1 + 1 + 1 + \dots = \infty \implies$ instável!)*
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** diz "sem memória" (falso, depende de todo o passado $k \le n$).
> - **B) Correta:** com memória, causal, linear, invariante no tempo e instável BIBO!
> - **C) Incorreta:** diz "estável BIBO" (falso, com $x[n] = u[n]$ a saída vai para $+\infty$).
> - **D) Incorreta:** diz "não causal" (falso, só usa $k \le n$).
> - **E) Incorreta:** diz "variante no tempo" (falso, Passo 1 $=$ Passo 2!).

---

- [x] **S5 — Questão 2 (2,5 pts | Unidade 2 — Convolução Contínua de Dois Pulsos)**  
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

- [x] **S5 — Questão 3 (2,5 pts | Unidade 3 — DTFT Poucas Amostras + Saída Periódica)**  
Um SLIT discreto possui resposta ao impulso $h[-1] = 1$, $h[0] = 2$, $h[1] = 1$ ($0$ fora). Quando aplicamos na entrada um sinal periódico $x[n]$ de período $N = 4$ com coeficientes da Série de Fourier Discreta $a_0 = 1$, $a_1 = a_3 = \dfrac{1}{2}$ e $a_2 = 1$, quais são $H(e^{j\Omega})$ e os coeficientes $b_k$ ($k = 0, 1, 2, 3$) da saída $y[n]$?
- **A)** $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$; $\;b_0 = 4$, $b_1 = 1$, $b_2 = 0$, $b_3 = 1$
- **B)** $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$; $\;b_0 = 4$, $b_1 = 2$, $b_2 = 0$, $b_3 = 2$
- **C)** $H(e^{j\Omega}) = 2 + 2j\sin(\Omega)$; $\;b_0 = 2$, $b_1 = 1 + j$, $b_2 = 2$, $b_3 = 1 - j$
- **D)** $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$; $\;b_0 = 4$, $b_1 = 1$, $b_2 = 4$, $b_3 = 1$
- **E)** $H(e^{j\Omega}) = 2 + \cos(\Omega)$; $\;b_0 = 3$, $b_1 = 1$, $b_2 = 1$, $b_3 = 1$

> [!success]- Conferir Apenas o Gabarito (S5-Q3)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S5-Q3 — Explicação Completa!)
> **A visão geral (por que um passo precisa do outro — e de onde sai $b_k = a_k\cdot H(e^{jk\pi/2})$!):**
> - Pense em $H(e^{j\Omega})$ como um **equalizador de som**: para cada frequência $\Omega$, ele te diz **por quanto multiplicar o volume** daquela frequência!
> - Como a entrada $x[n]$ é periódica de período $N = 4$, ela é escrita pela Série de Fourier Discreta como uma soma de $4$ exponenciais puras (uma para cada $k = 0, 1, 2, 3$), com frequências $\Omega = k\Omega_0$:
>   $$x[n] = \sum_{k=0}^{3} a_k\,e^{j(k\Omega_0)n}$$
> - **A mágica das autofunções de um SLIT:** sempre que uma exponencial pura $e^{j\Omega n}$ entra num SLIT discreto, sai **a mesma exponencial** multiplicada pelo ganho do equalizador $H(e^{j\Omega})$:
>   $$e^{j\Omega n} \;\longrightarrow\; \boxed{\text{SLIT}} \;\longrightarrow\; H(e^{j\Omega})\cdot e^{j\Omega n}$$
> - Aplicando isso em cada um dos $4$ termos de $x[n]$ (onde a frequência do $k$-ésimo termo é $\Omega = k\Omega_0$):
>   $$y[n] = \sum_{k=0}^{3} \underbrace{\Big(a_k\cdot H(e^{jk\Omega_0})\Big)}_{=\,b_k}\,e^{j(k\Omega_0)n} \implies \mathbf{b_k = a_k\cdot H(e^{jk\Omega_0})}$$
> - **Por isso precisamos dos 3 passos em cadeia:**
>   - **Passo 1** acha a fórmula do equalizador **$H(e^{j\Omega})$**.
>   - **Passo 2** acha **$\Omega_0$** da entrada (para saber em quais frequências $k\Omega_0$ medir o equalizador!).
>   - **Passo 3** junta os dois na fórmula **$b_k = a_k\cdot H(e^{jk\Omega_0})$**!
>
> ---
>
> **Passo 1 — Achar a fórmula do equalizador $H(e^{j\Omega})$ (3 amostras, sem PG!):**
> Pela definição da DTFT / Resposta em Frequência:
> $$H(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} h[n]\,e^{-j\Omega n}$$
> Como só existem $3$ amostras não nulas ($h[-1] = 1$, $h[0] = 2$, $h[1] = 1$), abrimos termo a termo:
> - **$n = -1$:** $h[-1]\,e^{-j\Omega(-1)} = 1\cdot e^{+j\Omega}$ *(atenção: menos com menos vira **mais**!)*
> - **$n = 0$:** $h[0]\,e^{-j\Omega(0)} = 2\cdot e^0 = 2$
> - **$n = +1$:** $h[1]\,e^{-j\Omega(1)} = 1\cdot e^{-j\Omega}$
>
> Somando os $3$ termos e fechando por Euler ($e^{+j\Omega} + e^{-j\Omega} = 2\cos(\Omega)$):
> $$H(e^{j\Omega}) = 2 + \underbrace{\big(e^{+j\Omega} + e^{-j\Omega}\big)}_{=\,2\cos(\Omega)} = \mathbf{2 + 2\cos(\Omega)}$$
>
> ---
>
> **Passo 2 — Achar a frequência fundamental $\Omega_0$ da entrada (de onde saiu o $\frac{\pi}{2}$!):**
> Como a entrada $x[n]$ tem período $N = 4$, sua frequência fundamental é:
> $$\Omega_0 = \frac{2\pi}{N} = \frac{2\pi}{4} = \mathbf{\frac{\pi}{2}}\text{ rad/amostra}$$
> Logo, os $4$ termos da entrada ($k = 0, 1, 2, 3$) vivem nas frequências $\Omega = k\Omega_0 = \mathbf{k\dfrac{\pi}{2}}$ — por isso a fórmula da saída fica:
> $$b_k = a_k\cdot H\!\left(e^{jk\pi/2}\right)$$
>
> ---
>
> **Passo 3 — Calcular $b_0, b_1, b_2, b_3$ (substituindo $\Omega = k\frac{\pi}{2}$ em $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$):**
> *(Lembrando os valores dados no enunciado: $a_0 = 1$, $a_1 = \frac{1}{2}$, $a_2 = 1$ e $a_3 = \frac{1}{2}$.)*
>
> - **Para $k = 0$ ($\Omega = 0\cdot\frac{\pi}{2} = 0$):**
>   - Ganho do filtro: $H(e^{j0}) = 2 + 2\cos(0) = 2 + 2(1) = 4$
>   - Saída: $b_0 = a_0\cdot H(e^{j0}) = 1\cdot 4 = \mathbf{4}$
>
> - **Para $k = 1$ ($\Omega = 1\cdot\frac{\pi}{2} = \frac{\pi}{2}$):**
>   - Ganho do filtro: $H(e^{j\pi/2}) = 2 + 2\cos(\frac{\pi}{2}) = 2 + 2(0) = 2$
>   - Saída: $b_1 = a_1\cdot H(e^{j\pi/2}) = \frac{1}{2}\cdot 2 = \mathbf{1}$
>
> - **Para $k = 2$ ($\Omega = 2\cdot\frac{\pi}{2} = \pi$):**
>   - Ganho do filtro: $H(e^{j\pi}) = 2 + 2\cos(\pi) = 2 + 2(-1) = 0$ *(o filtro **zera** a alta frequência $\Omega = \pi$!)*
>   - Saída: $b_2 = a_2\cdot H(e^{j\pi}) = 1\cdot 0 = \mathbf{0}$
>
> - **Para $k = 3$ ($\Omega = 3\cdot\frac{\pi}{2} = \frac{3\pi}{2}$):**
>   - Ganho do filtro: $H(e^{j3\pi/2}) = 2 + 2\cos(\frac{3\pi}{2}) = 2 + 2(0) = 2$
>   - Saída: $b_3 = a_3\cdot H(e^{j3\pi/2}) = \frac{1}{2}\cdot 2 = \mathbf{1}$
>
> ---
>
> **Análise das alternativas:**
> - **A) Correta:** $H(e^{j\Omega}) = 2 + 2\cos(\Omega)$ e $b_0 = 4, b_1 = 1, b_2 = 0, b_3 = 1$.
> - **B) Incorreta:** colocou os próprios ganhos $H$ em $b_1 = 2$ e $b_3 = 2$, esquecendo de multiplicar por $a_1 = a_3 = \frac{1}{2}$!
> - **C) Incorreta:** fechou $e^{j\Omega} + e^{-j\Omega}$ em seno em vez de cosseno.
> - **D) Incorreta:** errou $\cos(\pi) = -1$ (usou $+1$ e achou $b_2 = 4$).
> - **E) Incorreta:** esqueceu o fator $2$ da fórmula de Euler ($e^{j\Omega} + e^{-j\Omega} = 2\cos\Omega$, não $\cos\Omega$).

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


---

# Simulado 6 — Par/Ímpar, Convolução Esquerda, Onda Quadrada e Blocos

- [x] **S6 — Questão 1 (2,5 pts | Unidade 1 — Decomposição Par/Ímpar e Energia)**  
Considere o pulso contínuo causal definido por $x(t) = 4$ para $0 < t < 2$ ($0$ fora desse intervalo). Decompondo $x(t)$ em sua parte par $x_e(t)$ e sua parte ímpar $x_o(t)$, determine $x_e(t)$, $x_o(t)$ e as energias totais $E_{x_e}$, $E_{x_o}$ e $E_x$:
- **A)** $x_e(t) = 4$ em $(-2, 2)$, $x_o(t) = 0$ e $E_{x_e} = E_x = 32$.
- **B)** $x_e(t) = 2$ em $(-2, 2)$; $x_o(t) = +2$ em $(0, 2)$ e $-2$ em $(-2, 0)$; com $E_{x_e} = 16$, $E_{x_o} = 16$ e $E_x = 32$.
- **C)** $x_e(t) = 2$ em $(-2, 2)$; $x_o(t) = +2$ em $(0, 2)$ e $-2$ em $(-2, 0)$; com $E_{x_e} = 8$, $E_{x_o} = 8$ e $E_x = 16$.
- **D)** $x_e(t) = 2$ em $(0, 2)$ e $-2$ em $(-2, 0)$; $x_o(t) = 2$ em $(-2, 2)$; com $E_{x_e} = 16$, $E_{x_o} = 16$ e $E_x = 32$.
- **E)** $x_e(t) = 2$ em $(-2, 2)$; $x_o(t) = +2$ em $(0, 2)$ e $-2$ em $(-2, 0)$; com $E_{x_e} = 16$, $E_{x_o} = -16$ e $E_x = 0$.

> [!success]- Conferir Apenas o Gabarito (S6-Q1)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S6-Q1)
> 1. **Escrever $x(-t)$:** rebatendo $(0, 2)$, temos $x(-t) = 4$ para $-2 < t < 0$ ($0$ fora).
> 2. **Parte par $x_e(t) = \dfrac{x(t) + x(-t)}{2}$:** vale $\frac{0 + 4}{2} = 2$ em $(-2, 0)$ e $\frac{4 + 0}{2} = 2$ em $(0, 2)$ $\implies x_e(t) = 2$ em $(-2, 2)$.
> 3. **Parte ímpar $x_o(t) = \dfrac{x(t) - x(-t)}{2}$:** vale $\frac{0 - 4}{2} = -2$ em $(-2, 0)$ e $\frac{4 - 0}{2} = +2$ em $(0, 2)$.
> 4. **Energias** (lembre de elevar ao quadrado — energia **nunca** é negativa!):
>    $$E_x = \int_{0}^{2} 4^2\,dt = 16\cdot 2 = \mathbf{32}, \qquad E_{x_e} = \int_{-2}^{2} 2^2\,dt = 4\cdot 4 = \mathbf{16}, \qquad E_{x_o} = \int_{-2}^{0}(-2)^2\,dt + \int_{0}^{2} 2^2\,dt = 8 + 8 = \mathbf{16}$$
>    Conferindo a ortogonalidade: $E_{x_e} + E_{x_o} = 16 + 16 = 32 = E_x$!
> - **A) Incorreta:** ignorou a parte ímpar (se $x_o = 0$, o sinal seria par, mas $x(t)$ só existe em $t > 0$!).
> - **B) Correta:** expressões de $x_e$, $x_o$ e todas as energias exatas.
> - **C) Incorreta:** esqueceu o quadrado na integral da energia ($4\cdot 2 = 8$ em vez de $16$).
> - **D) Incorreta:** trocou a definição de parte par com parte ímpar!
> - **E) Incorreta:** atribuiu energia negativa a $x_o(t)$ (impossível pois $\lvert x_o(t)\rvert^2 \ge 0$!).

---

- [x] **S6 — Questão 2 (2,5 pts | Unidade 2 — Convolução Discreta Exponencial à Esquerda $\times$ Degrau)**  
Um SLIT discreto recebe a entrada $x[n] = 2^n\,u[-n]$ e possui resposta ao impulso $h[n] = u[n - 1]$. Determine a expressão analítica completa de $y[n] = x[n] \ast h[n]$ para todos os valores de $n$:
- **A)** $y[n] = \begin{cases} 2^{n-1}, & n \le 1 \\ 2, & n > 1 \end{cases}$
- **B)** $y[n] = \begin{cases} 2^{n}, & n \le 0 \\ 1, & n > 0 \end{cases}$
- **C)** $y[n] = \begin{cases} 2^{n}, & n \le 1 \\ 2, & n > 1 \end{cases}$
- **D)** $y[n] = \begin{cases} 0, & n < 1 \\ 2 - 2^{-n}, & n \ge 1 \end{cases}$
- **E)** $y[n] = \begin{cases} 2^{n+1}, & n \le 1 \\ 4, & n > 1 \end{cases}$

> [!success]- Conferir Apenas o Gabarito (S6-Q2)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S6-Q2 — Com Fórmulas Gerais de PG Infinita!)
> **Regra universal de qualquer PG infinita convergente:**
> $$\text{Soma} = \frac{\text{primeiro (maior) termo}}{1 - \text{razão de decaimento}} \qquad (\text{com } \lvert\text{razão de decaimento}\rvert < 1)$$
> - **Indo para a DIREITA** ($k$ de $a$ até $+\infty$, com $\lvert r\rvert < 1$):
>   $$\sum_{k=a}^{+\infty} r^k = \frac{r^a}{1 - r}$$
> - **Indo para a ESQUERDA** ($k$ de $-\infty$ até $b$, com $\lvert r\rvert > 1$ — os termos diminuem multiplicando por $1/r$!):
>   $$\sum_{k=-\infty}^{b} r^k = \frac{r^b}{1 - 1/r} = \frac{r^{b+1}}{r - 1}$$
>
> ---
>
> **Passo 1 — Montar a soma de convolução:**
> $$y[n] = \sum_{k=-\infty}^{+\infty} 2^k\,u[-k]\,u[n - k - 1]$$
>
> **Passo 2 — Achar os limites de $k$ pelos dois degraus:**
> - Do $u[-k]$: $-k \ge 0 \implies \mathbf{k \le 0}$
> - Do $u[n - k - 1]$: $n - k - 1 \ge 0 \implies \mathbf{k \le n - 1}$
> - Como **ambos** impõem limites superiores, $k$ vai de $-\infty$ até o **menor** dos dois tetos: $\min(0,\; n - 1)$!
>
> **Passo 3 — Aplicar a PG infinita à esquerda ($r = 2$):**
> $$\sum_{k=-\infty}^{b} 2^k = \frac{2^b}{1 - 1/2} = \frac{2^{b+1}}{2 - 1} = \mathbf{2^{b+1}}$$
>
> - **Região 1 ($n - 1 \le 0 \iff n \le 1$):** o teto mais apertado é $b = n - 1$:
>   $$y[n] = 2^{(n - 1) + 1} = \mathbf{2^n}$$
> - **Região 2 ($n - 1 > 0 \iff n > 1$):** o teto mais apertado é $b = 0$:
>   $$y[n] = 2^{0 + 1} = \mathbf{2}$$
> - **Conferência na fronteira ($n = 1$):** pela Região 1, $2^1 = 2$ — empata perfeitamente com a Região 2!
>
> ---
>
> **Análise das alternativas:**
> - **A) e E) Incorretas:** erram o fator $2$ da divisão por $1 - \frac{1}{2} = \frac{1}{2}$ (em $n = 1$, $y[1] = \sum_{k=-\infty}^{0} 2^k = 1 + \frac{1}{2} + \frac{1}{4} + \dots = 2$, nem $1$ nem $4$!).
> - **B) Incorreta:** deslocou a fronteira para $n = 0$ e errou a soma total ($1$ em vez de $2$).
> - **C) Correta:** $2^n$ para $n \le 1$ e $2$ para $n > 1$.
> - **D) Incorreta:** achou erroneamente que a saída zera para $n < 1$ (mas $x[n]$ existe até $-\infty$!).

---

- [x] **S6 — Questão 3 (2,5 pts | Unidade 3 — Integral da Série de Fourier de Onda Quadrada)**  
Considere o sinal contínuo periódico $x(t)$ de período fundamental $T_0 = 4\text{ s}$ ($\omega_0 = \frac{\pi}{2}\text{ rad/s}$) definido num período por:
$$x(t) = \begin{cases} +1, & 0 \le t < 2 \\ -1, & 2 \le t < 4 \end{cases}$$
Determine os coeficientes $a_k$ da Série Exponencial de Fourier de $x(t)$:
- **A)** $a_0 = 0$; para $k \ne 0$: $a_k = \dfrac{2}{jk\pi} = -\dfrac{2j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.
- **B)** $a_0 = 0$; para $k \ne 0$: $a_k = \dfrac{2}{jk\pi} = -\dfrac{2j}{k\pi}$ se $k$ for **par**, e $a_k = 0$ se $k$ for **ímpar**.
- **C)** $a_0 = \dfrac{1}{2}$; para $k \ne 0$: $a_k = -\dfrac{2j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.
- **D)** $a_0 = 0$; para $k \ne 0$: $a_k = +\dfrac{2j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.
- **E)** $a_0 = 0$; para $k \ne 0$: $a_k = -\dfrac{4j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.

> [!success]- Conferir Apenas o Gabarito (S6-Q3)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S6-Q3 — Sinais em Câmera Lenta!)
> **Passo 1 — Valor médio ($k = 0$):**
> $$a_0 = \frac{1}{4}\left(\int_{0}^{2} (+1)\,dt + \int_{2}^{4} (-1)\,dt\right) = \frac{2 - 2}{4} = \mathbf{0}$$
>
> ---
>
> **Passo 2 — Integral de $a_k$ para $k \ne 0$ (sem pular nenhum sinal!):**
> Como $T_0 = 4$, temos $\omega_0 = \dfrac{2\pi}{4} = \dfrac{\pi}{2}$.
>
> - **2A. Separar nos 2 trechos e puxar o sinal de menos de $(-1)$ para fora da 2ª integral:**
>   $$a_k = \frac{1}{4}\left[\int_{0}^{2} (+1)\,e^{-jk\frac{\pi}{2}t}\,dt + \int_{2}^{4} (-1)\,e^{-jk\frac{\pi}{2}t}\,dt\right]$$
>   $$a_k = \frac{1}{4}\left[\int_{0}^{2} e^{-jk\frac{\pi}{2}t}\,dt \;-\; \int_{2}^{4} e^{-jk\frac{\pi}{2}t}\,dt\right]$$
>
> - **2B. Integrar cada exponencial** *(regra $\int e^{c\,t}\,dt = \frac{e^{c\,t}}{c}$ com $c = -jk\frac{\pi}{2}$)*:
>   $$a_k = \frac{1}{4}\left(\left[\frac{e^{-jk\frac{\pi}{2}t}}{-jk\frac{\pi}{2}}\right]_{0}^{2} \;-\; \left[\frac{e^{-jk\frac{\pi}{2}t}}{-jk\frac{\pi}{2}}\right]_{2}^{4}\right)$$
>
> - **2C. Puxar o denominador comum $-jk\frac{\pi}{2}$ para fora e multiplicar pelo $4$:**
>   - Conta do denominador: $4 \cdot \left(-jk\dfrac{\pi}{2}\right) = \dfrac{-4jk\pi}{2} = \mathbf{-2jk\pi}$.
>   $$a_k = \frac{1}{-2jk\pi}\left(\Big[e^{-jk\frac{\pi}{2}t}\Big]_{0}^{2} \;-\; \Big[e^{-jk\frac{\pi}{2}t}\Big]_{2}^{4}\right)$$
>
> - **2D. Substituir os limites (use parênteses no 2º bloco por causa do sinal de menos!):**
>   - **1º bloco ($t = 2$ menos $t = 0$):** $\;e^{-jk\frac{\pi}{2}\cdot 2} - e^{0} = \big(e^{-jk\pi} - 1\big)$
>   - **2º bloco ($t = 4$ menos $t = 2$):** $\;e^{-jk\frac{\pi}{2}\cdot 4} - e^{-jk\frac{\pi}{2}\cdot 2} = \big(e^{-j2k\pi} - e^{-jk\pi}\big)$
>   $$a_k = \frac{1}{-2jk\pi}\Big[\big(e^{-jk\pi} - 1\big) \;-\; \big(e^{-j2k\pi} - e^{-jk\pi}\big)\Big]$$
>
> - **2E. Trocar as exponenciais de $\pi$ e distribuir o sinal de menos com cuidado:**
>   - Lembrando de Euler: **$e^{-j2k\pi} = +1$** *(volta inteira)* e **$e^{-jk\pi} = (-1)^k$**.
>   - Substituindo dentro do colchete:
>     $$\big((-1)^k - 1\big) \;-\; \big(1 - (-1)^k\big)$$
>   - Distribuindo o sinal de menos no 2º parêntese *(atenção: $-(+1) = -1$ e $-(-(-1)^k) = +(-1)^k$!)*:
>     $$= (-1)^k - 1 - 1 + (-1)^k = 2(-1)^k - 2 = 2\big((-1)^k - 1\big)$$
>
> - **2F. Cortar o $2$ e subir o sinal de menos do denominador para o numerador:**
>   $$a_k = \frac{2\big((-1)^k - 1\big)}{-2jk\pi} = \frac{(-1)^k - 1}{-jk\pi}$$
>   Jogando o sinal de menos para cima *(inverte a subtração: $-\big((-1)^k - 1\big) = 1 - (-1)^k$!)*:
>   $$a_k = \mathbf{\frac{1 - (-1)^k}{jk\pi}}$$
>
> ---
>
> **Passo 3 — Separar $k$ par vs. $k$ ímpar (lembrando $\frac{1}{j} = -j$):**
> - **$k$ par** ($k = \pm 2, \pm 4, \dots$): $(-1)^k = +1 \implies a_k = \dfrac{1 - 1}{jk\pi} = \mathbf{0}$.
> - **$k$ ímpar** ($k = \pm 1, \pm 3, \dots$): $(-1)^k = -1 \implies a_k = \dfrac{1 - (-1)}{jk\pi} = \dfrac{2}{jk\pi} = \mathbf{-\dfrac{2j}{k\pi}}$.
>
> ---
>
> **Análise das alternativas:**
> - **A) Correta:** todos os valores e sinais exatos (conferência física: como $x(t)$ é ímpar e real, os $a_k$ são imaginários puros, e para $k = \pm 1$ dá $\frac{4}{\pi}\sin(\frac{\pi}{2}t)$, que é **positivo** em $(0, 2)$!).
> - **B) Incorreta:** inverteu $k$ par com $k$ ímpar.
> - **C) Incorreta:** errou $a_0$ ($0$, não $\frac{1}{2}$).
> - **D) Incorreta:** errou o sinal de $\frac{1}{j} = -j$ (daria $-\frac{4}{\pi}\sin(\frac{\pi}{2}t)$, negativo em $(0, 2)$!).
> - **E) Incorreta:** esqueceu de cortar o fator $2$ do numerador com o $2$ de $-2jk\pi$.

---

- [ ] **S6 — Questão 4 (2,5 pts | Unidade 2 — Diagramas em Blocos: Forma Direta I vs. Forma Direta II)**  
Considere o SLIT discreto causal descrito pela equação de diferenças:
$$y[n] - \frac{1}{2}y[n - 1] + \frac{1}{4}y[n - 2] = 3x[n] - 2x[n - 1]$$
Comparando as realizações em diagrama de blocos na **Forma Direta I** e na **Forma Direta II (canônica)**, assinale a alternativa **correta**:
- **A)** A Forma Direta I utiliza $2$ atrasadores e a Forma Direta II utiliza $3$ atrasadores.
- **B)** A Forma Direta I utiliza $3$ atrasadores; a Forma Direta II utiliza $2$ atrasadores e obedece a $w[n] = x[n] - \frac{1}{2}w[n - 1] + \frac{1}{4}w[n - 2]$ e $y[n] = 3w[n] - 2w[n - 1]$.
- **C)** A Forma Direta I utiliza $3$ atrasadores; a Forma Direta II utiliza $2$ atrasadores e obedece a $w[n] = 3x[n] - 2x[n - 1]$ e $y[n] = w[n] + \frac{1}{2}y[n - 1] - \frac{1}{4}y[n - 2]$.
- **D)** A Forma Direta I utiliza $3$ atrasadores; a Forma Direta II utiliza $2$ atrasadores e obedece a $w[n] = x[n] + \frac{1}{2}w[n - 1] - \frac{1}{4}w[n - 2]$ e $y[n] = 3w[n] - 2w[n - 1]$.
- **E)** Ambas as formas utilizam exatamente $2$ atrasadores, diferindo apenas na ordem de soma dos coeficientes.

> [!success]- Conferir Apenas o Gabarito (S6-Q4)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S6-Q4)
> 1. **Isolar $y[n]$ (atenção à troca de sinal dos termos realimentados!):**
>    $$y[n] = 3x[n] - 2x[n - 1] + \frac{1}{2}y[n - 1] - \frac{1}{4}y[n - 2]$$
> 2. **Contar atrasadores:** maior atraso em $x$ é $M = 1$; maior atraso em $y$ é $N = 2$.
>    - **Forma Direta I:** $M + N = 1 + 2 = \mathbf{3}$ atrasadores (1 para $x[n-1]$ e 2 para $y[n-1], y[n-2]$).
>    - **Forma Direta II (canônica):** $\max(M, N) = \max(1, 2) = \mathbf{2}$ atrasadores!
> 3. **Equações da Forma Direta II** (coloca a parte recursiva primeiro usando $w[n]$, depois a parte direta):
>    $$w[n] = x[n] + \frac{1}{2}w[n - 1] - \frac{1}{4}w[n - 2] \qquad\text{e}\qquad y[n] = 3w[n] - 2w[n - 1]$$
> - **A) e E) Incorretas:** erram a contagem de atrasadores ($3$ na Direta I vs. $2$ na Direta II).
> - **B) Incorreta:** esqueceu de inverter os sinais $-\frac{1}{2}$ e $+\frac{1}{4}$ ao isolar $y[n]$ (e $w[n]$)!
> - **C) Incorreta:** escreveu as equações da **Forma Direta I**, não da Forma Direta II!
> - **D) Correta:** contagens de memória e equações da Forma Direta II 100% exatas.

---

# Simulado 7 — Transformações, Exponenciais, Cossenos e Passa-Altas

- [x] **S7 — Questão 1 (2,5 pts | Unidade 1 — Peneiragem do Impulso + Transformação $x(2t - 4)$)**  
Resolva os dois itens abaixo:
- **(I)** Calcule o valor da integral $I = \displaystyle\int_{-\infty}^{+\infty} (t^2 + 3t + 1)\,\delta(t - 2)\,dt$.
- **(II)** Se um sinal contínuo $x(t)$ é não nulo exatamente no intervalo $0 \le t \le 4$, em qual intervalo de $t$ o sinal transformado $y(t) = x(2t - 4)$ é não nulo?

Assinale a alternativa **correta**:
- **A)** $I = 11$ e $2 \le t \le 4$.
- **B)** $I = 11$ e $4 \le t \le 6$.
- **C)** $I = -1$ e $2 \le t \le 4$.
- **D)** $I = 11$ e $-2 \le t \le 0$.
- **E)** $I = 1$ e $2 \le t \le 4$.

> [!success]- Conferir Apenas o Gabarito (S7-Q1)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S7-Q1)
> - **(I) Propriedade da peneiragem:** $\delta(t - 2)$ dispara em $t = 2$, logo basta avaliar o polinômio em $t = 2$:
>   $$I = 2^2 + 3(2) + 1 = 4 + 6 + 1 = \mathbf{11}$$
> - **(II) Método da inequação em $y(t) = x(2t - 4)$:** exigimos que o argumento $2t - 4$ esteja dentro do suporte $[0, 4]$:
>   $$0 \le 2t - 4 \le 4 \;\xRightarrow{+4}\; 4 \le 2t \le 8 \;\xRightarrow{\div 2}\; \mathbf{2 \le t \le 4}$$
>   *(Confira a largura: original era $4$; comprimida por $2$, vira $4/2 = 2$, exatamente $4 - 2 = 2$!)*
> - **A) Correta.**
> - **B) Incorreta:** comprimiu primeiro ($[0,2]$) e depois somou $+4$ (erro clássico de ordem!).
> - **C) Incorreta:** avaliou o polinômio em $t = -2$ em vez de $t = +2$.
> - **D) Incorreta:** errou o sinal do deslocamento ($2t + 4$ em vez de $2t - 4$).
> - **E) Incorreta:** avaliou em $t = 0$.

---

- [x] **S7 — Questão 2 (2,5 pts | Unidade 2 — Convolução Contínua de Duas Exponenciais Causais)**  
Um SLIT contínuo possui resposta ao impulso $h(t) = e^{-3t}u(t)$ e recebe a entrada $x(t) = e^{-t}u(t)$. Determine a expressão analítica de $y(t) = x(t) \ast h(t)$:
- **A)** $y(t) = \dfrac{1}{2}\big(e^{-3t} - e^{-t}\big)u(t)$
- **B)** $y(t) = \dfrac{1}{4}\big(e^{-t} - e^{-3t}\big)u(t)$
- **C)** $y(t) = \big(e^{-t} - e^{-3t}\big)u(t)$
- **D)** $y(t) = \dfrac{1}{2}\big(e^{-t} - e^{-3t}\big)u(t)$
- **E)** $y(t) = \dfrac{1}{2}\big(e^{-t} + e^{-3t}\big)u(t)$

> [!success]- Conferir Apenas o Gabarito (S7-Q2)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S7-Q2)
> 1. **Condições dos degraus em $y(t) = \int_{-\infty}^{+\infty} e^{-\tau}u(\tau)\,e^{-3(t - \tau)}u(t - \tau)\,d\tau$:**
>    $\tau \ge 0$ e $t - \tau \ge 0 \iff 0 \le \tau \le t$ (existe para $t \ge 0$, fator $u(t)$).
> 2. **Resolver a integral** (puxando $e^{-3t}$ para fora e juntando $e^{-\tau}e^{+3\tau} = e^{2\tau}$):
>    $$y(t) = e^{-3t}\left(\int_{0}^{t} e^{2\tau}\,d\tau\right)u(t) = e^{-3t}\left[\frac{e^{2\tau}}{2}\right]_{0}^{t} u(t) = \frac{e^{-3t}(e^{2t} - 1)}{2}u(t) = \mathbf{\frac{1}{2}\big(e^{-t} - e^{-3t}\big)u(t)}$$
> - **A) Incorreta:** sinal invertido (daria saída **negativa** para $t > 0$, impossível pois $x \ge 0$ e $h \ge 0$!).
> - **B) e C) Incorretas:** erram o denominador da integral ($\int e^{2\tau}d\tau = \frac{1}{2}e^{2\tau}$, pois $3 - 1 = 2$, não $4$ nem $1$!).
> - **D) Correta:** contínua em $t = 0$ ($y(0) = 0$) e positiva para $t > 0$.
> - **E) Incorreta:** descontínua em $t = 0$ (daria $y(0^+) = 1 \ne 0$!).

---

- [x] **S7 — Questão 3 (2,5 pts | Unidade 3 — Converter Coeficientes $a_k$ em Soma de Cossenos)**  
Um sinal contínuo periódico real $x(t)$ tem período fundamental $T_0 = 6\text{ s}$ e seus únicos coeficientes não nulos da Série Exponencial de Fourier são:
$$a_0 = 3, \qquad a_1 = a_{-1}^{\ast} = 2j, \qquad a_2 = a_{-2} = -2$$
Expresse $x(t)$ na forma trigonométrica compacta $x(t) = A_0 + \displaystyle\sum_{k \ge 1} A_k\cos(\omega_k t + \phi_k)$ (com $A_k > 0$):
- **A)** $x(t) = 6 + 4\cos\!\left(\dfrac{\pi}{3}t + \dfrac{\pi}{2}\right) + 4\cos\!\left(\dfrac{2\pi}{3}t + \pi\right)$
- **B)** $x(t) = 3 + 2\cos\!\left(\dfrac{\pi}{3}t + \dfrac{\pi}{2}\right) + 2\cos\!\left(\dfrac{2\pi}{3}t + \pi\right)$
- **C)** $x(t) = 3 + 4\cos\!\left(\dfrac{\pi}{3}t - \dfrac{\pi}{2}\right) + 4\cos\!\left(\dfrac{2\pi}{3}t + \pi\right)$
- **D)** $x(t) = 3 + 4\cos\!\left(\dfrac{\pi}{3}t + \dfrac{\pi}{2}\right) + 4\cos\!\left(\dfrac{2\pi}{3}t\right)$
- **E)** $x(t) = 3 + 4\cos\!\left(\dfrac{\pi}{3}t + \dfrac{\pi}{2}\right) + 4\cos\!\left(\dfrac{2\pi}{3}t + \pi\right)$

> [!success]- Conferir Apenas o Gabarito (S7-Q3)
> **Alternativa E**.

> [!example]- Ver Resolução Passo a Passo e Análise (S7-Q3)
> 1. **Frequência fundamental:** $\omega_0 = \dfrac{2\pi}{6} = \dfrac{\pi}{3}\text{ rad/s}$.
> 2. **Componente DC ($k = 0$):** $A_0 = a_0 = \mathbf{3}$ (não multiplica por $2$!).
> 3. **Par $k = \pm 1$:** $a_1 = +2j = 2\,e^{+j\pi/2}$ (logo $\lvert a_1\rvert = 2$ e $\phi_1 = +\frac{\pi}{2}$):
>    $$A_1 = 2\lvert a_1\rvert = 4, \qquad \omega_1 = \frac{\pi}{3}, \qquad \phi_1 = +\frac{\pi}{2} \implies 4\cos\!\left(\frac{\pi}{3}t + \frac{\pi}{2}\right)$$
> 4. **Par $k = \pm 2$:** $a_2 = -2 = 2\,e^{j\pi}$ (módulo $2$, fase $\pi$ pois é real **negativo**!):
>    $$A_2 = 2\lvert a_2\rvert = 4, \qquad \omega_2 = \frac{2\pi}{3}, \qquad \phi_2 = \pi \implies 4\cos\!\left(\frac{2\pi}{3}t + \pi\right)$$
> - **A) Incorreta:** multiplicou indevidamente o termo DC $a_0$ por $2$ ($6$ em vez de $3$).
> - **B) Incorreta:** esqueceu o fator $2$ em $A_k = 2\lvert a_k\rvert$!
> - **C) Incorreta:** errou o sinal da fase de $a_1 = +2j$ ($-\frac{\pi}{2}$ em vez de $+\frac{\pi}{2}$).
> - **D) Incorreta:** esqueceu a fase $\pi$ do coeficiente real negativo $a_2 = -2$.
> - **E) Correta.**

---

- [ ] **S7 — Questão 4 (2,5 pts | Unidade 3 — DTFT do Filtro Diferenciador / Passa-Altas)**  
Um SLIT discreto possui resposta ao impulso $h[n] = \delta[n] - \delta[n - 1]$ (primeira diferença / diferenciador discreto). Determine sua resposta em frequência $H(e^{j\Omega})$, sua magnitude $\lvert H(e^{j\Omega})\rvert$ e sua classificação como filtro em $[-\pi, +\pi]$:
- **A)** $H(e^{j\Omega}) = 2e^{-j\Omega/2}\cos(\Omega/2)$, $\;\lvert H(e^{j\Omega})\rvert = 2\lvert\cos(\Omega/2)\rvert$ — filtro **passa-baixas**.
- **B)** $H(e^{j\Omega}) = 2j\,e^{-j\Omega/2}\sin(\Omega/2)$, $\;\lvert H(e^{j\Omega})\rvert = 2\lvert\sin(\Omega/2)\rvert$ — filtro **passa-altas** (zera em $\Omega = 0$ e tem pico $2$ em $\Omega = \pm\pi$).
- **C)** $H(e^{j\Omega}) = 2j\,e^{+j\Omega/2}\sin(\Omega/2)$, $\;\lvert H(e^{j\Omega})\rvert = 2\lvert\sin(\Omega/2)\rvert$ — filtro **passa-altas**.
- **D)** $H(e^{j\Omega}) = 2j\,e^{-j\Omega/2}\sin(\Omega/2)$, $\;\lvert H(e^{j\Omega})\rvert = 2\lvert\sin(\Omega/2)\rvert$ — filtro **passa-baixas**.
- **E)** $H(e^{j\Omega}) = 2j\sin(\Omega)$, $\;\lvert H(e^{j\Omega})\rvert = 2\lvert\sin(\Omega)\rvert$ — filtro **passa-faixa** (pico em $\Omega = \pm\frac{\pi}{2}$).

> [!success]- Conferir Apenas o Gabarito (S7-Q4)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S7-Q4)
> 1. **DTFT direta (2 amostras):** $H(e^{j\Omega}) = 1\cdot e^{-j\Omega\cdot 0} - 1\cdot e^{-j\Omega\cdot 1} = 1 - e^{-j\Omega}$.
> 2. **Macete da metade do expoente:**
>    $$H(e^{j\Omega}) = e^{-j\Omega/2}\big(e^{+j\Omega/2} - e^{-j\Omega/2}\big) = \mathbf{2j\,e^{-j\Omega/2}\sin(\Omega/2)}$$
> 3. **Magnitude e tipo de filtro:** como $\lvert j\rvert = 1$ e $\lvert e^{-j\Omega/2}\rvert = 1$, temos $\lvert H(e^{j\Omega})\rvert = \mathbf{2\lvert\sin(\Omega/2)\rvert}$.
>    - Em $\Omega = 0$ (baixa frequência / DC): $\lvert H(e^{j0})\rvert = 2\sin(0) = \mathbf{0}$ (bloqueia constantes!).
>    - Em $\Omega = \pm\pi$ (máxima frequência discreta): $\lvert H(e^{\pm j\pi})\rvert = 2\lvert\sin(\pm\pi/2)\rvert = \mathbf{2}$ (ganho máximo!).
>    Logo, trata-se de um **filtro passa-altas**!
> - **A) Incorreta:** fórmula do filtro somador $\delta[n] + \delta[n - 1]$, não do diferenciador!
> - **B) Correta.**
> - **C) Incorreta:** sinal errado na fase exponencial ($+j\Omega/2$ em vez de $-j\Omega/2$).
> - **D) Incorreta:** trocou passa-altas por passa-baixas!
> - **E) Incorreta:** fórmula de $\delta[n + 1] - \delta[n - 1]$, não de $\delta[n] - \delta[n - 1]$.

---

# Simulado 8 — Conceitos A/D, BIBO Contínuo, CTFT e Parseval

- [ ] **S8 — Questão 1 (2,5 pts | Unidade 1 — Contínuo/Discreto, Analógico/Digital e Energia/Potência)**  
Analise as quatro afirmações abaixo sobre fundamentos de sinais:
- **(I)** Um sinal de tempo discreto é necessariamente um sinal digital, pois seu eixo do tempo assume apenas valores inteiros.
- **(II)** Um sinal logo após passar apenas por um amostrador (antes da quantização) é de tempo discreto com amplitude analógica.
- **(III)** Todo sinal de energia ($0 < E_\infty < \infty$) possui potência média nula ($P_\infty = 0$).
- **(IV)** Um sinal periódico não nulo (como $x(t) = 5\cos(10t)$) é um sinal de potência ($E_\infty = \infty$ e $0 < P_\infty < \infty$).

Assinale a alternativa que indica **todas** as afirmações corretas:
- **A)** Apenas (I) e (III).
- **B)** Apenas (II) e (IV).
- **C)** Apenas (II), (III) e (IV).
- **D)** Apenas (I), (III) e (IV).
- **E)** Todas: (I), (II), (III) e (IV).

> [!success]- Conferir Apenas o Gabarito (S8-Q1)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S8-Q1)
> - **(I) FALSA:** tempo contínuo/discreto refere-se ao **eixo horizontal (tempo)**, enquanto analógico/digital refere-se ao **eixo vertical (amplitude quantizada)** — são conceitos independentes!
> - **(II) VERDADEIRA:** a amostragem discretiza o tempo, mas antes da quantização a amplitude continua podendo assumir infinitos valores reais (analógica).
> - **(III) VERDADEIRA:** se $E_\infty$ é finita, então $P_\infty = \lim_{T\to\infty}\frac{E_T}{2T} = \frac{E_\infty}{\infty} = 0$.
> - **(IV) VERDADEIRA:** uma senoide eterna acumula energia infinita ($E_\infty = \infty$), mas possui potência média finita ($P_\infty = A^2/2 = 25/2 = 12{,}5$).
> - Logo, apenas **(II), (III) e (IV)** são verdadeiras $\implies$ **Alternativa C**!

---

- [ ] **S8 — Questão 2 (2,5 pts | Unidade 2 — Causalidade e Estabilidade BIBO em 3 SLITs Contínuos)**  
Considere três sistemas SLIT contínuos com as seguintes respostas ao impulso:
$$h_1(t) = e^{-4t}u(t - 2), \qquad h_2(t) = e^{2t}u(1 - t), \qquad h_3(t) = e^{2t}u(t - 1)$$
Assinale a alternativa que classifica **corretamente** os três sistemas quanto à causalidade e à estabilidade BIBO:
- **A)** $S_1$: causal e estável; $S_2$: não causal e instável; $S_3$: causal e instável.
- **B)** $S_1$: não causal e estável; $S_2$: não causal e estável; $S_3$: causal e instável.
- **C)** $S_1$: causal e estável; $S_2$: causal e estável; $S_3$: causal e instável.
- **D)** $S_1$: causal e estável; $S_2$: não causal e estável; $S_3$: causal e estável.
- **E)** $S_1$: causal e estável; $S_2$: não causal e estável; $S_3$: causal e instável.

> [!success]- Conferir Apenas o Gabarito (S8-Q2)
> **Alternativa E**.

> [!example]- Ver Resolução Passo a Passo e Análise (S8-Q2)
> - **$S_1$: $h_1(t) = e^{-4t}u(t - 2)$:**
>   - Suporte: $t \ge 2$ (zero para todo $t < 0$) $\implies$ **CAUSAL**.
>   - Integral: $\int_{2}^{+\infty} e^{-4t}\,dt = \frac{e^{-8}}{4} < \infty \implies$ **ESTÁVEL**.
> - **$S_2$: $h_2(t) = e^{2t}u(1 - t)$:**
>   - Suporte: $1 - t \ge 0 \iff t \le 1$ (existe para $t < 0$!) $\implies$ **NÃO CAUSAL**.
>   - Integral (atenção — exponencial à esquerda!): $\int_{-\infty}^{1} e^{2t}\,dt = \left[\frac{e^{2t}}{2}\right]_{-\infty}^{1} = \frac{e^2 - 0}{2} = \frac{e^2}{2} < \infty \implies$ **ESTÁVEL!**
> - **$S_3$: $h_3(t) = e^{2t}u(t - 1)$:**
>   - Suporte: $t \ge 1$ (zero para todo $t < 0$) $\implies$ **CAUSAL**.
>   - Integral: $\int_{1}^{+\infty} e^{2t}\,dt = \infty \implies$ **INSTÁVEL!**
> - **E) Correta!** Todas as demais erram pelo menos uma classificação (especialmente a pegadinha de $S_2$).

---

- [ ] **S8 — Questão 3 (2,5 pts | Unidade 3 — CTFT de Exponencial Causal Deslocada)**  
Determine a Transformada de Fourier de Tempo Contínuo $X(j\omega)$ e o espectro de magnitude $\lvert X(j\omega)\rvert$ do sinal $x(t) = e^{-3(t - 2)}\,u(t - 2)$:
- **A)** $X(j\omega) = \dfrac{e^{-j2\omega}}{3 + j\omega}$ e $\lvert X(j\omega)\rvert = \dfrac{1}{\sqrt{9 + \omega^2}}$
- **B)** $X(j\omega) = \dfrac{e^{+j2\omega}}{3 + j\omega}$ e $\lvert X(j\omega)\rvert = \dfrac{1}{\sqrt{9 + \omega^2}}$
- **C)** $X(j\omega) = \dfrac{e^{-j2\omega}}{3 + j\omega}$ e $\lvert X(j\omega)\rvert = \dfrac{e^{-2\omega}}{\sqrt{9 + \omega^2}}$
- **D)** $X(j\omega) = \dfrac{e^{-j2\omega}}{3 - j\omega}$ e $\lvert X(j\omega)\rvert = \dfrac{1}{3 + \omega}$
- **E)** $X(j\omega) = \dfrac{1}{3 + j\omega}$ e $\lvert X(j\omega)\rvert = \dfrac{1}{\sqrt{9 + \omega^2}}$

> [!success]- Conferir Apenas o Gabarito (S8-Q3)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S8-Q3)
> 1. **Reconhecer o deslocamento temporal:** definindo $g(t) = e^{-3t}u(t)$, temos $x(t) = g(t - 2)$ (atraso de $t_0 = 2$).
> 2. **CTFT base e propriedade do deslocamento:**
>    $$G(j\omega) = \frac{1}{3 + j\omega} \implies X(j\omega) = e^{-j2\omega}\,G(j\omega) = \mathbf{\frac{e^{-j2\omega}}{3 + j\omega}}$$
> 3. **Magnitude** (usando o módulo unitário $\lvert e^{-j2\omega}\rvert = 1$!):
>    $$\lvert X(j\omega)\rvert = \frac{\lvert e^{-j2\omega}\rvert}{\lvert 3 + j\omega\rvert} = \mathbf{\frac{1}{\sqrt{9 + \omega^2}}}$$
> - **A) Correta.**
> - **B) Incorreta:** sinal errado no atraso ($+j2\omega$ seria adiantamento $t + 2$).
> - **C) Incorreta:** erro gravíssimo de achar que $\lvert e^{-j2\omega}\rvert = e^{-2\omega}$ (falta o $j$ no módulo, mas $\lvert e^{j\alpha}\rvert = 1$!).
> - **D) Incorreta:** errou sinal no denominador e tirou módulo como $3 + \omega$ em vez de $\sqrt{9 + \omega^2}$.
> - **E) Incorreta:** ignorou completamente o deslocamento temporal $t - 2$.

---

- [ ] **S8 — Questão 4 (2,5 pts | Unidade 3 — Teorema de Parseval: Potência Média e RMS pelos $a_k$)**  
Um sinal contínuo periódico real $x(t)$ possui apenas os seguintes coeficientes não nulos em sua Série Exponencial de Fourier:
$$a_0 = 2, \qquad a_1 = 1 - j, \qquad a_{-1} = 1 + j, \qquad a_3 = 3j, \qquad a_{-3} = -3j$$
Usando a Relação de Parseval, determine a potência média $P_\infty$ e o valor RMS $x_{\text{RMS}}$ desse sinal:
- **A)** $P_\infty = 15$ e $x_{\text{RMS}} = \sqrt{15}$
- **B)** $P_\infty = 24$ e $x_{\text{RMS}} = \sqrt{24}$
- **C)** $P_\infty = 26$ e $x_{\text{RMS}} = \sqrt{26}$
- **D)** $P_\infty = 30$ e $x_{\text{RMS}} = \sqrt{30}$
- **E)** $P_\infty = -14$ e $x_{\text{RMS}}$ não existe.

> [!success]- Conferir Apenas o Gabarito (S8-Q4)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S8-Q4)
> Pela Relação de Parseval, $P_\infty = \displaystyle\sum_{k=-\infty}^{+\infty} \lvert a_k\rvert^2$ (somando **todos** os índices, inclusive os negativos!):
> - $\lvert a_0\rvert^2 = 2^2 = 4$
> - $\lvert a_1\rvert^2 = \lvert 1 - j\rvert^2 = 1^2 + (-1)^2 = 2$, e $\lvert a_{-1}\rvert^2 = \lvert 1 + j\rvert^2 = 1^2 + 1^2 = 2$
> - $\lvert a_3\rvert^2 = \lvert 3j\rvert^2 = 3^2 = 9$, e $\lvert a_{-3}\rvert^2 = \lvert -3j\rvert^2 = (-3)^2 = 9$
> Somando tudo:
> $$P_\infty = 4 + 2 + 2 + 9 + 9 = \mathbf{26} \implies x_{\text{RMS}} = \mathbf{\sqrt{26}}$$
> - **A) Incorreta:** somou apenas os índices $k \ge 0$ ($4 + 2 + 9 = 15$), esquecendo $k = -1$ e $k = -3$!
> - **B) Incorreta:** calculou $\lvert 1 - j\rvert^2 = 1$ em vez de $2$.
> - **C) Correta.**
> - **D) Incorreta:** dobrou também o termo $a_0^2$ ($2\cdot 4 + 4 + 18 = 30$).
> - **E) Incorreta:** fez $a_k^2$ em vez de $\lvert a_k\rvert^2$ (esquecendo o módulo!).

---

# Simulado 9 — Sistema Afim, Teste LIT, Demonstração Real e Cosseno Discreto

- [ ] **S9 — Questão 1 (2,5 pts | Unidade 1 — Propriedades do Sistema Afim $y(t) = x(t - 2) + 3$)**  
Considere o sistema contínuo definido pela relação entrada-saída $y(t) = x(t - 2) + 3$. Assinale a alternativa que classifica **corretamente** suas 5 propriedades:
- **A)** Com memória, causal, linear, invariante no tempo e estável BIBO.
- **B)** Sem memória, causal, não linear, invariante no tempo e estável BIBO.
- **C)** Com memória, causal, não linear, variante no tempo e estável BIBO.
- **D)** Com memória, causal, não linear, invariante no tempo e estável BIBO.
- **E)** Com memória, não causal, não linear, invariante no tempo e instável BIBO.

> [!success]- Conferir Apenas o Gabarito (S9-Q1)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S9-Q1)
> - **Memória:** depende do instante passado $t - 2 \ne t \implies$ **com memória**.
> - **Causalidade:** como $t - 2 \le t$ (passado), nunca usa o futuro $\implies$ **causal**.
> - **Linearidade (A GRANDE PEGADINHA!):** teste a entrada nula $x(t) \equiv 0 \implies y(t) = 0 + 3 = 3 \ne 0$! Todo sistema linear obriga $x \equiv 0 \to y \equiv 0$. Portanto é **NÃO LINEAR** (é um sistema *afim*)!
> - **Invariância no tempo:**
>   - Linha 1 ($x_1(t) = x(t - t_0)$): $y_1(t) = x_1(t - 2) + 3 = x(t - 2 - t_0) + 3$.
>   - Linha 2 ($y(t - t_0)$): $x((t - t_0) - 2) + 3 = x(t - 2 - t_0) + 3$.
>   - Linha 1 $=$ Linha 2 $\implies$ **invariante no tempo**!
> - **Estabilidade BIBO:** se $\lvert x(t)\rvert \le M$, então $\lvert y(t)\rvert \le \lvert x(t - 2)\rvert + 3 \le M + 3 < \infty \implies$ **estável BIBO**!
> - **D) Correta!** **A)** cai na pegadinha da linearidade; **B)** erra memória; **C)** erra invariância; **E)** erra causalidade e estabilidade.

---

- [ ] **S9 — Questão 2 (2,5 pts | Unidade 2 — Teste LIT por Impulsos Deslocados + Superposição)**  
Analise as duas situações independentes abaixo:
- **(I)** Um sistema **linear** $S_A$ responde a $\delta[n - 1]$ com $y_1[n] = \left(\dfrac{1}{2}\right)^n u[n - 1]$ e responde a $\delta[n - 2]$ com $y_2[n] = \left(\dfrac{1}{2}\right)^n u[n - 2]$.
- **(II)** Um sistema **SLIT** $S_B$ tem resposta ao impulso $h[n] = \left(\dfrac{1}{2}\right)^n u[n]$ e recebe a entrada $x[n] = 2\delta[n] - 4\delta[n - 2]$.

Assinale a alternativa **correta**:
- **A)** $S_A$ é invariante no tempo (logo é LIT), e a saída de $S_B$ em $n = 2$ vale $y_B[2] = -\dfrac{7}{2}$.
- **B)** $S_A$ **não** é invariante no tempo (logo **não** é LIT), e a saída de $S_B$ em $n = 2$ vale $y_B[2] = -\dfrac{7}{2}$.
- **C)** $S_A$ **não** é invariante no tempo, e a saída de $S_B$ em $n = 2$ vale $y_B[2] = -\dfrac{1}{2}$.
- **D)** $S_A$ é invariante no tempo, e a saída de $S_B$ em $n = 2$ vale $y_B[2] = +\dfrac{9}{2}$.
- **E)** $S_A$ **não** é invariante no tempo, e a saída de $S_B$ em $n = 2$ vale $y_B[2] = +\dfrac{1}{2}$.

> [!success]- Conferir Apenas o Gabarito (S9-Q2)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S9-Q2)
> - **(I) Testar invariância de $S_A$:** atrasar a entrada de $\delta[n - 1]$ para $\delta[n - 2]$ (atraso de $1$) deveria atrasar a saída $y_1[n]$ para:
>   $$y_1[n - 1] = \left(\frac{1}{2}\right)^{n - 1} u[n - 2]$$
>   Porém a saída real dada é $y_2[n] = \left(\frac{1}{2}\right)^{n} u[n - 2] \ne y_1[n - 1]$! Logo $S_A$ **NÃO é invariante no tempo** (e portanto **NÃO é LIT**!).
> - **(II) Saída de $S_B$ por superposição de impulsos:**
>   $$y_B[n] = 2\,h[n] - 4\,h[n - 2] = 2\left(\frac{1}{2}\right)^n u[n] - 4\left(\frac{1}{2}\right)^{n - 2} u[n - 2]$$
>   Avaliando em $n = 2$:
>   $$y_B[2] = 2\left(\frac{1}{2}\right)^2\cdot 1 - 4\left(\frac{1}{2}\right)^0\cdot 1 = 2\cdot\frac{1}{4} - 4\cdot 1 = \frac{1}{2} - 4 = \mathbf{-\frac{7}{2}}$$
> - **B) Correta!** **A)** e **D)** falham no teste de invariância de $S_A$; **C)** errou $\left(\frac{1}{2}\right)^{2-2} = 1$ (usou $\frac{1}{4}$); **E)** esqueceu o termo $-4\delta[n-2]$.

---

- [ ] **S9 — Questão 3 (2,5 pts | Unidade 3 — Passos da Demonstração da Série Compacta de Sinal Real)**  
Na demonstração clássica de que todo sinal contínuo periódico real $x(t) = \sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$ pode ser escrito na forma compacta $x(t) = a_0 + \sum_{k=1}^{+\infty} A_k\cos(k\omega_0 t + \theta_k)$, assinale a única alternativa **inteiramente correta** sobre as etapas da prova:
- **A)** A relação $a_{-k} = a_k^{\ast}$ só é válida se $x(t)$ for real **e par**, garantindo que $A_k = \lvert a_k\rvert$ e $a_0 \in \mathbb{R}$.
- **B)** Tomando o conjugado $x^{\ast}(t) = x(t)$ e fazendo a troca de índice $m = -k$, obtém-se $a_{-k} = a_k^{\ast}$ (e $a_0 \in \mathbb{R}$); agrupando os pares $(+k, -k)$ na forma polar $a_k = \lvert a_k\rvert e^{j\theta_k}$, aplica-se Euler para chegar a $A_k = 2\lvert a_k\rvert \ge 0$ e $\theta_k = \measuredangle a_k$.
- **C)** Ao trocar $m = -k$ em $x^{\ast}(t) = \sum_{k=-\infty}^{\infty} a_k^{\ast} e^{-jk\omega_0 t}$, os limites do somatório invertem o sinal da soma toda, resultando em $a_{-k} = -a_k^{\ast}$ e $A_k = 2\lvert a_k\rvert$.
- **D)** Agrupando os pares $(+k, -k)$ para $k \ge 1$, o termo $k = 0$ também aparece duplicado, exigindo $A_0 = 2a_0$ e $A_k = 2\lvert a_k\rvert$.
- **E)** Como $a_k$ e $a_{-k}$ têm fases opostas ($\theta_k$ e $-\theta_k$), a soma $a_k e^{jk\omega_0 t} + a_{-k} e^{-jk\omega_0 t}$ fecha em $2\lvert a_k\rvert\sin(k\omega_0 t + \theta_k)$ com $A_k = 2\lvert a_k\rvert$.

> [!success]- Conferir Apenas o Gabarito (S9-Q3)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S9-Q3)
> Revisando os 6 passos da demonstração (Questão 4 da Lista 3 / Prova Antiga Q1):
> 1. $x(t) = x^{\ast}(t) \implies \sum_k a_k e^{jk\omega_0 t} = \sum_k a_k^{\ast} e^{-jk\omega_0 t}$.
> 2. Troca $m = -k$: os limites continuam de $-\infty$ a $+\infty$ sem mudar sinal $\implies a_{-k} = a_k^{\ast}$ (para **qualquer** sinal real, par ou não!) e $a_0 = a_0^{\ast} \implies a_0 \in \mathbb{R}$.
> 3. Separando $k = 0$ (sozinho, logo $A_0 = a_0$) e agrupando os pares $(+k, -k)$ em polar:
>    $$\lvert a_k\rvert\Big(e^{+j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\Big) = 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$$
> - **A) Incorreta:** não exige que $x(t)$ seja par, e erra $A_k = 2\lvert a_k\rvert$.
> - **B) Correta:** descreve cada etapa da demonstração com rigor total!
> - **C) Incorreta:** inverter a ordem da soma de $-\infty$ a $+\infty$ não troca o sinal do somatório!
> - **D) Incorreta:** $k = 0$ não tem par negativo, logo $A_0 = a_0$ (não $2a_0$).
> - **E) Incorreta:** $e^{j\alpha} + e^{-j\alpha} = 2\cos\alpha$, não $2\sin\alpha$!

---

- [ ] **S9 — Questão 4 (2,5 pts | Unidade 3 — SLIT Discreto com Entrada Cosseno)**  
Um SLIT discreto real possui resposta ao impulso $h[n] = \dfrac{1}{2}\delta[n] + \dfrac{1}{2}\delta[n - 1]$ (filtro média móvel de 2 pontos). Aplicando a entrada senoidal $x[n] = \cos\!\left(\dfrac{\pi}{2}n\right)$, determine $H(e^{j\Omega})$, $H(e^{j\pi/2})$ e a saída $y[n]$ em regime permanente:
- **A)** $H(e^{j\Omega}) = e^{-j\Omega/2}\cos(\Omega/2)$ e $y[n] = \dfrac{\sqrt{2}}{2}\cos\!\left(\dfrac{\pi}{2}n + \dfrac{\pi}{4}\right)$
- **B)** $H(e^{j\Omega}) = e^{-j\Omega/2}\cos(\Omega/2)$ e $y[n] = \sqrt{2}\cos\!\left(\dfrac{\pi}{2}n - \dfrac{\pi}{4}\right)$
- **C)** $H(e^{j\Omega}) = e^{-j\Omega/2}\cos(\Omega/2)$ e $y[n] = \dfrac{\sqrt{2}}{2}\cos\!\left(\dfrac{\pi}{2}n - \dfrac{\pi}{4}\right)$
- **D)** $H(e^{j\Omega}) = e^{-j\Omega/2}\sin(\Omega/2)$ e $y[n] = \dfrac{\sqrt{2}}{2}\cos\!\left(\dfrac{\pi}{2}n - \dfrac{\pi}{4}\right)$
- **E)** $H(e^{j\Omega}) = \cos(\Omega/2)$ e $y[n] = \dfrac{\sqrt{2}}{2}\cos\!\left(\dfrac{\pi}{2}n\right)$

> [!success]- Conferir Apenas o Gabarito (S9-Q4)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S9-Q4)
> 1. **DTFT de $h[n]$:**
>    $$H(e^{j\Omega}) = \frac{1}{2} + \frac{1}{2}e^{-j\Omega} = \frac{1}{2}e^{-j\Omega/2}\big(e^{+j\Omega/2} + e^{-j\Omega/2}\big) = \mathbf{e^{-j\Omega/2}\cos(\Omega/2)}$$
> 2. **Avaliar na frequência da entrada $\Omega_0 = \dfrac{\pi}{2}$:**
>    $$H(e^{j\pi/2}) = e^{-j\pi/4}\cos\!\left(\frac{\pi}{4}\right) = \mathbf{\frac{\sqrt{2}}{2}\,e^{-j\pi/4}}$$
> 3. **Saída para entrada cosseno em SLIT real** ($y[n] = \lvert H(e^{j\Omega_0})\rvert\cos(\Omega_0 n + \measuredangle H(e^{j\Omega_0}))$):
>    $$y[n] = \mathbf{\frac{\sqrt{2}}{2}\cos\!\left(\frac{\pi}{2}n - \frac{\pi}{4}\right)}$$
>    *(Conferência direta no tempo em $n = 0$: $y[0] = \frac{1}{2}\cos(0) + \frac{1}{2}\cos(-\frac{\pi}{2}) = \frac{1}{2}$. Na fórmula: $\frac{\sqrt{2}}{2}\cos(-\frac{\pi}{4}) = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{2}}{2} = \frac{1}{2}$! Bateu!)*
> - **A) Incorreta:** errou o sinal da fase ($+\frac{\pi}{4}$ daria adiantamento; confira em $n = 1$: tempo dá $\frac{1}{2}(0 + 1) = +\frac{1}{2}$, mas A dá $-\frac{1}{2}$!).
> - **B) Incorreta:** esqueceu o fator $\frac{1}{2}$ na frente de $h[n]$.
> - **C) Correta.**
> - **D) Incorreta:** usou $\sin$ em vez de $\cos$.
> - **E) Incorreta:** jogou fora o fator de fase linear $e^{-j\Omega/2}$!

---

# Simulado 10 — Maratona Final Oficial (Mix dos 4 Grandes Clássicos)

- [x] **S10 — Questão 1 (2,5 pts | Unidade 1 — Soma de Senoides: Período $T_0$, Potência Média e RMS)**  
Considere o sinal contínuo $x(t) = 2\cos(4\pi t) + 2\sqrt{3}\sin(6\pi t)$. Determine se $x(t)$ é periódico e, em caso afirmativo, calcule seu período fundamental $T_0$, sua potência média $P_\infty$ e seu valor RMS $x_{\text{RMS}}$:
- **A)** Periódico com $T_0 = \dfrac{1}{2}\text{ s}$, $P_\infty = 8$ e $x_{\text{RMS}} = 2\sqrt{2}$.
- **B)** Periódico com $T_0 = 1\text{ s}$, $P_\infty = 16$ e $x_{\text{RMS}} = 4$.
- **C)** Periódico com $T_0 = 1\text{ s}$, $P_\infty = 8$ e $x_{\text{RMS}} = 2\sqrt{2}$.
- **D)** Periódico com $T_0 = \dfrac{1}{6}\text{ s}$, $P_\infty = 8$ e $x_{\text{RMS}} = 2\sqrt{2}$.
- **E)** Não é periódico, pois as frequências $4\pi$ e $6\pi$ são distintas.

> [!success]- Conferir Apenas o Gabarito (S10-Q1)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S10-Q1)
> 1. **Periodicidade e período fundamental $T_0$:**
>    - $\omega_1 = 4\pi$ ($T_1 = \frac{2\pi}{4\pi} = \frac{1}{2}\text{ s}$) e $\omega_2 = 6\pi$ ($T_2 = \frac{2\pi}{6\pi} = \frac{1}{3}\text{ s}$).
>    - A razão $\frac{T_1}{T_2} = \frac{3}{2}$ é racional $\implies$ **É periódico!**
>    - Pelo MDC das frequências: $\omega_0 = \text{MDC}(4\pi, 6\pi) = 2\pi\text{ rad/s} \implies T_0 = \dfrac{2\pi}{2\pi} = \mathbf{1\text{ s}}$ *(em $1\text{ s}$, o 1º termo completa $2$ ciclos e o 2º completa $3$ ciclos!)*
> 2. **Potência média e RMS (frequências distintas $\implies$ ortogonais!):**
>    $$P_\infty = \frac{2^2}{2} + \frac{(2\sqrt{3})^2}{2} = \frac{4}{2} + \frac{12}{2} = 2 + 6 = \mathbf{8} \implies x_{\text{RMS}} = \sqrt{8} = \mathbf{2\sqrt{2}}$$
> - **A) e D) Incorretas:** erram o período fundamental ($T_0 = \frac{1}{2}$ não completa ciclos inteiros do termo $\sin(6\pi t)$: $\sin(6\pi\cdot\frac{1}{2}) = \sin(3\pi)$, que inverte o sinal da derivada!).
> - **B) Incorreta:** esqueceu de dividir $A_k^2$ por $2$ nas senoides ($4 + 12 = 16$).
> - **C) Correta.**
> - **E) Incorreta:** soma de senoides contínuas é periódica sempre que a razão das frequências for racional!

---

- [x] **S10 — Questão 2 (2,5 pts | Unidade 2 — Convolução Contínua Exponencial $\times$ Degrau Deslocado)**  
Um SLIT contínuo possui resposta ao impulso $h(t) = u(t + 2)$ e recebe a entrada $x(t) = e^{-2t}u(t - 1)$. Determine a expressão analítica completa de $y(t) = x(t) \ast h(t)$:
- **A)** $y(t) = \dfrac{1}{2}\big(e^{-2} - e^{-2(t + 2)}\big)u(t + 1)$
- **B)** $y(t) = \dfrac{1}{2}\big(e^{-2} - e^{-2(t + 2)}\big)u(t - 1)$
- **C)** $y(t) = \big(e^{-2} - e^{-2(t + 2)}\big)u(t + 1)$
- **D)** $y(t) = \dfrac{1}{2}\big(1 - e^{-2(t + 2)}\big)u(t + 1)$
- **E)** $y(t) = \dfrac{1}{2}\big(e^{-2(t + 2)} - e^{-2}\big)u(t + 1)$

> [!success]- Conferir Apenas o Gabarito (S10-Q2)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S10-Q2)
> 1. **Limites de $\tau$ pelos degraus em $y(t) = \int_{-\infty}^{+\infty} e^{-2\tau}u(\tau - 1)u(t - \tau + 2)\,d\tau$:**
>    - $\tau - 1 \ge 0 \implies \mathbf{\tau \ge 1}$
>    - $t - \tau + 2 \ge 0 \implies \mathbf{\tau \le t + 2}$
> 2. **Suporte de $t$:** exigir $1 \le t + 2 \iff \mathbf{t \ge -1}$ (degrau externo **$u(t + 1)$**!).
> 3. **Resolver a integral de $\tau = 1$ até $t + 2$:**
>    $$y(t) = \left(\int_{1}^{t + 2} e^{-2\tau}\,d\tau\right)u(t + 1) = \left[-\frac{e^{-2\tau}}{2}\right]_{1}^{t + 2} u(t + 1) = \mathbf{\frac{1}{2}\big(e^{-2} - e^{-2(t + 2)}\big)u(t + 1)}$$
>    *(Teste de continuidade na borda $t = -1$: $\frac{1}{2}(e^{-2} - e^{-2(1)}) = 0$! Bateu!)*
> - **A) Correta.**
> - **B) Incorreta:** errou o suporte ($u(t - 1)$ em vez de $u(t + 1)$; e em $t = 1$ seria descontínua!).
> - **C) Incorreta:** esqueceu o divisor $2$ da integral de $e^{-2\tau}$.
> - **D) Incorreta:** integrou a partir de $\tau = 0$ em vez de $\tau = 1$ (e fica descontínua em $t = -1$!).
> - **E) Incorreta:** sinal invertido (daria saída negativa!).

---

- [ ] **S10 — Questão 3 (2,5 pts | Unidade 3 — DTFT de Pulso Simétrico Centrado na Origem: Fase Zero!)**  
Considere o filtro FIR discreto **simétrico** definido por $h[n] = 1$ para $-2 \le n \le 2$ ($N = 5$ amostras, $0$ fora). Sobre sua resposta em frequência $H(e^{j\Omega})$ no intervalo $[-\pi, +\pi]$, assinale a alternativa **correta**:
- **A)** $H(e^{j\Omega}) = e^{-j2\Omega}\dfrac{\sin(5\Omega/2)}{\sin(\Omega/2)}$ para $\Omega \ne 0$, sendo o sistema causal e com fase linear não nula no lóbulo principal.
- **B)** $H(e^{j\Omega}) = \dfrac{\sin(5\Omega/2)}{\sin(\Omega/2)}$ para $\Omega \ne 0$ (e $H(e^{j0}) = 5$), puramente real, com zeros em $\Omega = \pm\dfrac{2\pi}{5}$ e $\pm\dfrac{4\pi}{5}$, fase igual a **$0$** no lóbulo principal $\left(-\dfrac{2\pi}{5}, +\dfrac{2\pi}{5}\right)$ e saltos para $\pm\pi$ nos lóbulos negativos (sistema não causal).
- **C)** $H(e^{j\Omega}) = \dfrac{\sin(5\Omega/2)}{\sin(\Omega/2)}$ para $\Omega \ne 0$, com fase igual a $0$ em **todo** o intervalo $[-\pi, +\pi]$ sem nenhum salto.
- **D)** $H(e^{j\Omega}) = \dfrac{\sin(2\Omega)}{\sin(\Omega/2)}$ para $\Omega \ne 0$, com pico igual a $4$ em $\Omega = 0$.
- **E)** $H(e^{j\Omega}) = \dfrac{\sin(5\Omega/2)}{\sin(\Omega/2)}$, sendo o sistema causal e estável BIBO.

> [!success]- Conferir Apenas o Gabarito (S10-Q3)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S10-Q3)
> 1. **Aplicar a PG geral com $a = -2$, $b = +2$ e $N = 5$** (ponto médio $\frac{-2 + 2}{2} = \mathbf{0}$!):
>    $$H(e^{j\Omega}) = e^{+j2\Omega}\frac{1 - e^{-j5\Omega}}{1 - e^{-j\Omega}} = e^{+j2\Omega}\frac{e^{-j\frac{5}{2}\Omega}\cdot 2j\sin(5\Omega/2)}{e^{-j\frac{1}{2}\Omega}\cdot 2j\sin(\Omega/2)} = e^{j(2 - 2)\Omega}\frac{\sin(5\Omega/2)}{\sin(\Omega/2)} = \mathbf{\frac{\sin(5\Omega/2)}{\sin(\Omega/2)}}$$
>    *(E em $\Omega = 0$: $H(e^{j0}) = \sum_{n=-2}^{2} 1 = 5$!)*
> 2. **Zeros em $[-\pi, +\pi]$ ($\Omega \ne 0$):** $\frac{5\Omega}{2} = m\pi \implies \Omega = \pm\dfrac{2\pi}{5}, \pm\dfrac{4\pi}{5}$.
> 3. **Fase e Causalidade:** como $H(e^{j\Omega})$ é **puramente real**, sua fase é **$0$** onde é positiva (lóbulo principal $(-\frac{2\pi}{5}, +\frac{2\pi}{5})$) e salta para **$\pm\pi$** onde fica negativa (ex.: em $(\frac{2\pi}{5}, \frac{4\pi}{5})$!). E como $h[-2] = h[-1] = 1 \ne 0$, o sistema é **NÃO CAUSAL**!
> - **A) Incorreta:** fórmula do filtro causal $0 \le n \le 4$, não do simétrico $-2 \le n \le 2$!
> - **B) Correta.**
> - **C) Incorreta:** esquece que $H(e^{j\Omega})$ fica **negativa** entre $\frac{2\pi}{5}$ e $\frac{4\pi}{5}$, gerando fase $\pm\pi$!
> - **D) Incorreta:** contou $N = 4$ em vez de $N = 5$.
> - **E) Incorreta:** $h[n] \ne 0$ para $n < 0$, logo **não** é causal!

---

- [ ] **S10 — Questão 4 (2,5 pts | Unidade 3 — Propriedade da Convolução na DTFT Aplicada)**  
Considere um SLIT discreto com resposta ao impulso $h[n] = \left(\dfrac{1}{3}\right)^n u[n]$ recebendo a entrada $x[n] = \left(\dfrac{1}{2}\right)^n u[n]$. Usando a propriedade da convolução na DTFT ($y[n] = x[n] \ast h[n] \implies Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$), determine a expressão exata de $Y(e^{j\Omega})$ e o valor de $Y(e^{j0})$:
- **A)** $Y(e^{j\Omega}) = \dfrac{1}{1 - \frac{1}{2}e^{-j\Omega}} + \dfrac{1}{1 - \frac{1}{3}e^{-j\Omega}}$ e $Y(e^{j0}) = \dfrac{7}{2}$.
- **B)** $Y(e^{j\Omega}) = \dfrac{1}{\left(1 - \frac{1}{2}e^{-j\Omega}\right)\left(1 - \frac{1}{3}e^{-j\Omega}\right)}$ e $Y(e^{j0}) = 3$.
- **C)** $Y(e^{j\Omega}) = \dfrac{1}{\left(1 - \frac{1}{2}e^{+j\Omega}\right)\left(1 - \frac{1}{3}e^{+j\Omega}\right)}$ e $Y(e^{j0}) = 3$.
- **D)** $Y(e^{j\Omega}) = \dfrac{1}{\left(1 - \frac{1}{2}e^{-j\Omega}\right)\left(1 - \frac{1}{3}e^{-j\Omega}\right)}$ e $Y(e^{j0}) = \dfrac{1}{6}$.
- **E)** $Y(e^{j\Omega}) = \dfrac{1}{1 - \frac{1}{6}e^{-j\Omega}}$ e $Y(e^{j0}) = \dfrac{6}{5}$.

> [!success]- Conferir Apenas o Gabarito (S10-Q4)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S10-Q4 — Sem Pular Nada!)
> **A ideia central (por que NÃO fazemos convolução no tempo!):**
> - Como $y[n] = x[n] \ast h[n]$, a **Propriedade da Convolução na DTFT** garante que, na frequência, convolução vira **multiplicação**:
>   $$Y(e^{j\Omega}) = X(e^{j\Omega}) \cdot H(e^{j\Omega})$$
> - Então o roteiro tem 4 passos simples: (1) achar $X(e^{j\Omega})$ por PG infinita; (2) achar $H(e^{j\Omega})$ do mesmo jeito; (3) multiplicar os dois; (4) jogar $\Omega = 0$ no resultado!
>
> ---
>
> **Passo 1 — Calcular $X(e^{j\Omega})$ do zero (usando definição da DTFT + PG infinita):**
> - **1A. Definição da DTFT:**
>   $$X(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} x[n]\,e^{-j\Omega n} = \sum_{n=-\infty}^{+\infty} \left(\frac{1}{2}\right)^n u[n]\,e^{-j\Omega n}$$
> - **1B. Aplicar o degrau $u[n]$** *(zera todo $n < 0$, então o somatório começa em $n = 0$)*:
>   $$X(e^{j\Omega}) = \sum_{n=0}^{+\infty} \left(\frac{1}{2}\right)^n e^{-j\Omega n}$$
> - **1C. Juntar as duas potências de $n$ num único parêntese** *(regra $A^n B^n = (AB)^n$, pois $e^{-j\Omega n} = (e^{-j\Omega})^n$)*:
>   $$X(e^{j\Omega}) = \sum_{n=0}^{+\infty} \left(\frac{1}{2}\,e^{-j\Omega}\right)^n$$
> - **1D. Aplicar a PG infinita à direita** ($\sum_{n=0}^{+\infty} q^n = \dfrac{1}{1 - q}$, válida para $\lvert q\rvert < 1$):
>   - Aqui $q = \frac{1}{2}e^{-j\Omega}$. Como $\lvert q\rvert = \frac{1}{2}\cdot\underbrace{\lvert e^{-j\Omega}\rvert}_{=\,1} = \frac{1}{2} < 1$, a soma converge!
>   - Primeiro termo ($n = 0$): $q^0 = 1$.
>   $$X(e^{j\Omega}) = \frac{1}{1 - \frac{1}{2}e^{-j\Omega}}$$
>
> ---
>
> **Passo 2 — Calcular $H(e^{j\Omega})$ (exatamente igual, trocando $\frac{1}{2}$ por $\frac{1}{3}$):**
> $$H(e^{j\Omega}) = \sum_{n=0}^{+\infty} \left(\frac{1}{3}\,e^{-j\Omega}\right)^n = \frac{1}{1 - \frac{1}{3}e^{-j\Omega}}$$
> *(Converge pois $\lvert \frac{1}{3}e^{-j\Omega}\rvert = \frac{1}{3} < 1$.)*
>
> ---
>
> **Passo 3 — Multiplicar $X(e^{j\Omega}) \cdot H(e^{j\Omega})$ (Propriedade da Convolução):**
> Numerador com numerador ($1\cdot 1 = 1$) e denominador com denominador:
> $$Y(e^{j\Omega}) = \frac{1}{1 - \frac{1}{2}e^{-j\Omega}} \cdot \frac{1}{1 - \frac{1}{3}e^{-j\Omega}} = \mathbf{\frac{1}{\left(1 - \frac{1}{2}e^{-j\Omega}\right)\left(1 - \frac{1}{3}e^{-j\Omega}\right)}}$$
>
> ---
>
> **Passo 4 — Calcular $Y(e^{j0})$ (trocar $\Omega$ por $0$ passo a passo!):**
> - Em $\Omega = 0$, temos $e^{-j\cdot 0} = e^{0} = \mathbf{1}$.
> - Substituindo $e^{-j\Omega} = 1$:
>   $$Y(e^{j0}) = \frac{1}{\left(1 - \frac{1}{2}\cdot 1\right)\left(1 - \frac{1}{3}\cdot 1\right)}$$
> - Resolvendo cada parêntese:
>   - $1 - \dfrac{1}{2} = \dfrac{1}{2}$
>   - $1 - \dfrac{1}{3} = \dfrac{2}{3}$
> - Multiplicando no denominador: $\dfrac{1}{2}\cdot\dfrac{2}{3} = \dfrac{2}{6} = \dfrac{1}{3}$.
> - Dividindo $1$ por $\frac{1}{3}$ *(inverte a fração!)*:
>   $$Y(e^{j0}) = \frac{1}{\frac{1}{3}} = \mathbf{3}$$
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** somou $X + H$ em vez de multiplicar $X\cdot H$!
> - **B) Correta:** expressão de $Y(e^{j\Omega})$ e valor $Y(e^{j0}) = 3$ 100% exatos!
> - **C) Incorreta:** errou o sinal do expoente da DTFT ($+j\Omega$ em vez de $-j\Omega$).
> - **D) Incorreta:** acertou a fórmula de $Y(e^{j\Omega})$, mas errou a aritmética de $\frac{1}{\frac{1}{2}\cdot\frac{2}{3}}$ (deu $\frac{1}{6}$ em vez de $3$).
> - **E) Incorreta:** confundiu convolução no tempo com multiplicação no tempo ($x[n]h[n] = (1/6)^n u[n]$)!


---

# Simulado 11 — Revisão Final Especial da Unidade 3 (Separado por Origem + Blocos!)

> [!info] Organização Clara do Simulado 11 (Zero Confusão entre Oficial vs. Treino Adaptado!)
> Para você saber **exatamente** o que veio direto do professor e o que foi adaptado para treino, o Simulado 11 está separado em **3 Partes**:
> - **PARTE I — Questões OFICIAIS da 3ª Prova (4 questões: Q1 a Q4):** exatamente na ordem e no formato da sua **3ª Avaliação real**.
> - **PARTE II — Questões OFICIAIS da 3ª Lista (3 questões: Q5 a Q7):** os exercícios literais da **3ª Lista** que não estavam repetidos na Parte I (Pulso com $T_0=1, T=0{,}25$, Demonstração Q4 e Gráficos $N=5$ da Q2).
> - **PARTE III — Variações Adaptadas da 3ª Lista — Criadas para Treino (5 questões: Q8 a Q12):** questões feitas com **números novos** no mesmo molde dos exercícios do Oppenheim da 3ª Lista (Ex. 3.3, Ex. 3.1/3.21, Ex. 3.4, Ex. 3.38 e Ex. 6.1), cada bloco com seu guia **"Quando reconhecer + Qual método e fórmulas usar"**!

### Mapa Geral do Simulado 11 (Oficiais vs. Adaptadas)

| Parte | Questão | Selo de Origem | Referência Exata |
| :---: | :---: | :---: | :--- |
| **I — 3ª Prova Real** | **S11-Q1** | **`[OFICIAL — 3ª PROVA Q1 + LISTA 3 Q2]`** | $h[n] = 1$ em $0 \le n \le N - 1$ (PG finita + metade do expoente) |
| **I — 3ª Prova Real** | **S11-Q2** | **`[OFICIAL — 3ª PROVA Q2]`** | Pulso $\Pi(t/T)$: envoltória $\frac{1}{T_0}\lvert X(j\omega)\rvert$, zeros e efeito de $T$ e $T_0$ |
| **I — 3ª Prova Real** | **S11-Q3** | **`[OFICIAL — 3ª PROVA Q3]`** | Série compacta de sinal real sob atraso $\tilde{y}(t) = \tilde{x}(t - \tau)$ |
| **I — 3ª Prova Real** | **S11-Q4** | **`[OFICIAL — 3ª PROVA Q4 + LISTA 3 Q8]`** | Demonstração da convolução na DTFT ($m = n - k \implies n = m + k$) |
| **II — 3ª Lista Exata** | **S11-Q5** | **`[OFICIAL — 3ª LISTA Q3]`** | Pulso $\Pi(t/T)$ numérico com $T_0 = 1\text{ s}$ e $T = 0{,}25\text{ s}$ ($a_0, a_k$, 1º nulo e fase) |
| **II — 3ª Lista Exata** | **S11-Q6** | **`[OFICIAL — 3ª LISTA Q4 / PROVA ANTIGA Q1]`** | Demonstração da forma compacta de sinal real ($a_{-k} = a_k^{\ast}$ e fator $2$) |
| **II — 3ª Lista Exata** | **S11-Q7** | **`[OFICIAL — 3ª LISTA Q2]`** | Gráficos de magnitude/fase e conclusões para $N = 5$ |
| **III — Treino Adaptado** | **S11-Q8** | **`[ADAPTADA — LISTA 3 Q5 / EX. 3.3]`** | Números novos: MDC + Euler ($3 + 4\cos(\frac{4\pi}{5}t) + 2\sin(\frac{6\pi}{5}t)$) |
| **III — Treino Adaptado** | **S11-Q9** | **`[ADAPTADA — LISTA 3 Q5 / EX. 3.1 e 3.21]`** | Números novos: coeficientes $a_k \to$ soma de cossenos ($T = 10$) |
| **III — Treino Adaptado** | **S11-Q10** | **`[ADAPTADA — LISTA 3 Q5 / EX. 3.4]`** | Números novos: integral direta da onda quadrada $+2/-2$ |
| **III — Treino Adaptado** | **S11-Q11** | **`[ADAPTADA — LISTA 3 Q6 / EX. 3.38]`** | Números novos: DTFT de 5 amostras sem PG ($h[n] = \pm 2$) |
| **III — Treino Adaptado** | **S11-Q12** | **`[ADAPTADA — LISTA 3 Q7 / EX. 6.1]`** | Fórmulas exatas do Ex. 6.1 ($A$ e $t_0$) + aplicação numérica ($H(j4) = 3e^{-j\pi/3}$) |

---

## PARTE I — Questões OFICIAIS da 3ª Prova (Idênticas à Prova Real!)

### Bloco 1 (3ª Prova Q1 + Lista 3 Q2) — DTFT por PG Finita + Metade do Expoente

> [!tip] Quando reconhecer este Bloco + Qual método e fórmulas usar
> **Você reconhece este bloco quando:** é dado um sistema SLIT **discreto** pela sua resposta ao impulso **$h[n]$** e pede-se a resposta em frequência **$H(e^{j\Omega})$** (ou seus gráficos de magnitude e fase!).
>
> **Decisão imediata em 2 segundos — qual dos 2 caminhos usar?**
> - **Caminho E1 — POUCAS amostras (3 a 5 amostras, estilo Lista 3 Q6 / Ex. 3.38):**
>   - **NÃO use PG!** Liste os valores de $h[n]$ e abra $H(e^{j\Omega}) = \sum h[n]\,e^{-j\Omega n}$ termo a termo!
>   - Cuidado com $n < 0$: menos com menos dá **mais** ($e^{-j\Omega(-2)} = e^{+j2\Omega}$)!
>   - Agrupe os pares simétricos e feche com:
>     $$e^{+j\theta} + e^{-j\theta} = 2\cos\theta \qquad\text{ou}\qquad e^{-j\theta} - e^{+j\theta} = -2j\sin\theta$$
> - **Caminho E2 — PULSO DE $N$ AMOSTRAS IGUAIS (ou $N$ genérico, estilo Lista 3 Q2 e Prova 3 Q1):**
>   - **Em $\Omega = 2\pi m$:** volte ao somatório original ($e^0 = 1$) e some todas as amostras!
>   - **Em $\Omega \ne 2\pi m$:** aplique **PG finita** $\sum_{n=0}^{N-1} r^n = \dfrac{1 - r^N}{1 - r}$ + **Macete da Metade do Expoente** ($1 - e^{-j\theta} = e^{-j\theta/2}\cdot 2j\sin(\theta/2)$):
>     $$\sum_{n=0}^{N-1} e^{-j\Omega n} = e^{-j\frac{N - 1}{2}\Omega}\,\frac{\sin(\Omega N/2)}{\sin(\Omega/2)}$$
>   - **Leitura dos gráficos em $[-\pi, +\pi]$ (sempre periódico em $2\pi$!):**
>     - **Magnitude:** $\lvert H\rvert \ge 0$ sempre; pico $N$ em $\Omega = 0$ (**passa-baixas!**); zeros em **$\Omega = \pm\frac{2\pi m}{N}$** ($m$ não múltiplo de $N$).
>     - **Fase:** reta de inclinação **$-\dfrac{N - 1}{2}$** no lóbulo central, com **saltos verticais de $\pm\pi$** em cada zero!

- [ ] **S11 — Questão 1 ([OFICIAL — 3ª PROVA Q1 + LISTA 3 Q2] DTFT por PG Finita + Metade do Expoente)**  
Um SLIT de tempo discreto possui resposta ao impulso:
$$h[n] = \begin{cases} 1, & \text{para } 0 \le n \le N - 1 \\ 0, & \text{caso contrário} \end{cases}$$
Determine o valor de $H(e^{j0})$ e a expressão simplificada de $H(e^{j\Omega})$ na forma de magnitude e fase para $\Omega \ne 2\pi k$ ($k \in \mathbb{Z}$):
- **A)** $H(e^{j0}) = N$ e $H(e^{j\Omega}) = \dfrac{\sin(\Omega N/2)}{\Omega/2}\,e^{-j\Omega(N-1)/2}$
- **B)** $H(e^{j0}) = N + 1$ e $H(e^{j\Omega}) = \dfrac{\sin(\Omega(N+1)/2)}{\sin(\Omega/2)}\,e^{-j\Omega N/2}$
- **C)** $H(e^{j0}) = N$ e $H(e^{j\Omega}) = \dfrac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{+j\Omega(N-1)/2}$
- **D)** $H(e^{j0}) = N$ e $H(e^{j\Omega}) = \dfrac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{-j\Omega(N-1)/2}$
- **E)** $H(e^{j0}) = 1$ e $H(e^{j\Omega}) = \dfrac{1}{N}\dfrac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{-j\Omega(N-1)/2}$

> [!success]- Conferir Apenas o Gabarito (S11-Q1)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q1)
> **Passo 1 — Caso especial $\Omega = 0$ (voltar ao somatório original!):**
> $$H(e^{j0}) = \sum_{n=0}^{N-1} 1\cdot e^{0} = \mathbf{N}$$
>
> ---
>
> **Passo 2 — Caso geral $\Omega \ne 2\pi k$ (PG finita + metade do expoente):**
> $$H(e^{j\Omega}) = \sum_{n=0}^{N-1} \left(e^{-j\Omega}\right)^n = \frac{1 - e^{-j\Omega N}}{1 - e^{-j\Omega}}$$
> Aplicando $1 - e^{-j\theta} = e^{-j\theta/2}\cdot 2j\sin(\theta/2)$ em cima e embaixo e cortando $2j$:
> $$H(e^{j\Omega}) = \frac{e^{-j\Omega N/2}\cdot 2j\sin(\Omega N/2)}{e^{-j\Omega/2}\cdot 2j\sin(\Omega/2)} = \mathbf{\frac{\sin(\Omega N/2)}{\sin(\Omega/2)}\,e^{-j\Omega(N-1)/2}}$$
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** trocou $\sin(\Omega/2)$ por $\Omega/2$ no denominador!
> - **B) Incorreta:** contou $N + 1$ amostras em vez de $N$ (de $0$ até $N - 1$ há exatamente $N$ termos!).
> - **C) Incorreta:** sinal errado na fase exponencial ($+j$ em vez de $-j$).
> - **D) Correta:** exatamente igual à 3ª Prova Q1 e Lista 3 Q2!
> - **E) Incorreta:** colocou fator $\frac{1}{N}$ que só existiria se $h[n] = \frac{1}{N}$, mas aqui $h[n] = 1$!

---

### Bloco 2 (3ª Prova Q2) — Pulso Retangular $\Pi(t/T)$: Ponte CTFT $\leftrightarrow$ CTFS, Zeros e Efeito de $T$ e $T_0$

> [!tip] Quando reconhecer este Bloco + Qual método e fórmulas usar
> **Você reconhece este bloco quando:** aparece um **pulso retangular centrado na origem** ($x(t) = 1$ em $-T/2 \le t \le +T/2$) e a questão compara a **Transformada $X(j\omega)$** com a **Série de Fourier $a_k$** do pulso repetido com período $T_0 > T$.
>
> **As 5 fórmulas/regras que matam 100% das questões deste bloco:**
> 1. **CTFT (1 pulso isolado):** $X(j0) = T$, e para $\omega \ne 0$: $X(j\omega) = \dfrac{2\sin(\omega T/2)}{\omega}$, com zeros em **$\omega = \dfrac{2\pi m}{T}$** ($m \in \mathbb{Z}^{\ast}$).
> 2. **Ponte CTFT $\leftrightarrow$ CTFS:**
>    $$a_0 = \frac{T}{T_0} \qquad\text{e}\qquad a_k = \frac{1}{T_0}\,X(jk\omega_0) = \frac{\sin(k\pi T/T_0)}{k\pi} \qquad \left(\omega_0 = \frac{2\pi}{T_0}\right)$$
>    A curva contínua **$\dfrac{1}{T_0}\lvert X(j\omega)\rvert$** é a **envoltória** que passa exatamente sobre as hastes $\lvert a_k\rvert$ em $\omega = k\omega_0$!
> 3. **Como achar o 1º nulo espectral:** pergunte *"qual o menor inteiro $k > 0$ que faz o que está dentro do seno virar um múltiplo inteiro de $\pi$?"* (atalho quando $T_0/T$ é inteiro: **$k = \pm\dfrac{T_0}{T}$**!).
> 4. **Fase de real puro:** como $X(j\omega)$ e $a_k$ são reais que **trocam de sinal** nos cruzamentos por zero, a fase é **$0$** onde o valor é positivo e **$\pm\pi\text{ rad}$** onde o valor é negativo!
> 5. **Efeito de mexer em $T$ ou $T_0$:**
>    - **Diminuir $T$** (pulso mais fino no tempo) $\implies$ **AUMENTA** a frequência do 1º zero $\frac{2\pi}{T}$ (**alarga** o espectro para frequências mais altas!).
>    - **Aumentar $T_0$** (afastar os pulsos) $\implies$ **DIMINUI** o espaçamento $\omega_0 = \frac{2\pi}{T_0}$ entre hastes (**não** muda os zeros em $\omega$!).

- [ ] **S11 — Questão 2 ([OFICIAL — 3ª PROVA Q2] Pulso Retangular: Envoltória, Zeros e Efeito de $T$ e $T_0$)**  
Sobre a comparação espectral entre o pulso retangular isolado $x(t) = \Pi(t/T)$ (transformada $X(j\omega)$) e sua repetição periódica $\tilde{x}(t)$ com período $T_0 > T$ (coeficientes $a_k$, $\omega_0 = 2\pi/T_0$), assinale a única alternativa **correta**:
- **A)** Como $x(t)$ é par e real, $X(j\omega)$ nunca assume valores negativos e sua fase é nula ($\angle X(j\omega) = 0$) para todo $\omega \in \mathbb{R}$.
- **B)** Diminuir a largura $T$ do pulso pela metade (mantendo $T_0$ fixo) faz o 1º cruzamento por zero em $\omega$ cair pela metade, tornando o espectro mais estreito.
- **C)** Aumentar o período de repetição $T_0$ (mantendo a largura $T$ fixa) **diminui** o espaçamento $\omega_0 = 2\pi/T_0$ entre as hastes discretas $\lvert a_k\rvert$, mantendo inalteradas as posições em $\omega = 2\pi m/T$ dos zeros da envoltória $\frac{1}{T_0}\lvert X(j\omega)\rvert$.
- **D)** Aumentar $T_0$ afasta as hastes do espectro discreto e desloca os zeros da envoltória $\frac{1}{T_0}\lvert X(j\omega)\rvert$ para frequências mais altas.
- **E)** A relação entre os coeficientes da série e a transformada é $a_k = T_0\,X(jk\omega_0)$, fazendo o pico $a_0$ crescer proporcionalmente a $T_0$.

> [!success]- Conferir Apenas o Gabarito (S11-Q2)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q2)
> **Análise item por item (usando as 5 regras do Bloco C):**
> - **A) Incorreta:** embora $X(j\omega)$ seja real puro, a função $\frac{2\sin(\omega T/2)}{\omega}$ **alterna entre valores positivos e negativos** — onde é negativa, a fase vale **$\pm\pi\text{ rad}$**!
> - **B) Incorreta:** o 1º zero é $\omega_1 = \frac{2\pi}{T}$; reduzir $T$ pela metade **DOBRA** $\omega_1$ para $\frac{4\pi}{T}$ (espectro fica mais **largo**, nunca mais estreito!).
> - **C) Correta:** aumentar $T_0$ reduz $\omega_0 = \frac{2\pi}{T_0}$ (hastes ficam mais próximas/densas!), e os zeros da envoltória $\omega = \frac{2\pi m}{T}$ dependem **apenas de $T$**, não mudam com $T_0$!
> - **D) Incorreta:** inverte o efeito de $T_0$ sobre $\omega_0$ e diz falsamente que $T_0$ move os zeros em $\omega$.
> - **E) Incorreta:** o fator é $\frac{1}{T_0}$ (não $T_0$), logo $a_0 = \frac{T}{T_0}$ **diminui** quando $T_0$ aumenta!

---

### Bloco 3 (3ª Prova Q3) — Série Compacta de Sinal Real sob Atraso $\tilde{x}(t - \tau)$

> [!tip] Quando reconhecer este Bloco + Qual método e fórmulas usar
> **Você reconhece este bloco quando:** a questão fala de um **sinal contínuo, periódico e REAL** $\tilde{x}(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$, usa a **forma compacta em cossenos** $\tilde{x}(t) = A_0 + \sum_{k=1}^{\infty} A_k\cos(k\omega_0 t + \theta_k)$, e pergunta sobre os passos da demonstração **ou** sobre o que acontece quando deslocamos ($\tilde{x}(t \pm \tau)$) ou revertemos ($\tilde{x}(-t)$) o sinal!
>
> **Os 4 pilares que resolvem 100% deste bloco:**
> 1. **Simetria conjugada $a_{-k} = a_k^{\ast}$:** depende **EXCLUSIVAMENTE** de o sinal ser **REAL** — **NUNCA** exige que seja par! (Logo, se deslocarmos ou revertermos um sinal real, ele continua real e $b_{-k} = b_k^{\ast}$ **continua valendo**!)
> 2. **Fórmulas da forma compacta:** $A_0 = a_0 \in \mathbb{R}$, $\;A_k = 2\lvert a_k\rvert \ge 0$ (fator $2$ vem da fusão de $+k$ com $-k$ via Euler!), e $\theta_k = \measuredangle a_k$.
> 3. **Módulo unitário:** $\lvert e^{\pm jk\omega_0\tau}\rvert = \mathbf{1}$ sempre! Portanto, deslocar ou reverter um sinal **NUNCA altera $A_0$ nem as amplitudes $A_k$** ($B_0 = A_0$ e $B_k = A_k$ sempre!).
> 4. **Conferência de fase em 1 linha direto no cosseno:**
>    - **Atraso $\tilde{x}(t - \tau)$:** $b_k = a_k e^{-jk\omega_0\tau} \implies \mathbf{\phi_k = \theta_k - k\omega_0\tau}$
>    - **Adiantamento $\tilde{x}(t + \tau)$:** $b_k = a_k e^{+jk\omega_0\tau} \implies \mathbf{\phi_k = \theta_k + k\omega_0\tau}$
>    - **Reversão $\tilde{x}(-t)$:** $b_k = a_{-k} = a_k^{\ast} \implies \mathbf{\phi_k = -\theta_k}$

- [ ] **S11 — Questão 3 ([OFICIAL — 3ª PROVA Q3] Deslocamento $	ilde{{x}}(t - 	au)$ na Série Compacta Real)**  
Um sinal contínuo, periódico e real $\tilde{x}(t)$ possui Série Exponencial $\tilde{x}(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$ (com $a_{-k} = a_k^{\ast}$ e $a_k = \lvert a_k\rvert e^{j\theta_k}$) e forma compacta $\tilde{x}(t) = A_0 + \sum_{k=1}^{\infty} A_k\cos(k\omega_0 t + \theta_k)$. Considere o sinal deslocado no tempo $\tilde{y}(t) = \tilde{x}(t - \tau)$ (com $\tau \in \mathbb{R}$), com coeficientes $b_k$ e forma compacta $\tilde{y}(t) = B_0 + \sum_{k=1}^{\infty} B_k\cos(k\omega_0 t + \phi_k)$. Assinale a alternativa **correta**:
- **A)** Como $b_k = a_k e^{-jk\omega_0\tau}$, o fator exponencial complexo altera o módulo de $b_k$, de modo que $B_k = A_k\cos(k\omega_0\tau)$ e $\phi_k = \theta_k - k\omega_0\tau$ para todo $k \ge 1$.
- **B)** A simetria conjugada $b_{-k} = b_k^{\ast}$ deixa de ser válida para $\tau \ne 0$ caso $\tilde{x}(t)$ não seja uma função par, exigindo uma série adicional de senos.
- **C)** Como $b_k = a_k e^{-jk\omega_0\tau}$, a condição de sinal real $b_{-k} = b_k^{\ast}$ permanece válida, resultando em $B_0 = A_0$, $B_k = A_k$ e $\phi_k = \theta_k - k\omega_0\tau$ para todo $k \ge 1$.
- **D)** Para manter $B_k = A_k$, a nova fase deve ser independente de $k$, dada por $\phi_k = \theta_k - \omega_0\tau$.
- **E)** O deslocamento preserva $B_0 = A_0$ e $B_k = A_k$, mas a fase resultante passa a ser $\phi_k = \theta_k + k\omega_0\tau$.

> [!success]- Conferir Apenas o Gabarito (S11-Q3)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q3)
> **Passo 1 — Pela Série Exponencial (substituindo $t \to t - \tau$):**
> $$\tilde{y}(t) = \tilde{x}(t - \tau) = \sum_{k=-\infty}^{\infty} a_k\,e^{jk\omega_0(t - \tau)} = \sum_{k=-\infty}^{\infty} \underbrace{\left(a_k\,e^{-jk\omega_0\tau}\right)}_{=\,b_k}\,e^{jk\omega_0 t} \implies \mathbf{b_k = a_k\,e^{-jk\omega_0\tau}}$$
>
> ---
>
> **Passo 2 — Simetria conjugada, módulo e fase:**
> - Como $\tilde{y}(t) = \tilde{x}(t - \tau)$ continua sendo **real**, $b_{-k} = b_k^{\ast}$ **permanece válida** (não exige paridade!).
> - Para $k = 0$: $B_0 = b_0 = a_0 e^0 = A_0$.
> - Para $k \ge 1$: $b_k = \lvert a_k\rvert e^{j\theta_k}\cdot e^{-jk\omega_0\tau} = \lvert a_k\rvert e^{j(\theta_k - k\omega_0\tau)}$. Como $\lvert e^{-jk\omega_0\tau}\rvert = 1$:
>   $$B_k = 2\lvert b_k\rvert = 2\lvert a_k\rvert = \mathbf{A_k} \qquad\text{e}\qquad \mathbf{\phi_k = \theta_k - k\omega_0\tau}$$
>
> ---
>
> **Passo 3 — Conferência em 1 linha direto no cosseno:**
> $$\cos\!\big(k\omega_0(t - \tau) + \theta_k\big) = \cos\!\big(k\omega_0 t + (\theta_k - k\omega_0\tau)\big)$$
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** $\lvert e^{-jk\omega_0\tau}\rvert = 1$ nunca altera $B_k$!
> - **B) Incorreta:** simetria conjugada exige apenas que o sinal seja **real**, nunca exige paridade!
> - **C) Correta:** exatamente igual à 3ª Prova Q3!
> - **D) Incorreta:** esqueceu o fator $k$ em $-k\omega_0\tau$.
> - **E) Incorreta:** errou o sinal da fase ($+k\omega_0\tau$ seria adiantamento $\tilde{x}(t + \tau)$, não atraso $\tilde{x}(t - \tau)$!).

---

### Bloco 4 (3ª Prova Q4 + Lista 3 Q8) — Demonstração da Convolução na DTFT

> [!tip] Quando reconhecer este Bloco + Qual método e fórmulas usar
> **Aqui moram as duas últimas peças oficiais da 3ª Lista e da 3ª Prova:**
> - **Tipo F1 — Entrada cosseno em SLIT real (Lista 3 Q7 / Ex. 6.1):**
>   - Quando entrar $x(t) = \cos(\omega_0 t + \phi_0)$ num SLIT real com resposta em frequência $H(j\omega) = \lvert H(j\omega)\rvert e^{j\measuredangle H(j\omega)}$, a saída é $y(t) = A\,x(t - t_0)$ onde:
>     $$A = \lvert H(j\omega_0)\rvert \qquad\text{e}\qquad t_0 = -\frac{\measuredangle H(j\omega_0)}{\omega_0}$$
>   - **Nunca esqueça os 2 cuidados em $t_0$:** o sinal de **MENOS** na frente e a **DIVISÃO por $\omega_0$**!
> - **Tipo F2 — Demonstração da Convolução na DTFT (Lista 3 Q8 + Prova 3 Q4):**
>   - Os **5 passos fixos** de $y[n] = x[n] \ast h[n] \implies Y(e^{j\Omega}) = X(e^{j\Omega})H(e^{j\Omega})$:
>     1. $Y(e^{j\Omega}) = \sum_{n=-\infty}^{\infty} y[n]e^{-j\Omega n}$
>     2. Substituir $y[n] = \sum_{k=-\infty}^{\infty} x[k]h[n - k]$
>     3. Inverter a ordem dos somatórios e puxar $x[k]$ para fora do $\sum_n$
>     4. **Mudança de variável $m = n - k$** $\implies$ **$n = m + k$** (sinal de **MAIS**!) e limites continuam **$-\infty$ até $+\infty$** (nunca $-k$!):
>        $$\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m + k)}\right)$$
>     5. Quebrar $e^{-j\Omega(m+k)} = e^{-j\Omega m}\cdot e^{-j\Omega k}$ e puxar $e^{-j\Omega k}$ para fora do $\sum_m \implies X(e^{j\Omega})\cdot H(e^{j\Omega})$!

- [ ] **S11 — Questão 4 ([OFICIAL — 3ª PROVA Q4 + LISTA 3 Q8] Demonstração da Convolução na DTFT)**  
Na demonstração da propriedade da convolução para a DTFT ($y[n] = x[n] \ast h[n] \implies Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$), após inverter a ordem dos somatórios chega-se a:
$$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{n=-\infty}^{+\infty} h[n - k]\,e^{-j\Omega n}\right)$$
Assinale a alternativa que executa **corretamente** a mudança de variável $m = n - k$ e a fatoração final que conclui a demonstração:
- **A)** Com $m = n - k$, temos $n = m - k$, obtendo $\displaystyle\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m - k)}\right) = X(e^{j\Omega})\,H(e^{j\Omega})$.
- **B)** Com $m = n - k$, o limite inferior muda para $m = -k$, obtendo $\displaystyle\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-k}^{\infty} h[m]\,e^{-j\Omega(m + k)}\right)$.
- **C)** Com $m = n - k$, temos $n = m + k$ e os limites permanecem de $-\infty$ até $+\infty$, obtendo $\displaystyle\sum_{k=-\infty}^{\infty} x[k]\left(\sum_{m=-\infty}^{\infty} h[m]\,e^{-j\Omega(m + k)}\right)$; quebrando $e^{-j\Omega(m+k)} = e^{-j\Omega m}e^{-j\Omega k}$ e puxando $e^{-j\Omega k}$ para fora do somatório em $m$, conclui-se $Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$.
- **D)** Com $m = n - k$, mantém-se $h[m - k]\,e^{-j\Omega m}$ dentro do somatório interno, fatorando $e^{-j\Omega m}$ para fora do somatório em $k$.
- **E)** Com $m = n - k$, obtém-se $Y(e^{j\Omega}) = X(e^{j\Omega}) + H(e^{j\Omega})$, pois os dois somatórios se somam após a separação das exponenciais.

> [!success]- Conferir Apenas o Gabarito (S11-Q4)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q4)
> **Passo 4 e Passo 5 em câmera lenta (Lista 3 Q8 + Prova 3 Q4):**
> - **Mudança de variável $m = n - k$:**
>   - Isolando $n$: **$n = m + k$** *(atenção: passa o $-k$ para o outro lado virando **$+k$**!)*.
>   - Limites: com $k$ fixo, quando $n$ vai de $-\infty$ até $+\infty$, $m = n - k$ continua indo de **$-\infty$ até $+\infty$**!
>   $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega(m + k)}\right)$$
> - **Quebrar a exponencial e puxar $e^{-j\Omega k}$ para fora do $\sum_m$** (pois $e^{-j\Omega k}$ não depende de $m$!):
>   $$Y(e^{j\Omega}) = \underbrace{\left(\sum_{k=-\infty}^{+\infty} x[k]\,e^{-j\Omega k}\right)}_{=\,X(e^{j\Omega})} \cdot \underbrace{\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega m}\right)}_{=\,H(e^{j\Omega})} = X(e^{j\Omega})\cdot H(e^{j\Omega}) \qquad \text{(C.Q.D.)}$$
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** errou o sinal ao isolar $n$ ($m - k$ em vez de $m + k$).
> - **B) Incorreta:** alterou erroneamente o limite inferior para $m = -k$ (em vez de $-\infty$).
> - **C) Correta:** todos os detalhes de $n = m + k$, limites $(-\infty, +\infty)$, quebra da exponencial e fatoração estão 100% exatos!
> - **D) Incorreta:** não substituiu $n - k = m$ dentro de $h[\cdot]$.
> - **E) Incorreta:** os dois somatórios se **multiplicam** ($X\cdot H$), não se somam!

---

## PARTE II — Questões OFICIAIS da 3ª Lista de Exercícios (Exatas!)

- [ ] **S11 — Questão 5 ([OFICIAL — 3ª LISTA Q3] Pulso Retangular Numérico ($T_0 = 1	ext{{ s}}, T = 0{{,}}25	ext{{ s}}$): $a_0$, $a_k$, 1º Nulo e Fase)**  
O pulso retangular contínuo $x(t) = 1$ para $-T/2 \le t \le T/2$ ($0$ fora), cuja CTFT é $X(j\omega) = \dfrac{2\sin(\omega T/2)}{\omega}$, é tornado periódico com **$T_0 = 1\text{ s}$** ($\omega_0 = 2\pi\text{ rad/s}$) e largura **$T = 0{,}25\text{ s}$**. Sobre os coeficientes $a_k$ da Série de Fourier, assinale a alternativa **correta**:
- **A)** $a_0 = 0{,}25$, $a_k = X(j2\pi k) = \dfrac{\sin(k\pi/4)}{k\pi}$, o 1º nulo ocorre em $k = \pm 2$ e $\angle a_5 = 0\text{ rad}$.
- **B)** $a_0 = 0{,}25$, $a_k = X(j2\pi k) = \dfrac{\sin(k\pi/4)}{k\pi}$, o 1º nulo ocorre em $k = \pm 4$ e $\angle a_5 = 0\text{ rad}$.
- **C)** $a_0 = 0{,}25$, $a_k = X(j2\pi k) = \dfrac{\sin(k\pi/4)}{k\pi}$, o 1º nulo ocorre em $k = \pm 4$ e $\angle a_5 = \pm\pi\text{ rad}$.
- **D)** $a_0 = 0{,}5$, $a_k = \dfrac{1}{4}X(j2\pi k)$, o 1º nulo ocorre em $k = \pm 4$ e $\angle a_5 = \pm\pi\text{ rad}$.
- **E)** $a_0 = 0{,}25$, $a_k = \dfrac{\sin(k\pi/2)}{k\pi}$, o 1º nulo ocorre em $k = \pm 2$ e $\angle a_5 = \pm\pi\text{ rad}$.

> [!success]- Conferir Apenas o Gabarito (S11-Q5)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q5)
> **Passo 1 — Componente DC ($k = 0$):**
> $$a_0 = \frac{T}{T_0} = \frac{0{,}25}{1} = \mathbf{0{,}25}$$
>
> ---
>
> **Passo 2 — Relação com a CTFT ($T_0 = 1$, $\omega_0 = 2\pi$, $T = 0{,}25 = \frac{1}{4}$):**
> $$a_k = \frac{1}{T_0}\,X(jk\omega_0) = \frac{1}{1}\,X(j2\pi k) = \frac{2\sin\!\left(2\pi k\cdot\frac{1/4}{2}\right)}{2\pi k} = \mathbf{\frac{\sin(k\pi/4)}{k\pi}}$$
>
> ---
>
> **Passo 3 — Achar o 1º nulo espectral:**
> - Qual o menor inteiro $k > 0$ que faz $\dfrac{k\pi}{4}$ virar um múltiplo inteiro de $\pi$?
> - Testando: $k = 1, 2, 3$ dão frações quebradas; em **$k = 4$**, $\dfrac{4\pi}{4} = \pi \implies \sin(\pi) = 0 \implies \mathbf{k = \pm 4}$! *(Atalho: $T_0 / T = 1 / 0{,}25 = 4$!)*
>
> ---
>
> **Passo 4 — Fase de $a_5$ (logo após cruzar o 1º nulo $k = 4$!):**
> - Para $k = 5$: o ângulo dentro do seno é $\dfrac{5\pi}{4} = 225^\circ$ (3º quadrante $\implies \sin(5\pi/4) < 0$).
> - Como o denominador $5\pi > 0$, temos **$a_5 < 0$** (real negativo!) $\implies \mathbf{\angle a_5 = \pm\pi\text{ rad}}$!
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** errou o 1º nulo ($k = \pm 2$ em vez de $\pm 4$) e a fase de $a_5$.
> - **B) Incorreta:** esqueceu que depois do 1º nulo ($k = 4$), $a_5$ fica negativo e a fase salta para $\pm\pi$!
> - **C) Correta:** todos os 4 itens 100% exatos!
> - **D) Incorreta:** errou $a_0$ e dividiu por $4$ em vez de $T_0 = 1$.
> - **E) Incorreta:** esqueceu de dividir $T$ por $2$ dentro do seno ($\omega T/2$, não $\omega T$!).

---

- [ ] **S11 — Questão 6 ([OFICIAL — 3ª LISTA Q4 / PROVA ANTIGA Q1] Demonstração da Forma Compacta de Sinal Real)**  
Na demonstração de que qualquer sinal contínuo periódico real $x(t) = \sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$ pode ser escrito como $x(t) = a_0 + \sum_{k=1}^{+\infty} A_k\cos(k\omega_0 t + \theta_k)$, qual passo algébrico justifica **simultaneamente** o desaparecimento da parte imaginária e o aparecimento do fator $2$ em $A_k = 2\lvert a_k\rvert$?
- **A)** Como $x(t)$ é real, $a_k = 0$ para todo $k < 0$, restando apenas o somatório de $k = 1$ até $+\infty$.
- **B)** A partir de $x(t) = x^{\ast}(t)$ obtém-se $a_{-k} = a_k^{\ast}$; escrevendo $a_k = \lvert a_k\rvert e^{j\theta_k}$ e $a_{-k} = \lvert a_k\rvert e^{-j\theta_k}$, cada par simétrico $(+k, -k)$ combina-se como $\lvert a_k\rvert\big(e^{j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\big) = 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$ pela fórmula de Euler.
- **C)** Assume-se obrigatoriamente que $x(t)$ é par, tornando $a_k$ real positivo ($\theta_k = 0$) e duplicando cada termo para $2a_k\cos(k\omega_0 t)$.
- **D)** O fator $2$ vem de multiplicar toda a série por $2$ e dividir o período $T_0$ por $2$, de modo que $A_0 = 2a_0$ e $A_k = 2\lvert a_k\rvert$.
- **E)** Substitui-se $e^{jk\omega_0 t} = \cos(k\omega_0 t)$ diretamente, desprezando o termo $j\sin(k\omega_0 t)$ sem usar os índices negativos $k < 0$.

> [!success]- Conferir Apenas o Gabarito (S11-Q6)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q6)
> **Os 6 passos da demonstração (Lista 3 Q4):**
> 1. $x(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$
> 2. Como $x(t)$ é real: $x^{\ast}(t) = x(t) \implies \sum_k a_k^{\ast} e^{-jk\omega_0 t} = \sum_k a_k e^{jk\omega_0 t}$.
> 3. Trocando $m = -k$ no lado esquerdo e comparando coeficientes: **$a_{-k} = a_k^{\ast}$** (e $a_0 \in \mathbb{R}$).
> 4. Quebrando em $k = 0$ + pares $(+k, -k)$ para $k \ge 1$: $a_0 + \sum_{k=1}^{\infty}(a_k e^{jk\omega_0 t} + a_k^{\ast} e^{-jk\omega_0 t})$.
> 5. Passando para forma polar ($a_k = \lvert a_k\rvert e^{j\theta_k}$ e $a_k^{\ast} = \lvert a_k\rvert e^{-j\theta_k}$):
>    $$\lvert a_k\rvert\Big(e^{+j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\Big)$$
> 6. Fechando por Euler ($e^{+j\alpha} + e^{-j\alpha} = 2\cos\alpha$): **$= 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$** (real puro e com o fator $2$!).
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** os coeficientes para $k < 0$ **não** são zero — são justamente os conjugados $a_k^{\ast}$ necessários para cancelar a parte imaginária!
> - **B) Correta:** descreve exatamente a fusão do par $(+k, -k)$ em $2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$!
> - **C) Incorreta:** não exige que $x(t)$ seja par nem que $\theta_k = 0$.
> - **D) Incorreta:** $A_0 = a_0$ (o termo $k = 0$ não tem par negativo, logo **não** ganha fator $2$!).
> - **E) Incorreta:** descartar $j\sin$ sem somar $+k$ e $-k$ está matematicamente errado!

---

- [ ] **S11 — Questão 7 ([OFICIAL — 3ª LISTA Q2] Gráficos de Magnitude/Fase e Conclusões ($N = 5$))**  
Considere o filtro FIR discreto $h[n] = 1$ para $0 \le n \le 4$ ($N = 5$, $0$ fora), cuja resposta em frequência é $H(e^{j\Omega}) = e^{-j2\Omega}\,\dfrac{\sin(5\Omega/2)}{\sin(\Omega/2)}$ para $\Omega \ne 2\pi k$. Analisando os gráficos de magnitude $\lvert H(e^{j\Omega})\rvert$ e fase $\measuredangle H(e^{j\Omega})$ no intervalo fundamental $[-\pi, +\pi]$, assinale a alternativa **correta**:
- **A)** O filtro é **passa-baixas** (pico $5$ em $\Omega = 0$), periódico de período $2\pi$, zera em $\Omega = \pm\dfrac{2\pi}{5}$ e $\pm\dfrac{4\pi}{5}$, e sua fase tem inclinação constante $-2$ no lóbulo principal $\left(-\dfrac{2\pi}{5}, +\dfrac{2\pi}{5}\right)$ com saltos de $\pm\pi$ nos cruzamentos por zero.
- **B)** O filtro tem pico $5$ em $\Omega = 0$, zera em $\Omega = \pm\dfrac{2\pi}{5}$ e $\pm\dfrac{4\pi}{5}$, mas sua fase é a reta contínua $-2\Omega$ em todo $[-\pi, +\pi]$, sem nenhum salto.
- **C)** O filtro é **passa-altas** com pico em $\Omega = \pm\pi$, e aumentar $N$ torna o lóbulo principal mais **largo**.
- **D)** A magnitude $\lvert H(e^{j\Omega})\rvert$ assume valores negativos entre $\dfrac{2\pi}{5}$ e $\dfrac{4\pi}{5}$, e o atraso de grupo é de $2{,}5$ amostras.
- **E)** O espectro não é periódico em $\Omega$, possui pico $4$ em $\Omega = 0$ e zeros apenas em $\Omega = \pm\dfrac{\pi}{2}$.

> [!success]- Conferir Apenas o Gabarito (S11-Q7)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q7)
> **Conferência dos 4 pontos dos gráficos (Lista 3 Q2 com $N = 5$):**
> - **Pico em $\Omega = 0$ e periodicidade:** $H(e^{j0}) = \sum_{n=0}^{4} 1 = \mathbf{5}$ (caráter **passa-baixas!**) e toda DTFT é periódica em **$2\pi$**.
> - **Zeros em $[-\pi, +\pi]$ ($\Omega \ne 0$):** $\sin(5\Omega/2) = 0 \iff \frac{5\Omega}{2} = m\pi \iff \Omega = \frac{2\pi m}{5} \implies \mathbf{\pm\dfrac{2\pi}{5},\; \pm\dfrac{4\pi}{5}}$.
> - **Fase:** a exponencial $e^{-j2\Omega}$ dá a reta de inclinação **$-\frac{N-1}{2} = -2$** (atraso constante de $2$ amostras) no lóbulo central; a cada zero, a fração $\frac{\sin(5\Omega/2)}{\sin(\Omega/2)}$ troca de sinal e gera **saltos verticais de $\pm\pi$**!
> - **Magnitude:** como é módulo $\lvert H\rvert$, é **sempre $\ge 0$**!
>
> ---
>
> **Análise das alternativas:**
> - **A) Correta:** todos os 4 pontos de magnitude, zeros, fase e periodicidade estão perfeitos!
> - **B) Incorreta:** esqueceu os saltos de $\pm\pi$ nos cruzamentos por zero!
> - **C) Incorreta:** é passa-baixas (não passa-altas), e aumentar $N$ **estreita** o lóbulo principal ($\frac{2\pi}{N}$ diminui!).
> - **D) Incorreta:** magnitude nunca é negativa, e o atraso é $\frac{5 - 1}{2} = 2$ amostras (não $2{,}5$).
> - **E) Incorreta:** DTFT é sempre periódica em $2\pi$, pico é $5$ e zeros são $\pm\frac{2\pi}{5}, \pm\frac{4\pi}{5}$.

---

## PARTE III — Variações Adaptadas da 3ª Lista (Criadas com Números Novos para Treino!)

### Bloco A (Adaptadas da Lista 3 Q5) — Série de Fourier por Euler (SEM Integral!)

> [!tip] Quando reconhecer este Bloco + Qual método e fórmulas usar
> **Você reconhece este bloco quando:** o enunciado trabalha com um sinal periódico contínuo formado por **poucos senos/cossenos** (ou poucos coeficientes $a_k$ não nulos) e **NÃO** tem sinal definido por chaves/trechos. Aqui você **NUNCA faz integral** — resolve tudo só com **Euler** e **Rosa dos Ventos**!
>
> **Existem 2 direções (Ida e Volta) usando o mesmo raciocínio:**
> - **Direção 1 — IDA (Ex. 3.3): dá $x(t)$ em senos/cossenos $\to$ pede $\omega_0$ e os coeficientes $a_k$:**
>   1. **Constante DC** solta é automaticamente **$a_0$** (e **NÃO entra** no MDC!).
>   2. **Achar $\omega_0$:** coloque todas as frequências oscilatórias no mesmo denominador e faça:
>      $$\omega_0 = \frac{\text{MDC}(\text{numeradores})}{\text{denominador comum}}\,\pi$$
>   3. **Abrir por Euler** (lembrando sempre que $\dfrac{1}{j} = -j$!):
>      $$\cos\theta = \frac{1}{2}e^{+j\theta} + \frac{1}{2}e^{-j\theta} \qquad\text{e}\qquad \sin\theta = \frac{1}{2j}e^{+j\theta} - \frac{1}{2j}e^{-j\theta} = \left(-\frac{j}{2}\right)e^{+j\theta} + \left(+\frac{j}{2}\right)e^{-j\theta}$$
>   4. **Ler quem multiplica $e^{jk\omega_0 t}$:** esse número é exatamente $a_k$!
> - **Direção 2 — VOLTA (Ex. 3.1 e Ex. 3.21): dá $T$ e os coeficientes $a_k$ de um sinal REAL $\to$ pede $x(t)$ em soma de cossenos:**
>   1. **Achar $\omega_0 = \dfrac{2\pi}{T}$.**
>   2. **Olhar APENAS $k \ge 0$** *(os índices negativos $-k$ já entram automaticamente no fator $2$!)*.
>   3. **$k = 0$ (DC):** copia $A_0 = a_0$ (**sem** multiplicar por $2$!).
>   4. **Cada $k > 0$ não nulo:** passe $a_k$ para forma polar (Rosa dos Ventos: $+A \to 0$, $+Aj \to +\frac{\pi}{2}$, $-A \to \pi$, $-Aj \to -\frac{\pi}{2}$) e jogue direto em:
>      $$2\lvert a_k\rvert\cos(k\omega_0 t + \phi_k)$$

- [ ] **S11 — Questão 8 ([ADAPTADA — LISTA 3 Q5 / EX. 3.3] Ida: MDC + Euler (Números Novos))**  
Para o sinal contínuo periódico $x(t) = 3 + 4\cos\!\left(\dfrac{4\pi}{5}t\right) + 2\sin\!\left(\dfrac{6\pi}{5}t\right)$, determine a frequência fundamental $\omega_0$ e todos os coeficientes não nulos $a_k$ da Série Exponencial de Fourier:
- **A)** $\omega_0 = \dfrac{\pi}{5}\text{ rad/s}$; $\;a_0 = 3$, $a_{\pm 4} = 2$, $a_6 = -j$, $a_{-6} = +j$
- **B)** $\omega_0 = \dfrac{2\pi}{5}\text{ rad/s}$; $\;a_0 = 3$, $a_{\pm 2} = 2$, $a_3 = +j$, $a_{-3} = -j$
- **C)** $\omega_0 = \dfrac{2\pi}{5}\text{ rad/s}$; $\;a_0 = 3$, $a_{\pm 2} = 2$, $a_3 = -j$, $a_{-3} = +j$
- **D)** $\omega_0 = \dfrac{2\pi}{5}\text{ rad/s}$; $\;a_0 = 3$, $a_{\pm 2} = 4$, $a_3 = -2j$, $a_{-3} = +2j$
- **E)** $\omega_0 = \dfrac{12\pi}{5}\text{ rad/s}$; $\;a_0 = 3$, $a_{\pm 2} = 2$, $a_3 = -j$, $a_{-3} = +j$

> [!success]- Conferir Apenas o Gabarito (S11-Q8)
> **Alternativa C**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q8)
> **Passo 1 — Achar $\omega_0$ pelo MDC (atenção: $\text{MDC}(4, 6) = 2$, NÃO $1$!):**
> - A constante $3$ é DC ($k = 0$) e **não** entra no MDC.
> - As frequências oscilatórias são $\dfrac{4\pi}{5}$ e $\dfrac{6\pi}{5}$ (já estão no mesmo denominador $5$).
> - Como $\text{MDC}(4, 6) = 2$:
>   $$\omega_0 = \frac{\text{MDC}(4, 6)}{5}\pi = \mathbf{\frac{2\pi}{5}\text{ rad/s}}$$
> - Conferindo os múltiplos $k$:
>   - $\dfrac{4\pi}{5} = \mathbf{2}\cdot\dfrac{2\pi}{5} = 2\omega_0 \implies k = \pm 2$
>   - $\dfrac{6\pi}{5} = \mathbf{3}\cdot\dfrac{2\pi}{5} = 3\omega_0 \implies k = \pm 3$
>
> ---
>
> **Passo 2 — Abrir $\cos$ e $\sin$ por Euler:**
> - Cosseno: $4\cos(2\omega_0 t) = 4\left(\dfrac{e^{j2\omega_0 t} + e^{-j2\omega_0 t}}{2}\right) = 2e^{j2\omega_0 t} + 2e^{-j2\omega_0 t}$
> - Seno *(lembrando $\frac{1}{j} = -j$)*: $2\sin(3\omega_0 t) = 2\left(\dfrac{e^{j3\omega_0 t} - e^{-j3\omega_0 t}}{2j}\right) = \dfrac{1}{j}e^{j3\omega_0 t} - \dfrac{1}{j}e^{-j3\omega_0 t} = (-j)e^{j3\omega_0 t} + (+j)e^{-j3\omega_0 t}$
>
> ---
>
> **Passo 3 — Ler os coeficientes $a_k$:**
> - **$a_0 = 3$**
> - **$a_2 = 2$** e **$a_{-2} = 2$**
> - **$a_3 = -j$** e **$a_{-3} = +j$** *(conferência de sinal real: $a_{-3} = a_3^{\ast}$!)*
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** esqueceu que $\text{MDC}(4, 6) = 2$ (usou $\frac{\pi}{5}$, que não é a **maior** frequência fundamental!).
> - **B) Incorreta:** errou o sinal de $\frac{1}{j} = -j$ em $a_{\pm 3}$.
> - **C) Correta:** $\omega_0 = \frac{2\pi}{5}$ e todos os coeficientes exatos!
> - **D) Incorreta:** esqueceu o denominador $2$ das fórmulas de Euler.
> - **E) Incorreta:** usou MMC em vez de MDC!

---

- [ ] **S11 — Questão 9 ([ADAPTADA — LISTA 3 Q5 / EX. 3.1 e 3.21] Volta: Coeficientes $	o$ Cossenos (Números Novos))**  
Um sinal contínuo periódico real $x(t)$ possui período fundamental $T = 10\text{ s}$ e seus únicos coeficientes não nulos da Série Exponencial de Fourier são:
$$a_0 = 1, \qquad a_1 = a_{-1}^{\ast} = -3j, \qquad a_4 = a_{-4} = 5$$
Expresse $x(t)$ na forma $x(t) = A_0 + \displaystyle\sum_{k \ge 1} A_k\cos(\omega_k t + \phi_k)$:
- **A)** $x(t) = 2 + 6\cos\!\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right) + 10\cos\!\left(\dfrac{4\pi}{5}t\right)$
- **B)** $x(t) = 1 + 6\cos\!\left(\dfrac{\pi}{5}t + \dfrac{\pi}{2}\right) + 10\cos\!\left(\dfrac{4\pi}{5}t\right)$
- **C)** $x(t) = 1 + 3\cos\!\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right) + 5\cos\!\left(\dfrac{4\pi}{5}t\right)$
- **D)** $x(t) = 1 + 6\cos\!\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right) + 10\cos\!\left(\dfrac{4\pi}{5}t\right)$
- **E)** $x(t) = 1 + 6\cos\!\left(\dfrac{\pi}{10}t - \dfrac{\pi}{2}\right) + 10\cos\!\left(\dfrac{2\pi}{5}t\right)$

> [!success]- Conferir Apenas o Gabarito (S11-Q9)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q9)
> **Passo 1 — Frequência fundamental:**
> $$\omega_0 = \frac{2\pi}{T} = \frac{2\pi}{10} = \mathbf{\frac{\pi}{5}\text{ rad/s}}$$
>
> ---
>
> **Passo 2 — Converter olhando apenas $k \ge 0$ (pois $x(t)$ é REAL!):**
> - **Termo $k = 0$ (DC):** $A_0 = a_0 = \mathbf{1}$ *(NUNCA multiplica $a_0$ por $2$!)*.
> - **Par $k = \pm 1$:** olhamos $a_1 = -3j = 3\,e^{-j\pi/2}$ *(na Rosa dos Ventos, $-Aj$ está no sul $\to -\frac{\pi}{2}$!)*:
>   - Amplitude: $A_1 = 2\lvert a_1\rvert = 2\cdot 3 = \mathbf{6}$
>   - Frequência: $\omega_1 = 1\cdot\frac{\pi}{5} = \mathbf{\frac{\pi}{5}}$
>   - Fase: $\phi_1 = \mathbf{-\frac{\pi}{2}}$
>   - Termo: $6\cos\!\left(\dfrac{\pi}{5}t - \dfrac{\pi}{2}\right)$
> - **Par $k = \pm 4$:** olhamos $a_4 = +5 = 5\,e^{j0}$ *(real positivo $\to$ fase $0$!)*:
>   - Amplitude: $A_4 = 2\lvert a_4\rvert = 2\cdot 5 = \mathbf{10}$
>   - Frequência: $\omega_4 = 4\cdot\frac{\pi}{5} = \mathbf{\frac{4\pi}{5}}$
>   - Fase: $\phi_4 = \mathbf{0}$
>   - Termo: $10\cos\!\left(\dfrac{4\pi}{5}t\right)$
>
> ---
>
> **Passo 3 — Somar tudo:**
> $$x(t) = \mathbf{1 + 6\cos\!\left(\frac{\pi}{5}t - \frac{\pi}{2}\right) + 10\cos\!\left(\frac{4\pi}{5}t\right)}$$
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** multiplicou indevidamente o termo DC $a_0 = 1$ por $2$.
> - **B) Incorreta:** errou a fase de $-3j$ (usou $+\frac{\pi}{2}$ em vez de $-\frac{\pi}{2}$).
> - **C) Incorreta:** esqueceu o fator $2$ em $A_k = 2\lvert a_k\rvert$!
> - **D) Correta.**
> - **E) Incorreta:** calculou $\omega_0 = \frac{\pi}{T}$ em vez de $\frac{2\pi}{T}$!

---

### Bloco B (Adaptada da Lista 3 Q5) — Integral Direta da Série de Fourier (Onda Quadrada)

> [!tip] Quando reconhecer este Bloco + Qual método e fórmulas usar
> **Você reconhece este bloco quando:** o sinal periódico $x(t)$ é dado por **chaves / trechos constantes** dentro de um período $T_0$ (ex.: vale $+V$ na 1ª metade e $-V$ na 2ª metade). Aqui você **precisa fazer a integral de análise**!
>
> **Receita fixa de 4 passos (nunca se perca nos sinais!):**
> 1. **Achar $T_0$ e $\omega_0 = \dfrac{2\pi}{T_0}$** e calcular **$a_0$ separado** (área líquida $\div T_0$; em onda quadrada simétrica $+V$/$-V$, $a_0 = 0$!).
> 2. **Montar a integral de análise para $k \ne 0$** quebrando nos dois intervalos:
>    $$a_k = \frac{1}{T_0}\left(\int_{\text{trecho 1}} (+V)e^{-jk\omega_0 t}\,dt + \int_{\text{trecho 2}} (-V)e^{-jk\omega_0 t}\,dt\right)$$
> 3. **Integrar e puxar o denominador comum $(-jk\omega_0)$ para fora** (junto com $\frac{V}{T_0}$), mantendo parênteses nos dois blocos!
> 4. **Usar a Rosa dos Ventos para múltiplos de $\pi$:**
>    $$e^{-j2k\pi} = +1 \qquad\text{e}\qquad e^{-jk\pi} = (-1)^k$$
>    Depois separar **$k$ par** ($(-1)^k = +1 \implies a_k = 0$) e **$k$ ímpar** ($(-1)^k = -1$) e lembrar de **$\dfrac{1}{j} = -j$**!

- [ ] **S11 — Questão 10 ([ADAPTADA — LISTA 3 Q5 / EX. 3.4] Integral da CTFS de Onda Quadrada (Números Novos))**  
Use a equação de análise da Série de Fourier $a_k = \dfrac{1}{T_0}\displaystyle\int_{T_0} x(t)\,e^{-jk\omega_0 t}\,dt$ para o sinal contínuo periódico com frequência fundamental $\omega_0 = \pi\text{ rad/s}$ ($T_0 = 2\text{ s}$) definido por:
$$x(t) = \begin{cases} +2, & 0 \le t < 1 \\ -2, & 1 \le t < 2 \end{cases}$$
Determine os coeficientes $a_k$ de $x(t)$:
- **A)** $a_0 = 0$; para $k \ne 0$: $a_k = -\dfrac{4j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.
- **B)** $a_0 = 0$; para $k \ne 0$: $a_k = +\dfrac{4j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.
- **C)** $a_0 = 0$; para $k \ne 0$: $a_k = -\dfrac{2j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.
- **D)** $a_0 = 0$; para $k \ne 0$: $a_k = -\dfrac{4j}{k\pi}$ se $k$ for **par**, e $a_k = 0$ se $k$ for **ímpar**.
- **E)** $a_0 = 2$; para $k \ne 0$: $a_k = -\dfrac{4j}{k\pi}$ se $k$ for **ímpar**, e $a_k = 0$ se $k$ for **par**.

> [!success]- Conferir Apenas o Gabarito (S11-Q10)
> **Alternativa A**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q10)
> **Passo 1 — Caso $k = 0$ ($a_0$):**
> $$a_0 = \frac{1}{2}\left(\int_{0}^{1} 2\,dt + \int_{1}^{2} (-2)\,dt\right) = \frac{2 - 2}{2} = \mathbf{0}$$
>
> ---
>
> **Passo 2 — Integral para $k \ne 0$ (sinais em câmera lenta!):**
> - Quebrando nos dois trechos e puxando o $2$ para fora ($\frac{1}{2}\cdot 2 = 1$!):
>   $$a_k = \frac{1}{2}\left(\int_{0}^{1} 2\,e^{-jk\pi t}\,dt - \int_{1}^{2} 2\,e^{-jk\pi t}\,dt\right) = \int_{0}^{1} e^{-jk\pi t}\,dt - \int_{1}^{2} e^{-jk\pi t}\,dt$$
> - Integrando e puxando o denominador comum $-jk\pi$ para fora:
>   $$a_k = \frac{1}{-jk\pi}\left(\Big[e^{-jk\pi t}\Big]_{0}^{1} - \Big[e^{-jk\pi t}\Big]_{1}^{2}\right) = \frac{1}{-jk\pi}\Big[\big(e^{-jk\pi} - 1\big) - \big(e^{-j2k\pi} - e^{-jk\pi}\big)\Big]$$
> - Trocando $e^{-j2k\pi} = 1$ e $e^{-jk\pi} = (-1)^k$ e distribuindo o menos no 2º parêntese:
>   $$a_k = \frac{1}{-jk\pi}\Big[(-1)^k - 1 - 1 + (-1)^k\Big] = \frac{2\big((-1)^k - 1\big)}{-jk\pi}$$
> - Subindo o sinal de menos do denominador (inverte a subtração em cima!):
>   $$a_k = \frac{2\big(1 - (-1)^k\big)}{jk\pi}$$
>
> ---
>
> **Passo 3 — Separar $k$ par e $k$ ímpar (usando $\frac{1}{j} = -j$):**
> - **$k$ par:** $(-1)^k = +1 \implies a_k = \dfrac{2(1 - 1)}{jk\pi} = \mathbf{0}$.
> - **$k$ ímpar:** $(-1)^k = -1 \implies a_k = \dfrac{2(1 - (-1))}{jk\pi} = \dfrac{4}{jk\pi} = \mathbf{-\dfrac{4j}{k\pi}}$.
>
> ---
>
> **Análise das alternativas:**
> - **A) Correta!** *(Note o padrão geral de onda quadrada $+V$/$-V$: para $k$ ímpar, dá sempre $-\frac{2Vj}{k\pi}$! Com $V = 2 \implies -\frac{4j}{k\pi}$!)*
> - **B) Incorreta:** errou $\frac{1}{j} = -j$.
> - **C) Incorreta:** esqueceu de multiplicar pela altura $V = 2$ (calculou para $\pm 1$).
> - **D) Incorreta:** trocou par com ímpar.
> - **E) Incorreta:** errou $a_0$ (a média de $+2$ e $-2$ em metades iguais é $0$, não $2$).

---

### Bloco E1 (Adaptada da Lista 3 Q6) — DTFT de Poucas Amostras (SEM PG!)

- [ ] **S11 — Questão 11 ([ADAPTADA — LISTA 3 Q6 / EX. 3.38] DTFT de 5 Amostras Sem PG (Números Novos))**  
Considere o SLIT discreto com resposta ao impulso:
$$h[n] = \begin{cases} +2, & 0 \le n \le 2 \\ -2, & -2 \le n \le -1 \\ 0, & \text{caso contrário} \end{cases}$$
Determine a expressão simplificada de sua resposta em frequência $H(e^{j\Omega})$:
- **A)** $H(e^{j\Omega}) = 2 + 4j\big[\sin(\Omega) + \sin(2\Omega)\big]$
- **B)** $H(e^{j\Omega}) = 2 - 4j\big[\sin(\Omega) + \sin(2\Omega)\big]$
- **C)** $H(e^{j\Omega}) = 2 + 4\big[\cos(\Omega) + \cos(2\Omega)\big]$
- **D)** $H(e^{j\Omega}) = 2 - 2j\big[\sin(\Omega) + \sin(2\Omega)\big]$
- **E)** $H(e^{j\Omega}) = -4j\big[\sin(\Omega) + \sin(2\Omega)\big]$

> [!success]- Conferir Apenas o Gabarito (S11-Q11)
> **Alternativa B**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q11)
> **Passo 1 — Listar as 5 amostras não nulas:**
> - $h[-2] = -2$, $\;h[-1] = -2$, $\;h[0] = +2$, $\;h[1] = +2$, $\;h[2] = +2$.
>
> ---
>
> **Passo 2 — Abrir $H(e^{j\Omega}) = \displaystyle\sum_{n=-2}^{2} h[n]\,e^{-j\Omega n}$ termo a termo (atenção ao sinal em $n < 0$!):**
> - $n = -2$: $(-2)e^{-j\Omega(-2)} = -2e^{+j2\Omega}$
> - $n = -1$: $(-2)e^{-j\Omega(-1)} = -2e^{+j\Omega}$
> - $n = 0$: $(+2)e^{0} = +2$
> - $n = +1$: $(+2)e^{-j\Omega}$
> - $n = +2$: $(+2)e^{-j2\Omega}$
>
> ---
>
> **Passo 3 — Agrupar pares simétricos e fechar com $e^{-j\theta} - e^{+j\theta} = -2j\sin(\theta)$:**
> $$H(e^{j\Omega}) = 2 + 2\underbrace{\big(e^{-j\Omega} - e^{+j\Omega}\big)}_{=\,-2j\sin(\Omega)} + 2\underbrace{\big(e^{-j2\Omega} - e^{+j2\Omega}\big)}_{=\,-2j\sin(2\Omega)}$$
> $$H(e^{j\Omega}) = \mathbf{2 - 4j\big[\sin(\Omega) + \sin(2\Omega)\big]}$$
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** errou o sinal de $e^{-j\theta} - e^{+j\theta} = -2j\sin\theta$ (colocou $+4j$).
> - **B) Correta.**
> - **C) Incorreta:** fechou em cosseno em vez de seno (os sinais de $+n$ e $-n$ são **opostos**, logo vira seno!).
> - **D) Incorreta:** esqueceu o fator $2$ de Euler ($2\cdot(-2j) = -4j$, não $-2j$).
> - **E) Incorreta:** esqueceu o termo central $h[0] = 2$!

---

### Bloco F1 (Adaptada da Lista 3 Q7) — Cosseno em SLIT Real (Ganho $A$ e Atraso $t_0$)

- [ ] **S11 — Questão 12 ([ADAPTADA — LISTA 3 Q7 / EX. 6.1] Ganho $A$ e Atraso $t_0$ em SLIT Real (Fórmulas Exatas + Aplicação))**  
Um SLIT contínuo com resposta ao impulso **real** $h(t)$ e resposta em frequência $H(j\omega) = \lvert H(j\omega)\rvert e^{j\measuredangle H(j\omega)}$ recebe a entrada $x(t) = \cos(4t + \phi_0)$, produzindo a saída $y(t) = A\,x(t - t_0)$. Sabendo que em $\omega_0 = 4\text{ rad/s}$ o sistema apresenta $H(j4) = 3\,e^{-j\pi/3}$, assinale a alternativa que traz as expressões gerais de $A$ e $t_0$ e seus respectivos valores numéricos:
- **A)** $A = \lvert H(j\omega_0)\rvert = 3$ e $t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0} = +\dfrac{\pi}{3}\text{ s}$
- **B)** $A = \lvert H(j\omega_0)\rvert = 3$ e $t_0 = +\dfrac{\measuredangle H(j\omega_0)}{\omega_0} = -\dfrac{\pi}{12}\text{ s}$
- **C)** $A = 2\lvert H(j\omega_0)\rvert = 6$ e $t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0} = +\dfrac{\pi}{12}\text{ s}$
- **D)** $A = \lvert H(j\omega_0)\rvert = 3$ e $t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0} = +\dfrac{\pi}{12}\text{ s}$
- **E)** $A = \lvert H(j\omega_0)\rvert = 3$ e $t_0 = -\omega_0\,\measuredangle H(j\omega_0) = +\dfrac{4\pi}{3}\text{ s}$

> [!success]- Conferir Apenas o Gabarito (S11-Q12)
> **Alternativa D**.

> [!example]- Ver Resolução Passo a Passo e Análise (S11-Q12)
> **Passo 1 — Fórmulas gerais da Lista 3 Q7 (Ex. 6.1):**
> Como $h(t)$ é real ($H(-j\omega_0) = H^{\ast}(j\omega_0)$), a saída para $x(t) = \cos(\omega_0 t + \phi_0)$ é:
> $$y(t) = \lvert H(j\omega_0)\rvert\cos\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$$
> Comparando com $A\,x(t - t_0) = A\cos(\omega_0 t + \phi_0 - \omega_0 t_0)$:
> $$A = \lvert H(j\omega_0)\rvert \qquad\text{e}\qquad t_0 = -\frac{\measuredangle H(j\omega_0)}{\omega_0}$$
>
> ---
>
> **Passo 2 — Substituir os dados ($\omega_0 = 4$, $\lvert H(j4)\rvert = 3$, $\measuredangle H(j4) = -\frac{\pi}{3}$):**
> - **Ganho:** $A = \mathbf{3}$
> - **Atraso:** $t_0 = -\dfrac{-\pi/3}{4} = \mathbf{+\dfrac{\pi}{12}\text{ s}}$
> - **Conferência direta no cosseno:** $3\cos\!\left(4t + \phi_0 - \frac{\pi}{3}\right) = 3\cos\!\left(4\left(t - \frac{\pi}{12}\right) + \phi_0\right) = 3\,x\!\left(t - \frac{\pi}{12}\right)$!
>
> ---
>
> **Análise das alternativas:**
> - **A) Incorreta:** esqueceu de dividir $\frac{\pi}{3}$ por $\omega_0 = 4$!
> - **B) Incorreta:** esqueceu o sinal de menos em $t_0 = -\frac{\measuredangle H}{\omega_0}$.
> - **C) Incorreta:** esqueceu que o $\frac{1}{2}$ do cosseno de Euler corta com o $2$ ao fechar o cosseno ($A = \lvert H\rvert$, não $2\lvert H\rvert$!).
> - **D) Correta.**
> - **E) Incorreta:** multiplicou por $\omega_0$ em vez de dividir!
