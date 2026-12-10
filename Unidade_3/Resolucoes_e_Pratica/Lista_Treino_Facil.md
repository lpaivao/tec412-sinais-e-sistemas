# Lista de Treino Mecânico (Nível Fácil / Fixação) — Unidade 3

**Disciplina:** Sinais e Sistemas (TEC 412) — Prof. Dr. Edgar Silva Júnior  
**Objetivo:** Treino de **aplicação direta e mecânica de fórmulas** (contas curtas de 2 a 6 linhas) para ganhar memória muscular e conseguir resolver toda a **3ª Lista** e a **3ª Prova Antiga** sem olhar o gabarito.  
**Fontes das Questões:** *Oppenheim & Willsky (2ª ed.)* e *Haykin & Van Veen (2ª ed.)*.

---

## Como usar esta lista (para destravar a mão)

1. **Não olhe as resoluções enquanto faz:** Esta lista está dividida em **3 partes** para você não esbarrar na resposta sem querer:
   - **Parte 1:** Apenas os **Enunciados + Caixinha da Fórmula Mecânica** de cada bloco.
   - **Parte 2:** **Gabarito Seco** (só o resultado final, para você conferir em 5 segundos se acertou).
   - **Parte 3:** **Resolução Passo a Passo Completa** (no padrão exato exigido em prova, caso trave em alguma passagem).
2. **Faça bloco por bloco:** Ao terminar as 3 ou 4 questões de um bloco sem errar, faça imediatamente o **"Desafio da Lista/Prova"** indicado no final daquele bloco em uma folha em branco!

---

## Mapa de Destravamento (Treino $\longrightarrow$ Lista 3 e Prova)

| Bloco desta Lista | O que você treina no automático | O que você passa a resolver sem olhar gabarito |
| :--- | :--- | :--- |
| **Bloco 1 (Q1 a Q4)** | Abrir $\operatorname{sen}$ e $\cos$ via Euler + achar $\omega_0$ pelo MDC | **Lista 3 — Q5** (*Oppenheim Ex. 3.3*) |
| **Bloco 2 (Q5 a Q7)** | Converter coeficientes $a_k$ em soma de cossenos ($A_k = 2\lvert a_k\rvert$) | **Lista 3 — Q5** (*Oppenheim Exs. 3.1 e 3.21*) |
| **Bloco 3 (Q8 a Q10)** | Simetria conjugada ($a_{-k}=a_k^*$) + peças isoladas da demonstração | **Prova Antiga — Q1 (4,5 pts)** e **Lista 3 — Q4** |
| **Bloco 4 (Q11 a Q14)** | Integral de $e^{-j\alpha t}$, caso $\alpha=0$, pulso retangular e onda quadrada | **Prova Antiga — Q2 (5,5 pts)**, **Lista 3 — Q3** e **Ex. 3.4** |
| **Bloco 5 (Q15 a Q17)** | Somatório discreto $H(e^{j\Omega})$, pares simétricos e PG + metade do expoente | **Lista 3 — Q2** e **Lista 3 — Q6** (*Oppenheim Ex. 3.38*) |
| **Bloco 6 (Q18 a Q20B)** | Sistema LIT com entrada cosseno/seno ($A$, $t_0$) + **demonstração da convolução na DTFT** | **Lista 3 — Q7** (*Ex. 6.1*) e **Lista 3 — Q8 (NOVA!)** |
| **Bloco 7 (Q21 a Q25)** | **Esboçar gráficos de Magnitude e Fase** (hastes, rebatimento e saltos de $\pi$) | **Prova Antiga — Q2 / Lista 3 — Q3** e **Lista 3 — Q2** |

---

# PARTE 1 — Enunciados para Resolver no Papel

---

## Bloco 1: Achar $\omega_0$ e Coeficientes $a_k$ via Euler (Sem Integral!)

> **Fórmulas mecânicas deste bloco:**
> - $\omega_0 = \dfrac{2\pi}{T_0}$ (se houver várias frequências, coloque no mesmo denominador: $\omega_0 = \dfrac{\text{MDC}(\text{numeradores})}{\text{denominador comum}}\pi$).
> - $\cos\theta = \dfrac{1}{2}e^{j\theta} + \dfrac{1}{2}e^{-j\theta}$
> - $\operatorname{sen}\theta = \dfrac{1}{2j}e^{j\theta} - \dfrac{1}{2j}e^{-j\theta} = \left(-\dfrac{j}{2}\right)e^{j\theta} + \left(+\dfrac{j}{2}\right)e^{-j\theta}$ *(lembre: $\frac{1}{j} = -j$!)*
> - Compare direto com $x(t) = \displaystyle\sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t}$ e leia quem multiplica cada $e^{jk\omega_0 t}$.

**Questão 1** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.3, pág. 113)*  
Considere o sinal periódico contínuo $x(t) = \operatorname{sen}(\omega_0 t)$, cuja frequência fundamental é $\omega_0$. Sem calcular nenhuma integral, expanda $x(t)$ usando a relação de Euler e determine todos os coeficientes da Série de Fourier $a_k$.

**Questão 2** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.25(a,b), pág. 152)*  
Considere os dois sinais contínuos abaixo, ambos com período fundamental $T_0 = \dfrac{1}{2}$:
- **(a)** $x(t) = \cos(4\pi t)$
- **(b)** $y(t) = \operatorname{sen}(4\pi t)$

Determine a frequência fundamental $\omega_0$ e os coeficientes da Série de Fourier de $x(t)$ e de $y(t)$.

**Questão 3** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.4, pág. 113)*  
Seja o sinal periódico de frequência fundamental $\omega_0$:
$$x(t) = 1 + \operatorname{sen}(\omega_0 t) + 2\cos(\omega_0 t) + \cos\left(2\omega_0 t + \frac{\pi}{4}\right)$$
Expanda cada parcela em exponenciais complexas, agrupe os termos de mesma frequência $k\omega_0$ e determine todos os coeficientes $a_k$ (na forma retangular ou polar).

**Questão 4** *(Haykin & Van Veen 2ª ed., Cap. 3, Prob. 3.50(a), pág. 253)*  
Para o sinal contínuo periódico:
$$x(t) = \operatorname{sen}(3\pi t) + \cos(4\pi t)$$
determine a frequência fundamental $\omega_0$, o período fundamental $T_0$ e os coeficientes da Série de Fourier $a_k$.

> 🎯 **Pronto para a Lista!** Fez as Q1–Q4 sem travar? Pegue uma folha limpa e resolva agora o **Ex. 3.3 da Lista 3 (Questão 5)** sem olhar o gabarito!

---

## Bloco 2: Converter Coeficientes $a_k$ em Soma de Cossenos

> **Fórmulas mecânicas deste bloco:**
> - $\omega_0 = \dfrac{2\pi}{T_0}$
> - Rosa dos Ventos para passar $a_k$ para forma polar $\lvert a_k\rvert e^{j\theta_k}$:
>   $$+A = A e^{j0}, \qquad -A = A e^{j\pi}, \qquad +Aj = A e^{j\pi/2}, \qquad -Aj = A e^{-j\pi/2} \qquad (A > 0)$$
> - Fórmula direta para sinal real ($k \ge 1$): cada par $(a_k, a_{-k})$ vira **$2\lvert a_k\rvert \cos(k\omega_0 t + \measuredangle a_k)$**:
>   $$x(t) = a_0 + \sum_{k=1}^{\infty} \underbrace{2\lvert a_k\rvert}_{A_k} \cos\big(\underbrace{k\omega_0}_{\omega_k} t + \underbrace{\measuredangle a_k}_{\phi_k}\big)$$
>   *(Na prova, você também pode abrir $a_k e^{jk\omega_0 t} + a_{-k} e^{-jk\omega_0 t}$ e aplicar $e^{j\alpha} + e^{-j\alpha} = 2\cos\alpha$!)*

**Questão 5** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.2, pág. 110)*  
Um sinal periódico real $x(t)$ possui frequência fundamental $\omega_0 = 2\pi$ e coeficientes de Série de Fourier não nulos:
$$a_0 = 1, \qquad a_1 = a_{-1} = \frac{1}{4}, \qquad a_2 = a_{-2} = \frac{1}{2}, \qquad a_3 = a_{-3} = \frac{1}{3}$$
Expresse $x(t)$ como soma da componente DC com cossenos harmonicamente relacionados.

**Questão 6** *(Haykin & Van Veen 2ª ed., Cap. 3, Prob. 3.51(a), pág. 253)*  
Um sinal periódico real $x(t)$ tem frequência fundamental $\omega_0 = 2\pi$ e apenas os seguintes coeficientes de Série de Fourier diferentes de zero:
$$a_1 = j, \qquad a_{-1} = -j, \qquad a_3 = a_{-3} = 1$$
Expresse $x(t)$ na forma padrão $\displaystyle\sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$ (e escreva também a forma trigonométrica equivalente usando $\cos(\theta + \frac{\pi}{2}) = -\operatorname{sen}\theta$).

**Questão 7** *(Haykin & Van Veen 2ª ed., Cap. 3, Prob. 3.51(d), pág. 254)*  
Um sinal contínuo periódico real $x(t)$ possui período fundamental $T_0 = 2$ e coeficientes de Fourier não nulos já dados na forma polar:
$$a_3 = a_{-3}^* = e^{-j\pi/4}, \qquad a_4 = a_{-4}^* = 2e^{j\pi/4}$$
Determine $\omega_0$ e expresse $x(t)$ na forma $\displaystyle\sum_{k=0}^{\infty} A_k \cos(\omega_k t + \phi_k)$.

> 🎯 **Pronto para a Lista!** Fez as Q5–Q7 sem errar o fator $2$ em $A_k = 2\lvert a_k\rvert$? Vá direto resolver os **Exs. 3.1 e 3.21 da Lista 3 (Questão 5)** sem consulta!

---

## Bloco 3: Simetria Conjugada e Peças Mecânicas da Demonstração (Prova Q1)

> **Fórmulas mecânicas deste bloco:**
> - **Sinal real** ($x(t) = x^*(t)$) $\implies \boxed{a_{-k} = a_k^*}$ (e $a_0$ é real; se além de real for **ímpar**, $a_0 = 0$).
> - Em tempo **discreto** com período $N$, os coeficientes repetem pela fórmula $\boxed{a_{k + qN} = a_k}$, onde $q = \lfloor \text{índice}/N \rfloor$ (parte inteira da divisão) e $k = \text{índice} - q\cdot N$ ($N$ = período fundamental, $q$ = nº inteiro de voltas completas, $k$ = índice reduzido entre $0$ e $N - 1$).
> - Conjugado troca o sinal de todo $j$: $(a_k e^{jk\omega_0 t})^* = a_k^* e^{-jk\omega_0 t}$.
>
> **Overview Teórico — Como funciona a parada antes de resolver:**
> 1. **Por que $a_k$ repete a cada $N$ no tempo discreto?** Porque $n$ só é inteiro e $\Omega_0 = \frac{2\pi}{N}$: ao somar $N$ em $k$, aparece $e^{j2\pi n} = 1$ (voltas completas!). Só existem $N$ harmônicas distintas no discreto, logo $a_{k+N} = a_k$ (já no contínuo $t$ assume valores quebrados, então nunca repete).
> 2. **Por que todo sinal real tem $a_{-k} = a_k^*$?** Duas setinhas girando em sentidos opostos ($a_k e^{+jk\omega_0 t}$ e $a_{-k} e^{-jk\omega_0 t}$) só têm soma 100% real (sem parte $j$ vertical) se uma for o espelho conjugado da outra (mesmo tamanho e fase oposta). E $a_0$, por não ter par negativo, precisa ser real sozinho.
> 3. **Por que sinal real e ímpar tem $a_0 = 0$ e $a_k$ imaginário puro?** A média em um período cancela ($+v$ anula $-v \implies a_0 = 0$) e um sinal ímpar só usa senos (que carregam $j$ na fórmula de Euler).
> 4. **Conexão com as questões (Prova Antiga Q1 — 4,5 pts):** a **Q8** exercita essas 3 propriedades; a **Q9** prova $a_{-k} = a_k^*$ via $x^*(t) = x(t)$ com troca $m = -k$; e a **Q10** dobra a série ao meio em torno de $k = 0$ para fundir cada par $(+k, -k)$ no cosseno real $2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$.

**Questão 8** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.10, pág. 150 — Gabarito Oficial pág. 554)*  
Seja $x[n]$ um sinal discreto periódico **real e ímpar**, com período fundamental $N = 7$ e coeficientes da Série de Fourier $a_k$. Dado que:
$$a_{15} = j, \qquad a_{16} = 2j, \qquad a_{17} = 3j$$
use a periodicidade $a_{k+7} = a_k$ e a simetria conjugada $a_{-k} = a_k^*$ para determinar os valores de $a_0$, $a_{-1}$, $a_{-2}$ e $a_{-3}$.

**Questão 9** *(Oppenheim 2ª ed., Cap. 3, Seção 3.3, Eq. 3.29, pág. 110 — 1ª Metade da Q1 da Prova)*  
Seja $x(t) = \displaystyle\sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$ um sinal contínuo periódico **real**. Partindo da condição $x(t) = x^*(t)$:
- **(a)** Aplique o conjugado no somatório e faça a substituição de índice $m = -k$ para provar em 4 linhas que $a_{-k} = a_k^*$.
- **(b)** Substitua $k = 0$ nessa relação para concluir por que a componente DC $a_0$ de um sinal real é obrigatoriamente um número real.

**Questão 10** *(Oppenheim 2ª ed., Cap. 3, Seção 3.3, Eq. 3.31, pág. 111 / Haykin Prob. 3.86(a) — 2ª Metade da Q1 da Prova)*  
Considere um único par harmônico conjugado de índice $k \ge 1$:
$$p_k(t) = a_k e^{jk\omega_0 t} + a_k^* e^{-jk\omega_0 t}$$
- **(a)** Escreva $a_k$ na forma polar $a_k = \lvert a_k\rvert e^{j\theta_k}$ (logo $a_k^* = \lvert a_k\rvert e^{-j\theta_k}$), junte os expoentes e use Euler ($e^{j\alpha} + e^{-j\alpha} = 2\cos\alpha$) para mostrar que $p_k(t) = 2\lvert a_k\rvert \cos(k\omega_0 t + \theta_k)$.
- **(b)** Quebre o somatório $\displaystyle\sum_{k=-\infty}^{+\infty} a_k e^{jk\omega_0 t}$ em $k = 0$, $k \ge 1$ e $k \le -1$, use $a_{-k} = a_k^*$ (da Q9) e o item (a) para obter $x(t) = a_0 + \displaystyle\sum_{k=1}^{+\infty} A_k \cos(k\omega_0 t + \phi_k)$.

> 🎯 **Pronto para a Prova (4,5 pontos no bolso)!** Juntar a Q9 com a Q10 é **literalmente** a resolução inteira da **Questão 1 da 3ª Prova Antiga (e Questão 4 da Lista 3)**! Refaça numa folha em branco de cabo a rabo sem olhar.

---

## Bloco 4: Integrais Diretas de Transformada ($X(j\omega)$) e Série de Fourier ($a_k$)

> **Caixa de Ferramentas Mecânicas (Bloco 4 — CTFT vs. CTFS):**
> - **Tradução das siglas:**
>   - **CTFT** (*Transformada de Fourier de Tempo Contínuo*) $\longrightarrow$ sinais contínuos **APERIÓDICOS** (acontecem uma vez só; espectro contínuo $X(j\omega)$).
>   - **CTFS** (*Série de Fourier de Tempo Contínuo*) $\longrightarrow$ sinais contínuos **PERIÓDICOS** (repetem a cada $T_0$, $\omega_0 = \frac{2\pi}{T_0}$; coeficientes discretos $a_k$).
> - **Análise vs. Síntese (para NUNCA errar o sinal do expoente!):**
>   - **ANÁLISE** (desmontar $x(t)$ para achar o espectro $\to$ **expoente NEGATIVO $e^{-j\dots}$**, usada neste bloco!):
>     - **CTFT (Análise):** $X(j\omega) = \displaystyle\int_{-\infty}^{+\infty} x(t)\,e^{-j\omega t}\,dt$ *(integra no tempo inteiro)*
>     - **CTFS (Análise):** $a_k = \dfrac{1}{T_0}\displaystyle\int_{T_0} x(t)\,e^{-jk\omega_0 t}\,dt$ *(integra em 1 período e divide por $T_0$)*
>   - **SÍNTESE** (remontar $x(t)$ a partir do espectro $\to$ **expoente POSITIVO $e^{+j\dots}$**):
>     - **CTFT (Síntese / Inversa):** $x(t) = \dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{+\infty} X(j\omega)\,e^{+j\omega t}\,d\omega$
>     - **CTFS (Síntese):** $x(t) = \displaystyle\sum_{k=-\infty}^{+\infty} a_k\,e^{+jk\omega_0 t}$
> - **Regra anti-divisão-por-zero:** calcule **sempre** $\omega = 0$ (CTFT) ou $k = 0$ (CTFS) **SEPARADO** antes de integrar (pois $\omega$ e $k$ vão para o denominador!).
> - **Integrais e atalhos:** $\displaystyle\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$ ($c \ne 0$); $\;\displaystyle\int_{-\infty}^{\infty} \delta(t - t_0)\,e^{-j\omega t}\,dt = e^{-j\omega t_0}$; $\;\lim_{t\to+\infty} e^{-(a+j\omega)t} = 0$ ($a > 0$, pois o módulo é $e^{-at}\cdot 1 \to 0$); $\;e^{+j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta$; $\;e^{-j\theta} - e^{+j\theta} = -2j\operatorname{sen}\theta$; $\;e^{\pm j2\pi k} = 1$; $\;e^{\pm j\pi k} = (-1)^k$.
>
> **Overview Teórico (Prova Antiga Q2 = 5,5 pts!):**
> - Como os sinais deste bloco têm impulsos, degraus ou quinas (não são somas prontas de $\operatorname{sen}$/$\cos$), usamos as **equações de Análise** (integrais com $e^{-j\dots}$).
> - **Ponte Mágica CTFT $\leftrightarrow$ CTFS:** para um pulso de largura $T$ tornado periódico com $T_0 > T$, as duas integrais de análise têm exatamente o mesmo integrando, mudando apenas $\omega \to k\omega_0$ e o fator $\frac{1}{T_0}$ fora $\implies \boxed{a_k = \dfrac{1}{T_0}X(jk\omega_0)}$ (usado na Q12 $\to$ Q13 e na Q2 da Prova!).

**Questão 11** *(Oppenheim 2ª ed., Cap. 4, Prob. 4.2(a) e Prob. 4.1(a), pág. 194 — Gabarito Oficial pág. 555)*  
Use diretamente a integral de análise da Transformada de Fourier $X(j\omega) = \displaystyle\int_{-\infty}^{\infty} x(t)e^{-j\omega t}\,dt$ para calcular $X(j\omega)$ e a magnitude $\lvert X(j\omega)\rvert$ de:
- **(a)** $x_1(t) = \delta(t + 1) + \delta(t - 1)$
- **(b)** $x_2(t) = e^{-2(t - 1)}u(t - 1)$ *(dica: o degrau $u(t-1)$ faz a integral começar em $t = 1$!)*

**Questão 12** *(Oppenheim 2ª ed., Cap. 4, Exemplo 4.4, pág. 170 / Haykin Prob. 3.62, pág. 255)*  
Considere o pulso retangular aperiódico de duração $2$ centrado na origem:
$$x(t) = \begin{cases} 1, & -1 \le t \le 1 \\ 0, & \text{caso contrário} \end{cases}$$
- **(a)** Calcule o valor no pico central $X(j0)$.
- **(b)** Calcule $X(j\omega)$ para $\omega \ne 0$ integrando $e^{-j\omega t}$ de $-1$ a $+1$ e formando um seno por Euler.
- **(c)** Determine os zeros de $\lvert X(j\omega)\rvert$ e diga quanto vale a fase $\measuredangle X(j\omega)$ para $-\pi < \omega < \pi$ (lóbulo principal) e para $\pi < \omega < 2\pi$ (primeiro lóbulo lateral negativo).

**Questão 13** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.5, pág. 114)*  
Agora pegue o mesmo pulso retangular da Questão 12 ($x(t) = 1$ para $-1 < t < 1$) e torne-o **periódico** com período fundamental $T_0 = 4\text{ s}$ (isto é, em $-2 \le t < 2$, ele vale $1$ para $\lvert t\rvert < 1$ e $0$ para $1 \le \lvert t\rvert < 2$).
- **(a)** Calcule a frequência fundamental $\omega_0$ e a componente DC $a_0$.
- **(b)** Calcule $a_k$ para $k \ne 0$ usando a integral de análise da Série de Fourier.
- **(c)** Verifique que seu resultado satisfaz exatamente $a_k = \dfrac{1}{T_0} X(jk\omega_0)$ usando o $X(j\omega)$ obtido na Questão 12!

**Questão 14** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.13 [etapa da série], pág. 150)*  
Use a integral de análise da Série de Fourier para determinar os coeficientes $a_k$ ($a_0$, valores para $k$ par e valores para $k$ ímpar) da onda quadrada periódica de período $T_0 = 8$:
$$x(t) = \begin{cases} 1, & 0 \le t < 4 \\ -1, & 4 \le t < 8 \end{cases}$$

> 🎯 **Pronto para a Prova (5,5 pontos) e Lista!** As Q12 e Q13 são a versão com números redondos da **Questão 2 da 3ª Prova Antiga (e Questão 3 da Lista 3)**, e a Q14 é a versão com números inteiros do **Ex. 3.4 da Lista 3**! Agora refaça ambos com $T$ genérico / $1{,}5$ sem olhar o gabarito!

---

## Bloco 5: Resposta em Frequência Discreta $H(e^{j\Omega})$ (Poucas Amostras e PG)

> **Fórmulas mecânicas deste bloco:**
> - **Definição (DTFT vs. Resposta em Frequência — mesma fórmula, só muda a letra!):**
>   - Para um sinal $x[n]$: $X(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{+\infty} x[n] e^{-j\Omega n}$.
>   - Para a resposta ao impulso $h[n]$ de um sistema: $H(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{+\infty} h[n] e^{-j\Omega n}$ *(chamada de **Resposta em Frequência**)*.
>   - *(Cuidado com $n$ negativo: se $n = -2$, então $-j\Omega(-2) = +j2\Omega$! E toda DTFT é **periódica em $\Omega$ com período $2\pi$**.)*
> - **Poucas amostras:** Abra a soma termo a termo e junte os pares simétricos:
>   $$e^{j\theta} + e^{-j\theta} = 2\cos\theta, \qquad e^{j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta, \qquad e^{-j\theta} - e^{j\theta} = -2j\operatorname{sen}\theta$$
> - **Muitas amostras iguais (PG finita — começando em $n = 0$ OU em qualquer $n = a$!):**
>   $$\sum_{n=0}^{N-1} r^n = \frac{1 - r^N}{1 - r} \qquad\text{e, no caso geral:}\qquad \sum_{n=a}^{b} r^n = r^a\cdot\frac{1 - r^N}{1 - r} \qquad (r \ne 1)$$
>   - **$r^a$** = **primeiro termo** da soma *(quando começa em $a = 0$, $r^0 = 1$ e vira a fórmula curta!)*.
>   - **$N = b - a + 1$** = **quantidade de termos** *(ex.: de $n = 2$ até $n = 5$ são $5 - 2 + 1 = 4$ termos — não confundir com período!)*.
>   - **Caso $r = 1$ ($\Omega = 0$):** a fórmula da PG dá $0/0$! Volte ao somatório original com $e^0 = 1$ e some as amostras: $H(e^{j0}) = \sum h[n]$.
> - **Macete da Metade do Expoente:** $1 - e^{-j\theta} = e^{-j\theta/2}\cdot 2j\operatorname{sen}\!\left(\dfrac{\theta}{2}\right)$.

**Questão 15** *(Oppenheim 2ª ed., Cap. 5, Prob. 5.2(a,b), pág. 231 — Gabarito Oficial pág. 556)*  
Use a equação de definição $X(e^{j\Omega}) = \displaystyle\sum_{n=-\infty}^{\infty} x[n]e^{-j\Omega n}$ para calcular a transformada e a magnitude $\lvert X(e^{j\Omega})\rvert$ de:
- **(a)** $x_1[n] = \delta[n - 1] + \delta[n + 1]$
- **(b)** $x_2[n] = \delta[n + 2] - \delta[n - 2]$

**Questão 16** *(Oppenheim 2ª ed., Cap. 3, Seção 3.9.2 & Haykin Prob. 3.52(f) reduzido, pág. 254)*  
Calcule a resposta em frequência $H(e^{j\Omega})$ abrindo o somatório e agrupando pares simétricos para cada sistema LIT discreto abaixo:
- **(a)** Filtro simétrico de 3 amostras: $h_a[n] = \begin{cases} 1, & -1 \le n \le 1 \\ 0, & \text{caso contrário} \end{cases}$
- **(b)** Filtro antissimétrico de 5 posições: $h_b[n] = \begin{cases} +1, & -2 \le n \le -1 \\ 0, & n = 0 \\ -1, & 1 \le n \le 2 \\ 0, & \text{caso contrário} \end{cases}$

**Questão 17** *(Oppenheim 2ª ed., Cap. 5, Prob. 5.21(a), pág. 233 — adaptado com etapa inicial em $n = 0$)*  
Considere o filtro FIR de $N = 4$ amostras iguais:
$$h_1[n] = \begin{cases} 1, & 0 \le n \le 3 \\ 0, & \text{caso contrário} \end{cases}$$
- **(a)** Calcule o ganho DC $H_1(e^{j0})$.
- **(b)** Para $\Omega \ne 2\pi m$, aplique a soma de PG finita e o **macete da metade do expoente** para escrever $H_1(e^{j\Omega})$ na forma $e^{-j\alpha\Omega}\dfrac{\operatorname{sen}(\cdot)}{\operatorname{sen}(\cdot)}$.
- **(c)** Escreva a magnitude $\lvert H_1(e^{j\Omega})\rvert$, localize seus zeros em $[-\pi, \pi]$ e indique a inclinação da reta de fase no lóbulo principal.
- **(d)** *(Prob. 5.21a original)* Agora calcule $X(e^{j\Omega})$ para o sinal atrasado de 2 amostras $x[n] = u[n - 2] - u[n - 6]$ (vale $1$ para $2 \le n \le 5$).

> 🎯 **Pronto para a Lista!** Fez as Q15–Q17? Agora você resolve de olhos fechados a **Questão 6 da Lista 3 (Oppenheim Ex. 3.38)** e a **Questão 2 da Lista 3 ($N$ genérico)**!

---

## Bloco 6: Sistemas LIT com Entradas Senoidais e Periódicas (Ganho e Atraso)

> **Fórmulas mecânicas deste bloco:**
> - **Propriedade de autofunção (como achar $H(j\omega)$ de uma EDO):** $e^{j\omega t} \xrightarrow{\text{LIT}} H(j\omega)e^{j\omega t}$. Como $H(j\omega)$ não depende de $t$ (é constante na derivada!), derivar $y(t) = H(j\omega)e^{j\omega t}$ só desce um fator $j\omega$: $\dfrac{dy}{dt} = j\omega\,H(j\omega)e^{j\omega t}$. Depois é só cortar $e^{j\omega t}$ e isolar $H(j\omega)$!
> - **Converter $a + bj$ para polar $r\,e^{j\theta}$ (para ler módulo e fase):** $r = \sqrt{a^2 + b^2}$, $\theta = \operatorname{arctg}(b/a)$ *(1º quadrante)* e $\dfrac{1}{r\,e^{+j\theta}} = \dfrac{1}{r}\,e^{-j\theta}$.
> - **Entrada senoidal em sistema LIT real:** o sistema mantém a mesma frequência $\omega_0$, só multiplica a amplitude por $\lvert H(j\omega_0)\rvert$ e soma a fase $\measuredangle H(j\omega_0)$:
>   $$\cos(\omega_0 t + \phi_0) \xrightarrow{\;\text{LIT real}\;} \lvert H(j\omega_0)\rvert \cos\Big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\Big)$$
> - **Comparando com $A\cos\big(\omega_0(t - t_0) + \phi_0\big) = A\cos(\omega_0 t + \phi_0 - \omega_0 t_0)$:**
>   $$\boxed{A = \lvert H(j\omega_0)\rvert} \qquad \text{e} \qquad \boxed{t_0 = -\frac{\measuredangle H(j\omega_0)}{\omega_0}}$$
> - **Entrada periódica com série $a_k$:** a saída tem coeficientes $\boxed{b_k = a_k \cdot H(jk\omega_0)}$.
> - **Propriedade da Convolução na DTFT (Q8 da Lista 3 — NOVA!):** $y[n] = x[n] \ast h[n] \iff Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$ *(esqueleto de 5 passos: Definição DTFT $\to$ Soma de convolução $\to$ Troca ordem dos $\sum$ e puxa $x[k]$ $\to$ Troca $m = n - k$ $\to$ Quebra $e^{-j\Omega(m+k)}$ e separa os dois somatórios!)*.

**Questão 18** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.19(a,b,c), pág. 151 — Gabarito Oficial pág. 554)*  
Um sistema LIT contínuo causal (circuito RL unitário) relaciona a entrada $x(t)$ e a saída $y(t)$ pela equação diferencial:
$$\frac{dy(t)}{dt} + y(t) = x(t)$$
- **(a)** Substitua $x(t) = e^{j\omega t}$ e $y(t) = H(j\omega)e^{j\omega t}$ na equação diferencial para encontrar a resposta em frequência $H(j\omega)$.
- **(b)** Calcule o módulo $\lvert H(j1)\rvert$ e a fase $\measuredangle H(j1)$ (lembre que $1 + j = \sqrt{2}\,e^{j\pi/4}$) e determine a saída $y(t)$ para a entrada $x(t) = \cos(t)$.
- **(c)** Escreva $y(t)$ na forma $A\,x(t - t_0)$ indicando os valores numéricos do ganho $A$ e do atraso $t_0$.

**Questão 19** *(Oppenheim 2ª ed., Cap. 6, Prob. 6.4(a,b), pág. 288 — Gabarito Oficial pág. 556)*  
Um sistema LIT discreto com resposta ao impulso real $h[n]$ possui fase linear contínua com $\measuredangle H(e^{j0}) = 0$ e atraso de grupo constante $\tau(\Omega) = -\dfrac{d}{d\Omega}\measuredangle H(e^{j\Omega}) = 2$ (isto é, $\measuredangle H(e^{j\Omega}) = -2\Omega$, o que corresponde a um atraso constante de $n_0 = 2$ amostras). Sabendo que $\left\lvert H\left(e^{j\pi/2}\right)\right\rvert = 2$, determine a saída $y[n]$ para cada entrada:
- **(a)** $x_1[n] = \cos\left(\dfrac{\pi}{2}n\right)$
- **(b)** $x_2[n] = \operatorname{sen}\left(\dfrac{7\pi}{2}n + \dfrac{\pi}{4}\right)$ *(dica: lembre que em tempo discreto $\frac{7\pi}{2} = 4\pi - \frac{\pi}{2} \equiv -\frac{\pi}{2}\pmod{2\pi}$, e como $h[n]$ é real, $\lvert H(e^{-j\pi/2})\rvert = \lvert H(e^{j\pi/2})\rvert = 2$!)*

**Questão 20** *(Oppenheim 2ª ed., Cap. 3, Prob. 3.15, pág. 150 — Gabarito Oficial pág. 554)*  
Considere um filtro passa-baixas ideal cuja resposta em frequência é:
$$H(j\omega) = \begin{cases} 1, & \lvert\omega\rvert \le 100 \\ 0, & \lvert\omega\rvert > 100 \end{cases}$$
Quando a entrada desse filtro é um sinal periódico $x(t)$ com período fundamental $T_0 = \dfrac{\pi}{6}$ e coeficientes da Série de Fourier $a_k$, observa-se que a saída é idêntica à entrada: $y(t) = x(t)$. Para quais valores inteiros de $k$ é garantido que $a_k = 0$?

**Questão 20B (Adicionada pelo Professor — Lista 3, Q8!)** *(Oppenheim 2ª ed., Cap. 5, Seção 5.4 — Propriedade da Convolução na DTFT)*  
Mostre que a resposta de um sistema dada pela convolução, $y[n] = x[n] \ast h[n]$, equivale ao produto das respectivas Transformadas de Fourier de Tempo Discreto (DTFT):
$$Y(e^{j\Omega}) = X(e^{j\Omega})\cdot H(e^{j\Omega})$$

> 🎯 **Pronto para fechar a parte algébrica!** Fez as Q18–Q20B? Vá direto resolver a **Questão 7 (Ex. 6.1)** e reproduzir de cabeça a **Questão 8 (Convolução na DTFT)** da **3ª Lista** sem olhar o gabarito!

---

## Bloco 7: Esboço Mecânico de Gráficos de Magnitude e Fase (Com Gráficos no Gabarito!)

> **As 4 regras mecânicas para NUNCA errar gráfico na prova:**
> 1. **Série de Fourier ($a_k$)** $\longrightarrow$ gráfico de **hastes ("palitos")** apenas nos inteiros $k = \dots, -2, -1, 0, 1, 2, \dots$ (nunca ligue os pontos com linha contínua!).
> 2. **Transformada Contínua ($X(j\omega)$)** $\longrightarrow$ curva **contínua** para todo $\omega \in \mathbb{R}$.
> 3. **Transformada Discreta ($H(e^{j\Omega})$)** $\longrightarrow$ curva **contínua e periódica de período $2\pi$** (desenhe em $[-\pi, \pi]$ e repita!).
> 4. **Quando $F(\omega) = R(\omega)e^{j\psi(\omega)}$ com $R(\omega)$ real que troca de sinal:**
>    - **Magnitude $\lvert F(\omega)\rvert = \lvert R(\omega)\rvert$:** desenhe $R(\omega)$ e **rebata para cima** tudo que ficar negativo (magnitude é sempre $\ge 0$!).
>    - **Fase $\measuredangle F(\omega)$:** onde $R(\omega) > 0$, vale $\psi(\omega)$; onde $R(\omega) < 0$, **some $\pm\pi$** (dá um degrau/salto vertical de $\pi$ em cada cruzamento por zero!).

**Questão 21** *(Oppenheim 2ª ed., Cap. 3, Exemplo 3.11 adaptado, pág. 127)*  
Considere o sinal contínuo periódico real:
$$x(t) = 1 + 2\cos(\omega_0 t) + 4\operatorname{sen}(2\omega_0 t)$$
Determine os coeficientes $a_k$ e **esboce no papel os gráficos discretos (hastes) de magnitude $\lvert a_k\rvert$ e de fase $\measuredangle a_k$** para $-3 \le k \le 3$, indicando a altura e o ângulo exato de cada raia.

**Questão 22** *(Oppenheim 2ª ed., Cap. 4, Prob. 4.2(a), pág. 194)*  
Na Questão 11(a), vimos que a Transformada de Fourier de $x(t) = \delta(t + 1) + \delta(t - 1)$ é $X(j\omega) = 2\cos(\omega)$. **Esboce no papel os gráficos de magnitude $\lvert X(j\omega)\rvert$ e de fase $\measuredangle X(j\omega)$** no intervalo $-2\pi \le \omega \le 2\pi$, marcando todos os zeros no eixo $\omega$ e os saltos de $\pi$ na fase.

**Questão 23** *(Oppenheim 2ª ed., Cap. 4, Prob. 4.1(a), pág. 194)*  
Na Questão 11(b), vimos que $x(t) = e^{-2(t-1)}u(t-1)$ possui Transformada de Fourier $X(j\omega) = \dfrac{e^{-j\omega}}{2 + j\omega}$. Escreva as expressões separadas de $\lvert X(j\omega)\rvert$ e de $\measuredangle X(j\omega)$, calcule seus valores em $\omega = 0$ e $\omega = \pm 2$, e **esboce no papel os gráficos de magnitude e fase** para $-8 \le \omega \le 8$.

**Questão 24** *(Oppenheim 2ª ed., Exemplo 4.4 + Exemplo 3.5 — Treino Gráfico Direto da Prova Q2 / Lista 3 Q3!)*  
Usando os resultados que você calculou nas Questões 12 e 13 para o pulso retangular $x(t) = 1$ em $\lvert t\rvert \le 1$:
- $X(j\omega) = \dfrac{2\operatorname{sen}(\omega)}{\omega}$ (pulso aperiódico);
- $a_k = \dfrac{\operatorname{sen}(k\pi/2)}{k\pi}$ com $a_0 = \dfrac{1}{2}$ (pulso tornado periódico com $T_0 = 4\text{ s}$, $\omega_0 = \dfrac{\pi}{2}$);

**esboce no papel os 4 gráficos**:
- **(a)** $\lvert X(j\omega)\rvert$ e **(b)** $\measuredangle X(j\omega)$ para $-3\pi \le \omega \le 3\pi$;
- **(c)** $\lvert a_k\rvert$ (com a envoltória tracejada $\frac{1}{T_0}\lvert X(j\omega)\rvert$) e **(d)** $\measuredangle a_k$ para $-6 \le k \le 6$.

**Questão 25** *(Oppenheim 2ª ed., Prob. 5.21(a) adaptado — Treino Gráfico Direto da Lista 3 Q2 com $N = 4$!)*  
Na Questão 17, para $h_1[n] = 1$ em $0 \le n \le 3$ ($N = 4$), obtivemos:
$$H_1(e^{j\Omega}) = e^{-j\frac{3}{2}\Omega}\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$$
**Esboce no papel os gráficos de magnitude $\lvert H_1(e^{j\Omega})\rvert$ e de fase $\measuredangle H_1(e^{j\Omega})$** no intervalo $-2\pi \le \Omega \le 2\pi$ (destacando o período fundamental $[-\pi, \pi]$, a altura do pico em $\Omega = 0$ e $\pm 2\pi$, os zeros em $\pm\frac{\pi}{2}, \pm\pi, \pm\frac{3\pi}{2}$ e a reta inclinada $-\frac{3}{2}\Omega$ com seus saltos de $\pi$).

> 🎯 **Pronto para gabaritar todos os gráficos da Prova!** Fez os esboços das Q21–Q25 no papel e bateu com as figuras da Parte 3? Você já domina 100% os gráficos da **Questão 2 da Prova Antiga (Lista 3 Q3)** e da **Questão 2 da Lista 3**!

---
---

# PARTE 2 — Gabarito Rápido (Conferência em 5 Segundos)

| Questão | Resposta Final |
| :--- | :--- |
| **Q1** | $a_1 = \dfrac{1}{2j} = -\dfrac{j}{2}$, $\; a_{-1} = -\dfrac{1}{2j} = +\dfrac{j}{2}$, $\; a_k = 0$ para $k \ne \pm 1$. |
| **Q2** | $\omega_0 = 4\pi\text{ rad/s}$. **(a)** $a_1 = a_{-1} = \dfrac{1}{2}$ (demais $0$); **(b)** $a_1 = -\dfrac{j}{2}$, $a_{-1} = +\dfrac{j}{2}$ (demais $0$). |
| **Q3** | $a_0 = 1$; $\; a_1 = 1 - \dfrac{j}{2}$; $\; a_{-1} = 1 + \dfrac{j}{2}$; $\; a_2 = \dfrac{1}{2}e^{j\pi/4} = \dfrac{\sqrt{2}}{4}(1+j)$; $\; a_{-2} = \dfrac{1}{2}e^{-j\pi/4} = \dfrac{\sqrt{2}}{4}(1-j)$; demais $a_k = 0$. |
| **Q4** | $\omega_0 = \pi\text{ rad/s}$, $\; T_0 = 2\text{ s}$; $\; a_3 = -\dfrac{j}{2}$, $\; a_{-3} = +\dfrac{j}{2}$, $\; a_4 = a_{-4} = \dfrac{1}{2}$; demais $a_k = 0$. |
| **Q5** | $x(t) = 1 + \dfrac{1}{2}\cos(2\pi t) + \cos(4\pi t) + \dfrac{2}{3}\cos(6\pi t)$. |
| **Q6** | $x(t) = 2\cos\left(2\pi t + \dfrac{\pi}{2}\right) + 2\cos(6\pi t) = -2\operatorname{sen}(2\pi t) + 2\cos(6\pi t)$. |
| **Q7** | $\omega_0 = \pi\text{ rad/s}$; $\; x(t) = 2\cos\left(3\pi t - \dfrac{\pi}{4}\right) + 4\cos\left(4\pi t + \dfrac{\pi}{4}\right)$. |
| **Q8** | $a_0 = 0$, $\; a_{-1} = -j$, $\; a_{-2} = -2j$, $\; a_{-3} = -3j$. |
| **Q9** | **(a)** $x^*(t) = \sum a_k^* e^{-jk\omega_0 t} \xrightarrow{m=-k} \sum a_{-m}^* e^{jm\omega_0 t} = x(t) \implies a_k = a_{-k}^* \iff a_{-k} = a_k^*$; **(b)** $a_0 = a_0^* \implies a_0 \in \mathbb{R}$. |
| **Q10** | **(a)** $p_k(t) = \lvert a_k\rvert\big(e^{j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\big) = 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$; **(b)** $x(t) = a_0 + \sum_{k=1}^{\infty} 2\lvert a_k\rvert\cos(k\omega_0 t + \theta_k)$. |
| **Q11** | **(a)** $X_1(j\omega) = 2\cos\omega$, $\; \lvert X_1(j\omega)\rvert = 2\lvert\cos\omega\rvert$; **(b)** $X_2(j\omega) = \dfrac{e^{-j\omega}}{2 + j\omega}$, $\; \lvert X_2(j\omega)\rvert = \dfrac{1}{\sqrt{4 + \omega^2}}$. |
| **Q12** | **(a)** $X(j0) = 2$; **(b)** $X(j\omega) = \dfrac{2\operatorname{sen}(\omega)}{\omega}$; **(c)** Zeros em $\omega = m\pi$ ($m = \pm 1, \pm 2, \dots$); fase $0$ em $(-\pi, \pi)$ e $\pm\pi$ em $(\pi, 2\pi)$. |
| **Q13** | **(a)** $\omega_0 = \dfrac{\pi}{2}\text{ rad/s}$, $\; a_0 = \dfrac{1}{2}$; **(b)** $a_k = \dfrac{\operatorname{sen}(k\pi/2)}{k\pi}$ ($k \ne 0$); **(c)** $\dfrac{1}{4}X\left(j\dfrac{k\pi}{2}\right) = \dfrac{1}{4}\cdot\dfrac{2\operatorname{sen}(k\pi/2)}{k\pi/2} = \dfrac{\operatorname{sen}(k\pi/2)}{k\pi}$. |
| **Q14** | $a_k = \dfrac{1 - (-1)^k}{jk\pi} \implies a_k = 0$ para $k$ par (incluindo $a_0 = 0$) e $a_k = \dfrac{2}{jk\pi} = -\dfrac{2j}{k\pi}$ para $k$ ímpar. |
| **Q15** | **(a)** $X_1(e^{j\Omega}) = 2\cos\Omega$, $\; \lvert X_1\rvert = 2\lvert\cos\Omega\rvert$; **(b)** $X_2(e^{j\Omega}) = 2j\operatorname{sen}(2\Omega)$, $\; \lvert X_2\rvert = 2\lvert\operatorname{sen}(2\Omega)\rvert$. |
| **Q16** | **(a)** $H_a(e^{j\Omega}) = 1 + 2\cos\Omega$; **(b)** $H_b(e^{j\Omega}) = 2j\big[\operatorname{sen}(\Omega) + \operatorname{sen}(2\Omega)\big]$. |
| **Q17** | **(a)** $H_1(e^{j0}) = 4$; **(b)** $H_1(e^{j\Omega}) = e^{-j\frac{3}{2}\Omega}\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$; **(c)** $\lvert H_1\rvert = \left\lvert\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}\right\rvert$, zeros em $\pm\dfrac{\pi}{2}$ e $\pm\pi$, inclinação $-\dfrac{3}{2}$; **(d)** $X(e^{j\Omega}) = e^{-j\frac{7}{2}\Omega}\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$. |
| **Q18** | **(a)** $H(j\omega) = \dfrac{1}{1 + j\omega}$; **(b)** $y(t) = \dfrac{1}{\sqrt{2}}\cos\left(t - \dfrac{\pi}{4}\right)$; **(c)** $A = \dfrac{1}{\sqrt{2}}$ e $t_0 = \dfrac{\pi}{4}\text{ s}$. |
| **Q19** | **(a)** $y_1[n] = 2\cos\left(\dfrac{\pi}{2}n - \pi\right) = -2\cos\left(\dfrac{\pi}{2}n\right)$; **(b)** $y_2[n] = 2\operatorname{sen}\left(\dfrac{7\pi}{2}n - \dfrac{3\pi}{4}\right)$. |
| **Q20** | $\omega_0 = 12\text{ rad/s} \implies \lvert 12k\rvert > 100 \implies \lvert k\rvert > 8{,}33 \implies a_k = 0$ para todo $\lvert k\rvert > 8$ (isto é, $\lvert k\rvert \ge 9$). |
| **Q20B** | Definição DTFT $\to$ substitui $y[n]=\sum_k x[k]h[n-k]$ $\to$ troca ordem dos $\sum$ e puxa $x[k]$ $\to$ troca $m = n-k$ ($n = m+k$) $\to$ quebra $e^{-j\Omega(m+k)} = e^{-j\Omega m}e^{-j\Omega k}$ $\implies X(e^{j\Omega})\cdot H(e^{j\Omega})$. |
| **Q21** | Hastes discretas: $\lvert a_0\rvert=\lvert a_{\pm 1}\rvert=1$, $\lvert a_{\pm 2}\rvert=2$; fases $\measuredangle a_2 = -\frac{\pi}{2}$, $\measuredangle a_{-2} = +\frac{\pi}{2}$, demais $0$ *(ver figura na Parte 3)*. |
| **Q22** | Arcos contínuos $\lvert X(j\omega)\rvert = 2\lvert\cos\omega\rvert$ (pico $2$, zeros em $\pm\frac{\pi}{2}, \pm\frac{3\pi}{2}$); fase $0$ onde $\cos\omega > 0$ e $\pm\pi$ onde $\cos\omega < 0$ *(ver figura na Parte 3)*. |
| **Q23** | Sino par $\lvert X(j\omega)\rvert = \frac{1}{\sqrt{4+\omega^2}}$ (pico $0{,}5$ em $\omega=0$); fase ímpar $\measuredangle X(j\omega) = -\omega - \operatorname{arctg}(\omega/2)$ *(ver figura na Parte 3)*. |
| **Q24** | CTFT: $\lvert\text{sinc}\rvert$ contínua com pico $2$ e zeros em $m\pi$, fase $0/\pm\pi$. CTFS: hastes em $k$ encostando em $\frac{1}{4}\lvert X\rvert$ (pico $\frac{1}{2}$, zeros em $k=\pm 2, \pm 4, \pm 6$, salto de $\pi$ em $k=\pm 3$) *(ver figura na Parte 3)*. |
| **Q25** | Periódico em $2\pi$: pico $4$ em $0$ e $\pm 2\pi$, zeros em $\pm\frac{\pi}{2}, \pm\pi, \pm\frac{3\pi}{2}$; fase linear $-\frac{3}{2}\Omega$ com saltos de $+\pi$ em cada troca de sinal *(ver figura na Parte 3)*. |

---
---

# PARTE 3 — Resoluções Passo a Passo (Nível de Prova, Sem Pular Etapas)

---

## Resoluções do Bloco 1

### Resolução da Questão 1 *(Oppenheim Exemplo 3.3)*

*Nota:* A Série de Fourier tem duas equações: a de **Síntese** ($x(t) = \sum a_k e^{jk\omega_0 t}$) e a de **Análise** (integral). Quando o sinal já vem com $\operatorname{sen}$ ou $\cos$, usamos a **Equação de Síntese** igualada com **Euler** (pela unicidade da série, dá o mesmo resultado da integral em 2 linhas!):

**1º Passo — Escreva a Equação de Síntese da Série de Fourier aberta (onde queremos chegar):**
$$x(t) = \sum_{k=-\infty}^{\infty} a_k e^{jk\omega_0 t} = \dots + a_{-2}e^{-j2\omega_0 t} + a_{-1}e^{-j\omega_0 t} + a_0 + a_1 e^{j\omega_0 t} + a_2 e^{j2\omega_0 t} + \dots \quad (1)$$

**2º Passo — Traduza o $x(t)$ do enunciado para exponenciais via Euler ($\operatorname{sen}\theta = \frac{e^{j\theta}-e^{-j\theta}}{2j}$ e $\frac{1}{2j} = -\frac{j}{2}$):**
$$x(t) = \operatorname{sen}(\omega_0 t) = \frac{e^{j\omega_0 t} - e^{-j\omega_0 t}}{2j} = \left(+\frac{j}{2}\right)e^{-j\omega_0 t} + \left(-\frac{j}{2}\right)e^{j\omega_0 t} \quad (2)$$

**3º Passo — Coloque (1) em cima de (2) e iguale termo a termo:**
$$\begin{aligned}
x(t) &= \dots + 0 + \mathbf{a_{-1}}\,e^{-j\omega_0 t} + \mathbf{a_0} + \;\mathbf{a_1}\,e^{j\omega_0 t} + 0 + \dots &&\longleftarrow \text{Série de Fourier (1)} \\
x(t) &= \dots + 0 + \left(\mathbf{+\frac{j}{2}}\right)e^{-j\omega_0 t} + \,\mathbf{0}\; + \left(\mathbf{-\frac{j}{2}}\right)e^{j\omega_0 t} + 0 + \dots &&\longleftarrow \text{Nosso sinal via Euler (2)}
\end{aligned}$$
Lendo verticalmente: $\mathbf{a_1 = -\dfrac{j}{2}}$ *(ou $\frac{1}{2j}$)*, $\;\mathbf{a_{-1} = +\dfrac{j}{2}}$ *(ou $-\frac{1}{2j}$)*, e $\mathbf{a_k = 0}$ para todo $k \ne \pm 1$.

---

### Resolução da Questão 2 *(Oppenheim Prob. 3.25a,b)*
Primeiro calculamos a frequência fundamental a partir de $T_0 = \frac{1}{2}$:
$$\omega_0 = \frac{2\pi}{T_0} = \frac{2\pi}{1/2} = 4\pi \text{ rad/s}$$
- **(a)** Para $x(t) = \cos(4\pi t) = \cos(1\cdot\omega_0 t)$:
  $$x(t) = \frac{1}{2}e^{j(1)\omega_0 t} + \frac{1}{2}e^{j(-1)\omega_0 t} \implies a_1 = \frac{1}{2}, \quad a_{-1} = \frac{1}{2}, \quad \text{e } a_k = 0 \text{ para } k \ne \pm 1.$$
- **(b)** Para $y(t) = \operatorname{sen}(4\pi t) = \operatorname{sen}(1\cdot\omega_0 t)$:
  $$y(t) = \frac{1}{2j}e^{j(1)\omega_0 t} - \frac{1}{2j}e^{j(-1)\omega_0 t} = -\frac{j}{2}e^{j\omega_0 t} + \frac{j}{2}e^{-j\omega_0 t} \implies b_1 = -\frac{j}{2}, \quad b_{-1} = +\frac{j}{2}, \quad \text{e } b_k = 0 \text{ para } k \ne \pm 1.$$

---

### Resolução da Questão 3 *(Oppenheim Exemplo 3.4)*
Abrimos cada parcela usando Euler (cuidado no último termo para separar a fase constante $e^{\pm j\pi/4}$):
- $1 = 1\cdot e^{j0\omega_0 t}$
- $\operatorname{sen}(\omega_0 t) = -\frac{j}{2}e^{j\omega_0 t} + \frac{j}{2}e^{-j\omega_0 t}$
- $2\cos(\omega_0 t) = 2\left(\frac{1}{2}e^{j\omega_0 t} + \frac{1}{2}e^{-j\omega_0 t}\right) = 1\cdot e^{j\omega_0 t} + 1\cdot e^{-j\omega_0 t}$
- $\cos\left(2\omega_0 t + \frac{\pi}{4}\right) = \frac{1}{2}e^{j(2\omega_0 t + \pi/4)} + \frac{1}{2}e^{-j(2\omega_0 t + \pi/4)} = \left(\frac{1}{2}e^{j\pi/4}\right)e^{j2\omega_0 t} + \left(\frac{1}{2}e^{-j\pi/4}\right)e^{-j2\omega_0 t}$

Somando tudo e agrupando os coeficientes de mesma exponencial $e^{jk\omega_0 t}$:
$$x(t) = 1 + \left(1 - \frac{j}{2}\right)e^{j\omega_0 t} + \left(1 + \frac{j}{2}\right)e^{-j\omega_0 t} + \left(\frac{1}{2}e^{j\pi/4}\right)e^{j2\omega_0 t} + \left(\frac{1}{2}e^{-j\pi/4}\right)e^{-j2\omega_0 t}$$
Lendo diretamente os coeficientes (e lembrando que $e^{\pm j\pi/4} = \frac{\sqrt{2}}{2} \pm j\frac{\sqrt{2}}{2}$):
- $a_0 = 1$
- $a_1 = 1 - \dfrac{j}{2}$ e $a_{-1} = 1 + \dfrac{j}{2}$
- $a_2 = \dfrac{1}{2}e^{j\pi/4} = \dfrac{\sqrt{2}}{4}(1 + j)$ e $a_{-2} = \dfrac{1}{2}e^{-j\pi/4} = \dfrac{\sqrt{2}}{4}(1 - j)$
- $a_k = 0$ para $\lvert k\rvert > 2$.

---

### Resolução da Questão 4 *(Haykin Prob. 3.50a)*
1. **Frequência e período fundamentais:** As frequências presentes são $\omega_1 = 3\pi$ e $\omega_2 = 4\pi$. Como $\text{MDC}(3, 4) = 1$:
   $$\omega_0 = 1\cdot\pi = \pi\text{ rad/s} \qquad \Longrightarrow \qquad T_0 = \frac{2\pi}{\omega_0} = \frac{2\pi}{\pi} = 2\text{ s}$$
2. **Abertura por Euler:**
   $$x(t) = \frac{e^{j3\pi t} - e^{-j3\pi t}}{2j} + \frac{e^{j4\pi t} + e^{-j4\pi t}}{2} = -\frac{j}{2}e^{j(3)\omega_0 t} + \frac{j}{2}e^{j(-3)\omega_0 t} + \frac{1}{2}e^{j(4)\omega_0 t} + \frac{1}{2}e^{j(-4)\omega_0 t}$$
3. **Leitura dos coeficientes:**
   $$a_3 = -\frac{j}{2}, \qquad a_{-3} = +\frac{j}{2}, \qquad a_4 = a_{-4} = \frac{1}{2}, \qquad \text{e } a_k = 0 \text{ para os demais } k.$$

---

## Resoluções do Bloco 2

### Resolução da Questão 5 *(Oppenheim Exemplo 3.2)*
Como todos os coeficientes para $k \ge 1$ são reais positivos ($\theta_k = 0$), aplicamos $A_k = 2\lvert a_k\rvert$ e $\omega_k = k\omega_0 = 2\pi k$ (ou agrupamos $a_k(e^{jk\omega_0 t} + e^{-jk\omega_0 t}) = 2a_k\cos(k\omega_0 t)$):
- $k = 0$: $a_0 = 1$
- $k = 1$: $2\left(\frac{1}{4}\right)\cos(1\cdot 2\pi t) = \frac{1}{2}\cos(2\pi t)$
- $k = 2$: $2\left(\frac{1}{2}\right)\cos(2\cdot 2\pi t) = \cos(4\pi t)$
- $k = 3$: $2\left(\frac{1}{3}\right)\cos(3\cdot 2\pi t) = \frac{2}{3}\cos(6\pi t)$

Logo:
$$x(t) = 1 + \frac{1}{2}\cos(2\pi t) + \cos(4\pi t) + \frac{2}{3}\cos(6\pi t)$$

---

### Resolução da Questão 6 *(Haykin Prob. 3.51a)*
Escrevendo a série aberta para os termos não nulos ($\omega_0 = 2\pi$):
$$x(t) = \left(a_1 e^{j2\pi t} + a_{-1} e^{-j2\pi t}\right) + \left(a_3 e^{j6\pi t} + a_{-3} e^{-j6\pi t}\right)$$
- **Par $k = 1$ (linha por linha):**
  1. Substituindo $a_1 = j$ e $a_{-1} = -j$: $\;j\,e^{j2\pi t} + (-j)\,e^{-j2\pi t}$.
  2. Trocando $+j = e^{+j\pi/2}$ e $-j = e^{-j\pi/2}$ pela Rosa dos Ventos:
     $$e^{j\pi/2}\cdot e^{j2\pi t} + e^{-j\pi/2}\cdot e^{-j2\pi t}$$
  3. Somando os expoentes de mesma base ($e^A\cdot e^B = e^{A+B}$), com $+j$ em evidência no 1º termo e $-j$ em evidência no 2º:
     $$e^{j2\pi t + j\pi/2} + e^{-j2\pi t - j\pi/2} = e^{+j\left(2\pi t + \frac{\pi}{2}\right)} + e^{-j\left(2\pi t + \frac{\pi}{2}\right)}$$
  4. Fechando em cosseno por Euler ($e^{+j\alpha} + e^{-j\alpha} = 2\cos\alpha$):
     $$= 2\cos\left(2\pi t + \frac{\pi}{2}\right)$$
- **Par $k = 3$:** $a_3 = a_{-3} = 1$:
  $$1\left(e^{j6\pi t} + e^{-j6\pi t}\right) = 2\cos(6\pi t)$$

Portanto, na forma padrão de cossenos:
$$x(t) = 2\cos\left(2\pi t + \frac{\pi}{2}\right) + 2\cos(6\pi t)$$
*(Observação equivalente: como $\cos(\theta + \frac{\pi}{2}) = -\operatorname{sen}\theta$, isso também é igual a $x(t) = -2\operatorname{sen}(2\pi t) + 2\cos(6\pi t)$.)*

---

### Resolução da Questão 7 *(Haykin Prob. 3.51d)*
1. **Frequência fundamental:** $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{2} = \pi\text{ rad/s}$.
2. **Tradução da notação $a_k = a_{-k}^* = \text{valor}$:** o asterisco `*` significa *"troque o sinal do $j$"*, logo:
   - $a_3 = e^{-j\pi/4}$ e $a_{-3} = e^{+j\pi/4}$
   - $a_4 = 2e^{+j\pi/4}$ e $a_{-4} = 2e^{-j\pi/4}$

> **Cuidado anti-erro:** **Nunca** some $a_3 + a_{-3}$ sozinhos fora da série! Na série, eles multiplicam exponenciais diferentes ($a_3 e^{+j3\pi t} + a_{-3} e^{-j3\pi t}$, igual $5x + 3y$). Escolha um dos dois jeitos:

- **Jeito 1 — Atalho Direto ($2\lvert a_k\rvert\cos(k\omega_0 t + \phi_k)$, olhando só o $a_k$ positivo):**
  - **$k = 3$:** $a_3 = 1\cdot e^{-j\pi/4} \implies A_3 = 2(1) = 2$, $\;\omega_3 = 3\pi$, $\;\phi_3 = -\dfrac{\pi}{4}$.
  - **$k = 4$:** $a_4 = 2\cdot e^{+j\pi/4} \implies A_4 = 2(2) = 4$, $\;\omega_4 = 4\pi$, $\;\phi_4 = +\dfrac{\pi}{4}$.
- **Jeito 2 — Abrindo na Série de Fourier primeiro (e usando Euler só na última linha):**
  - **Par $k = 3$:**
    $$e^{-j\pi/4}\cdot e^{+j3\pi t} + e^{+j\pi/4}\cdot e^{-j3\pi t} = e^{+j\left(3\pi t - \frac{\pi}{4}\right)} + e^{-j\left(3\pi t - \frac{\pi}{4}\right)} = 2\cos\!\left(3\pi t - \frac{\pi}{4}\right)$$
  - **Par $k = 4$:**
    $$2e^{+j\pi/4}\cdot e^{+j4\pi t} + 2e^{-j\pi/4}\cdot e^{-j4\pi t} = 2\left(e^{+j\left(4\pi t + \frac{\pi}{4}\right)} + e^{-j\left(4\pi t + \frac{\pi}{4}\right)}\right) = 4\cos\!\left(4\pi t + \frac{\pi}{4}\right)$$

3. **Somando as componentes:**
   $$x(t) = 2\cos\left(3\pi t - \frac{\pi}{4}\right) + 4\cos\left(4\pi t + \frac{\pi}{4}\right)$$

---

## Resoluções do Bloco 3

### Resolução da Questão 8 *(Oppenheim Prob. 3.10)*
1. **Componente DC ($a_0$ — pelo fato de $x[n]$ ser ímpar):**
   Em um período simétrico de $N = 7$ amostras ($n = -3, -2, -1, 0, 1, 2, 3$), a componente DC é a média:
   $$a_0 = \frac{1}{7}\Big(x[-3] + x[-2] + x[-1] + x[0] + x[1] + x[2] + x[3]\Big)$$
   Como $x[n]$ é **ímpar** ($x[-n] = -x[n]$ e $x[0] = 0$), cada par oposto se cancela ($x[-1]+x[1]=0$, etc.), logo:
   $$a_0 = 0$$
2. **Reduzir os índices grandes pela fórmula $a_{k + qN} = a_k$ (com $N = 7$, $q = \lfloor \text{índice}/7 \rfloor$ e $k = \text{índice} - q\cdot 7$):**
   - Para $a_{15} = j$: $\; q = \lfloor 15/7 \rfloor = 2 \implies k = 15 - 2\cdot 7 = \mathbf{1} \implies a_1 = a_{15} = j$
   - Para $a_{16} = 2j$: $\; q = \lfloor 16/7 \rfloor = 2 \implies k = 16 - 2\cdot 7 = \mathbf{2} \implies a_2 = a_{16} = 2j$
   - Para $a_{17} = 3j$: $\; q = \lfloor 17/7 \rfloor = 2 \implies k = 17 - 2\cdot 7 = \mathbf{3} \implies a_3 = a_{17} = 3j$
3. **Achar os negativos usando a simetria conjugada de sinal real ($a_{-k} = a_k^*$, trocando o sinal do $j$):**
   - $a_{-1} = a_1^* = (+j)^* = -j$
   - $a_{-2} = a_2^* = (+2j)^* = -2j$
   - $a_{-3} = a_3^* = (+3j)^* = -3j$
   *(Conferência extra: por $x[n]$ ser ímpar, também vale $a_{-k} = -a_k$, confirmando $-j, -2j, -3j$!)*

---

### Resolução da Questão 9 *(Peça 1 da Demonstração — Prova Antiga Q1)*
- **(a)**
  1. **Tirar o conjugado da série original $x(t) = \sum_{k=-\infty}^{+\infty} a_k e^{+jk\omega_0 t}$:**
     $$x^*(t) = \left(\sum_{k=-\infty}^{+\infty} a_k e^{+jk\omega_0 t}\right)^* = \sum_{k=-\infty}^{+\infty} a_k^* e^{-jk\omega_0 t}$$
     *(Aqui o expoente ficou **negativo** $-jk\omega_0 t$, diferente do $+jk\omega_0 t$ de $x(t)$ — por isso ainda não dá para igualar!)*
  2. **Substituição de índice $m = -k$ ($k = -m$) — justamente para voltar o expoente para POSITIVO:**
     No expoente, $-j(-m)\omega_0 t = \mathbf{+jm\omega_0 t}$, e $a_k^*$ vira $a_{-m}^*$.
     *(Por que os limites continuam de $-\infty$ a $+\infty$? Eles até se invertem para $+\infty$ descendo até $-\infty$, mas num **somatório** — diferente de uma integral com $d\tau = -du$ — reordenar uma soma de trás para frente não altera o resultado nem troca sinal!)*
     $$x^*(t) = \sum_{m=-\infty}^{+\infty} a_{-m}^* e^{+jm\omega_0 t}$$
  3. **Renomear o índice mudo ($m \to k$):**
     Importante: não significa "$m = k$": $m$ é apenas a variável local do somatório, como o contador de um loop `for`; o sinal de menos já ficou gravado em $a_{-m}^*$ e $+jm\omega_0 t$. Renomeamos $m \to k$ só para facilitar a comparação visual com $x(t)$:

     $$x^*(t) = \sum_{k=-\infty}^{+\infty} a_{-k}^* e^{+jk\omega_0 t}$$
  4. **Igualar $x(t) = x^*(t)$ termo a termo (pois $x(t)$ é real!):**
     Colocando uma série em cima da outra (agora ambas com expoente positivo $e^{+jk\omega_0 t}$):
     $$\begin{aligned}
     x(t)  &= \sum_{k=-\infty}^{+\infty} \mathbf{a_k}\,e^{+jk\omega_0 t} \\
     x^*(t) &= \sum_{k=-\infty}^{+\infty} \mathbf{a_{-k}^*}\,e^{+jk\omega_0 t}
     \end{aligned}$$
     Pela unicidade da Série de Fourier, igualamos quem multiplica $e^{+jk\omega_0 t}$ nas duas linhas: $a_k = a_{-k}^*$. Tirando o conjugado dos dois lados (como $(z^*)^* = z$):
     $$a_k^* = (a_{-k}^*)^* \implies \boxed{a_{-k} = a_k^*}$$
- **(b)** Fazendo $k = 0$ na relação acima, obtemos $a_0 = a_0^*$. Como o único número complexo igual ao seu próprio conjugado tem parte imaginária zero, $a_0 \in \mathbb{R}$ (é real).

---

### Resolução da Questão 10 *(Peça 2 da Demonstração — Fechamento da Prova Antiga Q1)*
- **(a) Simplificar um único par conjugado $p_k(t) = a_k e^{+jk\omega_0 t} + a_k^* e^{-jk\omega_0 t}$:**
  1. **Passar $a_k$ e $a_k^*$ para forma polar:** o conjugado mantém o **mesmo módulo** ($\lvert a_k^*\rvert = \lvert a_k\rvert$) e inverte **apenas o sinal do $j$** no expoente:
     $$a_k = \lvert a_k\rvert e^{+j\theta_k} \qquad \text{e} \qquad a_k^* = \lvert a_k\rvert e^{-j\theta_k}$$
  2. **Substituir em $p_k(t)$ e colocar $\lvert a_k\rvert$ em evidência:**
     $$p_k(t) = \lvert a_k\rvert e^{+j\theta_k} e^{+jk\omega_0 t} + \lvert a_k\rvert e^{-j\theta_k} e^{-jk\omega_0 t} = \lvert a_k\rvert \left(e^{+j\theta_k} e^{+jk\omega_0 t} + e^{-j\theta_k} e^{-jk\omega_0 t}\right)$$
  3. **Somar os expoentes de mesma base ($e^A\cdot e^B = e^{A+B}$):**
     - 1º termo: $e^{+jk\omega_0 t + j\theta_k} = e^{+j(k\omega_0 t + \theta_k)}$
     - 2º termo (colocando $-j$ em evidência): $e^{-jk\omega_0 t - j\theta_k} = e^{-j(k\omega_0 t + \theta_k)}$
     (Detector de erro: os dois parênteses precisam sair **idênticos**; se não saírem, faltou trocar o sinal do $j$ em $a_k^*$!)
     $$p_k(t) = \lvert a_k\rvert \left(e^{+j(k\omega_0 t + \theta_k)} + e^{-j(k\omega_0 t + \theta_k)}\right)$$
  4. **Fechar em cosseno por Euler ($e^{+j\alpha} + e^{-j\alpha} = 2\cos\alpha$):**
     $$p_k(t) = 2\lvert a_k\rvert \cos(k\omega_0 t + \theta_k)$$

- **(b) Montar o sinal inteiro $x(t)$ (objetivo: colar Q9 + Q10(a) para fechar a Prova Antiga Q1):**
  1. **Quebrar a reta dos inteiros ($k \le -1$, $k = 0$, $k \ge 1$) em 3 pedaços** (lembrando que em $k = 0$ temos $a_0 e^{j0} = a_0$):
     $$x(t) = a_0 + \sum_{k=1}^{+\infty} a_k e^{+jk\omega_0 t} + \sum_{k=-\infty}^{-1} a_k e^{+jk\omega_0 t}$$
  2. **Inverter o somatório negativo ($-\infty$ até $-1$) para que também vá de $1$ até $+\infty$:**
     No último somatório, fazemos $m = -k$ ($k = -m$): assim $k = -1 \implies m = +1$, $k = -2 \implies m = +2$, $k = -\infty \implies m = +\infty$, $a_k \to a_{-m}$ e $e^{+jk\omega_0 t} \to e^{-jm\omega_0 t}$:
     $$\sum_{k=-\infty}^{-1} a_k e^{+jk\omega_0 t} = \sum_{m=1}^{+\infty} a_{-m} e^{-jm\omega_0 t} = \sum_{k=1}^{+\infty} a_{-k} e^{-jk\omega_0 t}$$
     (renomeando o índice mudo $m \to k$, igual na Q9).
  3. **Juntar os dois somatórios de $1$ até $+\infty$ num só:**
     $$x(t) = a_0 + \sum_{k=1}^{+\infty} \left(a_k e^{+jk\omega_0 t} + a_{-k} e^{-jk\omega_0 t}\right)$$
  4. **Encaixar a Q9 ($a_{-k} = a_k^*$ e $a_0$ real) e depois o item (a):**
     $$x(t) = a_0 + \sum_{k=1}^{+\infty} \underbrace{\left(a_k e^{+jk\omega_0 t} + a_k^* e^{-jk\omega_0 t}\right)}_{=\,p_k(t)\text{ do item (a)}} = a_0 + \sum_{k=1}^{+\infty} 2\lvert a_k\rvert \cos(k\omega_0 t + \theta_k)$$
     Definindo $A_k = 2\lvert a_k\rvert$ e $\phi_k = \theta_k$:
     $$\boxed{x(t) = a_0 + \sum_{k=1}^{+\infty} A_k \cos(k\omega_0 t + \phi_k)}$$

---

## Resoluções do Bloco 4

### Resolução da Questão 11 *(Oppenheim Prob. 4.2a e Prob. 4.1a)*
- **(a)** Pela propriedade da filtragem do impulso ($\int_{-\infty}^{\infty} \delta(t - t_0)e^{-j\omega t}dt = e^{-j\omega t_0}$):
  $$X_1(j\omega) = \int_{-\infty}^{\infty} \big[\delta(t + 1) + \delta(t - 1)\big]e^{-j\omega t}\,dt = e^{-j\omega(-1)} + e^{-j\omega(1)} = e^{j\omega} + e^{-j\omega} = 2\cos(\omega)$$
  Magnitude: $\lvert X_1(j\omega)\rvert = \lvert 2\cos(\omega)\rvert = 2\lvert\cos(\omega)\rvert$.
- **(b) Passo a passo completo da integração:**
  1. **Ajustar os limites pelo degrau $u(t - 1)$:** como $u(t - 1) = 0$ para $t < 1$ e $1$ para $t \ge 1$, a integral começa em $t = 1$:
     $$X_2(j\omega) = \int_{1}^{+\infty} e^{-2(t - 1)}e^{-j\omega t}\,dt$$
  2. **Abrir $-2(t - 1) = -2t + 2$ e tirar a constante $e^2$ para fora da integral:**
     $$e^{-2t + 2} = e^2\cdot e^{-2t} \implies X_2(j\omega) = e^2 \int_{1}^{+\infty} e^{-2t}e^{-j\omega t}\,dt$$
  3. **Juntar as exponenciais de $t$ numa única base ($e^A\cdot e^B = e^{A+B}$):**
     $$X_2(j\omega) = e^2 \int_{1}^{+\infty} e^{-(2 + j\omega)t}\,dt$$
  4. **Integrar com $\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$** (com $c = -(2 + j\omega)$):
     $$X_2(j\omega) = e^2 \left[\frac{e^{-(2 + j\omega)t}}{-(2 + j\omega)}\right]_{1}^{+\infty}$$
  5. **Avaliar $(\text{limite superior}) - (\text{limite inferior})$:**
     - Em $t \to +\infty$: $\lvert e^{-(2+j\omega)t}\rvert = e^{-2t}\cdot\lvert e^{-j\omega t}\rvert = e^{-2t}\cdot 1 \to 0$.
     - Em $t = 1$: $\dfrac{e^{-2 - j\omega}}{-(2 + j\omega)}$.
     Subtraindo (menos com menos dá mais):
     $$X_2(j\omega) = e^2\left(0 - \frac{e^{-2 - j\omega}}{-(2 + j\omega)}\right) = e^2\cdot\frac{e^{-2}\cdot e^{-j\omega}}{2 + j\omega}$$
  6. **Cancelar $e^2\cdot e^{-2} = e^0 = 1$:**
     $$X_2(j\omega) = \frac{e^{-j\omega}}{2 + j\omega}$$
  7. **Magnitude:** como $\lvert e^{-j\omega}\rvert = 1$ e $\lvert 2 + j\omega\rvert = \sqrt{2^2 + \omega^2}$:
     $$\lvert X_2(j\omega)\rvert = \frac{\lvert e^{-j\omega}\rvert}{\lvert 2 + j\omega\rvert} = \frac{1}{\sqrt{4 + \omega^2}}$$

---

### Resolução da Questão 12 *(Pulso Retangular Numérico — Aquecimento Prova Q2 Parte A)*
- **(a) Caso $\omega = 0$:**
  $$X(j0) = \int_{-1}^{1} 1\cdot e^{0}\,dt = \Big[t\Big]_{-1}^{1} = 1 - (-1) = 2$$
- **(b) Caso $\omega \ne 0$:**
  $$X(j\omega) = \int_{-1}^{1} 1\cdot e^{-j\omega t}\,dt = \left[\frac{e^{-j\omega t}}{-j\omega}\right]_{-1}^{1} = \frac{e^{-j\omega} - e^{j\omega}}{-j\omega} = \frac{e^{j\omega} - e^{-j\omega}}{j\omega}$$
  Usando $e^{j\omega} - e^{-j\omega} = 2j\operatorname{sen}(\omega)$ e cortando o $j$:
  $$X(j\omega) = \frac{2j\operatorname{sen}(\omega)}{j\omega} = \frac{2\operatorname{sen}(\omega)}{\omega}$$
- **(c) Zeros de $\lvert X(j\omega)\rvert$ e Fase (passo a passo):**
  1. **O que significa achar os zeros?** É encontrar as frequências $\omega$ em que a curva toca o zero ($\lvert X(j\omega)\rvert = 0$), marcando onde cada lóbulo termina e onde a fase dá saltos de $\pi$.
  2. **Cálculo dos zeros ($\omega \ne 0$):** a fração $\dfrac{2\operatorname{sen}(\omega)}{\omega}$ zera quando o numerador zera:
     $$2\operatorname{sen}(\omega) = 0 \iff \operatorname{sen}(\omega) = 0 \iff \omega = m\pi, \quad m = \pm 1, \pm 2, \pm 3, \dots$$
     *(Excluímos $m = 0$ porque em $\omega = 0$ já sabemos pelo item (a) que $X(j0) = 2 \ne 0$!)*
  3. **Como achar a fase nos intervalos $(-\pi, \pi)$ e $(\pi, 2\pi)$ (sem pular nada!):**
     - **Por que existe fase se não tem $j$ nem $e^{j\theta}$ escrito?** Todo número real pode ser escrito na forma polar $(\text{módulo} \ge 0)\cdot e^{j\cdot\text{fase}}$:
       - Número **positivo** ($+A$): $+A = A\cdot(+1) = A\,e^{j\mathbf{0}} \implies \textbf{fase} = \mathbf{0}$.
       - Número **negativo** ($-A$): como $e^{\pm j\pi} = \cos(\pm 180^\circ) + j\operatorname{sen}(\pm 180^\circ) = -1$, temos $-A = A\cdot(-1) = A\,e^{\pm j\mathbf{\pi}} \implies \textbf{fase} = \mathbf{\pm\pi}$ *(girar $+180^\circ$ ou $-180^\circ$ cai no mesmo ponto à esquerda!)*.
     - **Como sabemos o sinal de $\omega$?** $\omega$ é apenas o número no eixo horizontal: **à direita do $0$** é positivo ($\omega > 0$) e **à esquerda do $0$** é negativo ($\omega < 0$).
     - **Testando $1$ ponto concreto em cada trecho** (usando $\frac{\pi}{2} \approx 1{,}57$ e $\frac{3\pi}{2} \approx 4{,}71$):
       - **Trecho $(0, +\pi)$** ($\omega = +1{,}57$): $\operatorname{sen}(+90^\circ) = +1$ ($+$) e $\omega = +1{,}57$ ($+$) $\implies \dfrac{2(+1)}{+1{,}57} \approx +1{,}27 = 1{,}27\,e^{j\mathbf{0}} \implies \textbf{fase} = \mathbf{0}$.
       - **Trecho $(-\pi, 0)$** ($\omega = -1{,}57$): $\operatorname{sen}(-90^\circ) = -1$ ($-$) e $\omega = -1{,}57$ ($-$) $\implies \dfrac{2(-1)}{-1{,}57} \approx +1{,}27 = 1{,}27\,e^{j\mathbf{0}} \implies \textbf{fase} = \mathbf{0}$ *(menos dividido por menos dá mais!)*. Logo, em todo **$(-\pi, \pi)$**, $\measuredangle X(j\omega) = \mathbf{0}$.
       - **Trecho $(+\pi, +2\pi)$** ($\omega = +4{,}71$): $\operatorname{sen}(+270^\circ) = -1$ ($-$) e $\omega = +4{,}71$ ($+$) $\implies \dfrac{2(-1)}{+4{,}71} \approx -0{,}42 = 0{,}42\,e^{\pm j\mathbf{\pi}} \implies \measuredangle X(j\omega) = \mathbf{\pm\pi}$.
     - **Atalho "bate-olho" para a prova:** em funções do tipo $\text{sinc}$ (reais, sem $j$), o lóbulo central $(-\pi, \pi)$ tem fase **$0$** (pois $X(j0) > 0$) e, a cada zero cruzado, a fase alterna como interruptor: **$0 \to \pm\pi \to 0 \to \pm\pi \dots$**!

---

### Resolução da Questão 13 *(Pulso Retangular Periódico — Aquecimento Prova Q2 Parte B)*
- **(a) Frequência fundamental e $a_0$:**
  - Frequência fundamental:
    $$\omega_0 = \frac{2\pi}{T_0} = \frac{2\pi}{4} = \frac{\pi}{2}\text{ rad/s}$$
  - Para $a_0$ ($k = 0$), aplicamos a integral de análise da Série de Fourier com o fator $\frac{1}{T_0} = \frac{1}{4}$ já multiplicando fora da integral. Dentro de um período $[-2, 2]$, o pulso só vale $1$ em $[-1, 1]$ (no resto é $0$):
    $$a_0 = \frac{1}{T_0}\int_{-2}^{2} x_p(t)\,dt = \frac{1}{4}\int_{-1}^{1} 1\,dt = \frac{1}{4}\Big[\,t\,\Big]_{-1}^{+1} = \frac{1}{4}\big[(+1) - (-1)\big] = \frac{1}{4}\cdot 2 = \frac{1}{2}$$
- **(b) Coeficientes $a_k$ para $k \ne 0$ (em câmera lenta — 6 passos):**
  1. **Montar a integral** ($T_0 = 4$, $\omega_0 = \frac{\pi}{2}$, limites $[-1, 1]$):
     $$a_k = \frac{1}{4}\int_{-1}^{1} 1\cdot e^{-jk\frac{\pi}{2}t}\,dt$$
     A constante que multiplica $t$ no expoente é $c = -jk\frac{\pi}{2}$.
  2. **Integrar com $\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$** *(é **daqui** que nasce o $-jk\frac{\pi}{2}$ no denominador!)*:
     $$a_k = \frac{1}{4}\left[\frac{e^{-jk\frac{\pi}{2}t}}{-jk\frac{\pi}{2}}\right]_{-1}^{+1}$$
  3. **Substituir $(\text{limite superior } t = +1) - (\text{limite inferior } t = -1)$:**
     - Em $t = +1$: expoente fica $-jk\frac{\pi}{2}\cdot(+1) = -jk\frac{\pi}{2}$.
     - Em $t = -1$: expoente fica $-jk\frac{\pi}{2}\cdot(-1) = +jk\frac{\pi}{2}$ *(menos $\times$ menos $=$ mais!)*.
     $$a_k = \frac{1}{4}\cdot\frac{e^{-jk\frac{\pi}{2}} - e^{+jk\frac{\pi}{2}}}{-jk\frac{\pi}{2}}$$
  4. **Sumir com o sinal de menos do denominador (multiplicando em cima e embaixo por $-1$):**
     Isso resolve **duas coisas de uma vez**: tira o sinal negativo de baixo ($+jk\frac{\pi}{2}$) e **inverte a subtração em cima** para deixar no formato exato de Euler ($e^{+j\theta} - e^{-j\theta}$):
     $$a_k = \frac{1}{4}\cdot\frac{e^{+jk\frac{\pi}{2}} - e^{-jk\frac{\pi}{2}}}{jk\frac{\pi}{2}}$$
  5. **Aplicar Euler ($e^{+j\theta} - e^{-j\theta} = 2j\operatorname{sen}\theta$) e cortar $j$ com $j$:**
     $$a_k = \frac{1}{4}\cdot\frac{2j\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{jk\frac{\pi}{2}} = \frac{1}{4}\cdot\frac{2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{\frac{k\pi}{2}}$$
  6. **Simplificar a divisão de frações:** dividir por $\frac{k\pi}{2}$ equivale a multiplicar por $\frac{2}{k\pi}$ (o $2$ sobe multiplicando o $2$ de cima, vira $4$ e corta com o $4$ de fora):
     $$a_k = \frac{1}{4}\cdot 2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)\cdot\frac{2}{k\pi} = \frac{1}{4}\cdot\frac{4\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi} = \frac{\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi}$$
- **(c) Conferência pelo macete $a_k = \dfrac{1}{T_0}X(jk\omega_0)$ (sem fazer integral!):**
  - **Cuidado com a notação $X(j\omega)$ vs. $X(jk\omega_0)$:** o $j$ faz parte da "moldura" do parêntese (lembrando que Fourier é Laplace em $s = j\omega$), então a variável de entrada de verdade é só o que vem **depois do $j$**. Quando escrevemos $X(jk\omega_0)$, o $j$ já casa com o $j$ de $X(j\omega)$ — basta **trocar todo $\omega$ por $k\omega_0$** *(ex.: se fosse $X(j\cdot 5)$, trocaríamos $\omega$ por $5$)*.
  - **Passo 1 — Pegar a resposta da Q12:** $X(j\omega) = \dfrac{2\operatorname{sen}(\omega)}{\omega}$.
  - **Passo 2 — Trocar todo $\omega$ por $k\omega_0 = \dfrac{k\pi}{2}$:**
    $$X\!\left(j\frac{k\pi}{2}\right) = \frac{2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{\frac{k\pi}{2}}$$
  - **Passo 3 — Multiplicar por $\dfrac{1}{T_0} = \dfrac{1}{4}$ e simplificar a fração:**
    $$a_k = \frac{1}{4}\,X\!\left(j\frac{k\pi}{2}\right) = \frac{1}{4}\cdot\frac{2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{\frac{k\pi}{2}} = \frac{1}{4}\cdot 2\operatorname{sen}\!\left(\frac{k\pi}{2}\right)\cdot\frac{2}{k\pi} = \frac{1}{4}\cdot\frac{4\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi} = \frac{\operatorname{sen}\!\left(\frac{k\pi}{2}\right)}{k\pi}$$
  - **Bateu 100%** com o item (b)! *(E vale até para $k = 0$: pela Q12, $X(j0) = 2 \implies a_0 = \frac{1}{4}\cdot 2 = \frac{1}{2}$, igual ao item (a)!)*

---

### Resolução da Questão 14 *(Onda Quadrada Antissimétrica — Aquecimento Oppenheim Ex. 3.4)*
1. **Frequência fundamental:** $\omega_0 = \dfrac{2\pi}{T_0} = \dfrac{2\pi}{8} = \dfrac{\pi}{4}\text{ rad/s}$.
2. **Caso $k = 0$ ($a_0$ — valor médio no período):** sempre **somamos** os dois trechos ($[0, 4]$ e $[4, 8]$) e substituímos $x(t) = +1$ no primeiro e $x(t) = -1$ no segundo:
   $$a_0 = \frac{1}{8}\left(\int_{0}^{4} (+1)\,dt + \int_{4}^{8} (-1)\,dt\right) = \frac{1}{8}\Big(\big[\,t\,\big]_{0}^{4} - \big[\,t\,\big]_{4}^{8}\Big) = \frac{1}{8}\big[(4 - 0) - (8 - 4)\big] = \frac{1}{8}(4 - 4) = 0$$
   *(Faz sentido: metade do tempo vale $+1$ e metade vale $-1$, então a média é $0$!)*
3. **Caso $k \ne 0$ — Montar a integral quebrando nos 2 trechos:** somamos as duas integrais e puxamos o $(-1)$ de $x(t)$ para fora da segunda *(é **daí** que nasce o sinal de menos entre elas!)*:
   $$a_k = \frac{1}{8}\left(\int_{0}^{4} (+1)\,e^{-jk\frac{\pi}{4}t}\,dt + \int_{4}^{8} (-1)\,e^{-jk\frac{\pi}{4}t}\,dt\right) = \frac{1}{8}\left(\int_{0}^{4} e^{-jk\frac{\pi}{4}t}\,dt - \int_{4}^{8} e^{-jk\frac{\pi}{4}t}\,dt\right)$$
4. **Integrar os dois termos com $\int e^{ct}\,dt = \dfrac{e^{ct}}{c}$** (constante $c = -jk\frac{\pi}{4}$):
   $$a_k = \frac{1}{8}\left(\left[\frac{e^{-jk\frac{\pi}{4}t}}{-jk\frac{\pi}{4}}\right]_{0}^{4} - \left[\frac{e^{-jk\frac{\pi}{4}t}}{-jk\frac{\pi}{4}}\right]_{4}^{8}\right)$$
5. **Puxar o denominador comum $-jk\frac{\pi}{4}$ para fora junto com o $8$:**
   $$8\cdot\left(-jk\frac{\pi}{4}\right) = -jk\cdot\frac{8\pi}{4} = -j2k\pi$$
   Logo:
   $$a_k = \frac{1}{-j2k\pi}\left(\Big[e^{-jk\frac{\pi}{4}t}\Big]_{0}^{4} - \Big[e^{-jk\frac{\pi}{4}t}\Big]_{4}^{8}\right)$$
6. **Substituir $(\text{limite superior}) - (\text{limite inferior})$ em cada colchete:**
   - **1º colchete ($t = 4$ menos $t = 0$):** em $t = 4$, $-jk\frac{\pi}{4}\cdot 4 = -jk\pi$; em $t = 0$, $e^{0} = 1$ $\implies \left(e^{-jk\pi} - 1\right)$.
   - **2º colchete ($t = 8$ menos $t = 4$):** em $t = 8$, $-jk\frac{\pi}{4}\cdot 8 = -j2k\pi$; em $t = 4$, $-jk\pi$ $\implies \left(e^{-j2k\pi} - e^{-jk\pi}\right)$.
   $$a_k = \frac{1}{-j2k\pi}\Big[\left(e^{-jk\pi} - 1\right) - \left(e^{-j2k\pi} - e^{-jk\pi}\right)\Big]$$
7. **Avaliar na Rosa dos Ventos (para $k$ inteiro):**
   - $e^{-j2k\pi} = \mathbf{1}$ *(voltas completas de $360^\circ$ sempre caem no $+1$)*.
   - $e^{-jk\pi} = \mathbf{(-1)^k}$ *(meias-voltas de $180^\circ$: $+1$ se $k$ par, $-1$ se $k$ ímpar)*.
   Substituindo e distribuindo o sinal de menos do 2º parêntese:
   $$a_k = \frac{1}{-j2k\pi}\Big[\big((-1)^k - 1\big) - \big(1 - (-1)^k\big)\Big] = \frac{1}{-j2k\pi}\Big[(-1)^k - 1 - 1 + (-1)^k\Big] = \frac{2\big((-1)^k - 1\big)}{-j2k\pi}$$
8. **Cortar o $2$ e multiplicar em cima e embaixo por $-1$** *(tira o menos do denominador e inverte a subtração em cima)*:
   $$a_k = \frac{(-1)^k - 1}{-jk\pi} = \frac{1 - (-1)^k}{jk\pi}$$
9. **Separar $k$ par e $k$ ímpar:**
   - **$k$ par:** $(-1)^k = +1 \implies 1 - 1 = 0 \implies a_k = \mathbf{0}$ *(incluindo $a_0 = 0$)*.
   - **$k$ ímpar:** $(-1)^k = -1 \implies 1 - (-1) = 2 \implies a_k = \dfrac{2}{jk\pi} = -\dfrac{2j}{k\pi}$ *(usando $\frac{1}{j} = -j$)*.

---

## Resoluções do Bloco 5

### Resolução da Questão 15 *(Oppenheim Prob. 5.2a,b)*
- **(a)** $x_1[n]$ só vale $1$ em $n = -1$ e em $n = +1$:
  $$X_1(e^{j\Omega}) = x_1[-1]e^{-j\Omega(-1)} + x_1[1]e^{-j\Omega(1)} = e^{j\Omega} + e^{-j\Omega} = 2\cos(\Omega)$$
  Magnitude: $\lvert X_1(e^{j\Omega})\rvert = 2\lvert\cos(\Omega)\rvert$.
- **(b)** $x_2[n]$ vale $+1$ em $n = -2$ (pois $\delta[n+2]=1 \iff n=-2$) e $-1$ em $n = +2$:
  $$X_2(e^{j\Omega}) = (1)e^{-j\Omega(-2)} + (-1)e^{-j\Omega(2)} = e^{j2\Omega} - e^{-j2\Omega} = 2j\operatorname{sen}(2\Omega)$$
  Magnitude (como $\lvert j\rvert = 1$): $\lvert X_2(e^{j\Omega})\rvert = 2\lvert\operatorname{sen}(2\Omega)\rvert$.

---

### Resolução da Questão 16 *(Ponte Direta para o Ex. 3.38 da Lista 3)*
- **(a)** Abrindo de $n = -1$ até $n = 1$:
  $$H_a(e^{j\Omega}) = (1)e^{-j\Omega(-1)} + (1)e^{0} + (1)e^{-j\Omega(1)} = 1 + \left(e^{j\Omega} + e^{-j\Omega}\right) = 1 + 2\cos(\Omega)$$
- **(b)** Abrindo de $n = -2$ até $n = 2$ (com $h_b[0] = 0$):
  $$H_b(e^{j\Omega}) = (1)e^{j2\Omega} + (1)e^{j\Omega} + 0 + (-1)e^{-j\Omega} + (-1)e^{-j2\Omega}$$
  Agrupando os pares simétricos:
  $$H_b(e^{j\Omega}) = \left(e^{j\Omega} - e^{-j\Omega}\right) + \left(e^{j2\Omega} - e^{-j2\Omega}\right) = 2j\operatorname{sen}(\Omega) + 2j\operatorname{sen}(2\Omega) = 2j\big[\operatorname{sen}(\Omega) + \operatorname{sen}(2\Omega)\big]$$

---

### Resolução da Questão 17 *(Oppenheim Prob. 5.21a — Aquecimento Lista 3 Q2 com $N = 4$)*
- **(a) Caso $\Omega = 0$:**
  $$H_1(e^{j0}) = \sum_{n=0}^{3} 1 = 4$$
- **(b) Soma de PG + Metade do Expoente ($\Omega \ne 2\pi m$):**
  $$H_1(e^{j\Omega}) = \sum_{n=0}^{3} \left(e^{-j\Omega}\right)^n = \frac{1 - e^{-j4\Omega}}{1 - e^{-j\Omega}}$$
  Fatorando metade do expoente em cima ($e^{-j2\Omega}$) e embaixo ($e^{-j\Omega/2}$):
  $$H_1(e^{j\Omega}) = \frac{e^{-j2\Omega}\left(e^{j2\Omega} - e^{-j2\Omega}\right)}{e^{-j\Omega/2}\left(e^{j\Omega/2} - e^{-j\Omega/2}\right)} = \frac{e^{-j2\Omega}\cdot 2j\operatorname{sen}(2\Omega)}{e^{-j\Omega/2}\cdot 2j\operatorname{sen}(\Omega/2)} = e^{-j\frac{3}{2}\Omega}\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$$
  *(Note que $\frac{3}{2} = \frac{N-1}{2}$ para $N = 4$!)*
- **(c) Magnitude, Zeros e Fase:**
  - Magnitude: $\lvert H_1(e^{j\Omega})\rvert = \left\lvert\dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}\right\rvert$.
  - Zeros em $[-\pi, \pi]$ ($\Omega \ne 0$): $2\Omega = m\pi \implies \Omega = \dfrac{m\pi}{2}$, logo em $\Omega = \pm\dfrac{\pi}{2}$ e $\Omega = \pm\pi$.
  - Inclinação da fase onde $\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)} > 0$: reta $\measuredangle H_1(e^{j\Omega}) = -\dfrac{3}{2}\Omega$ (inclinação $-\dfrac{3}{2}$).
- **(d) Sinal atrasado $x[n] = u[n-2] - u[n-6]$ (amostras $n = 2, 3, 4, 5$):**
  Aplicando direto a **PG geral** com $a = 2$, $b = 5$, $N = 5 - 2 + 1 = 4$, razão $r = e^{-j\Omega}$ e primeiro termo $r^2 = e^{-j2\Omega}$:
  $$X(e^{j\Omega}) = \sum_{n=2}^{5} \left(e^{-j\Omega}\right)^n = e^{-j2\Omega}\cdot\underbrace{\frac{1 - e^{-j4\Omega}}{1 - e^{-j\Omega}}}_{= H_1(e^{j\Omega})\text{ da 17(b)}} = e^{-j2\Omega}\cdot e^{-j\frac{3}{2}\Omega}\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)} = e^{-j\frac{7}{2}\Omega}\frac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$$
  *(Somando os expoentes: $-2 - \frac{3}{2} = -\frac{7}{2}$. Pelo atalho de deslocamento: $x[n] = h_1[n - 2] \implies X(e^{j\Omega}) = e^{-j2\Omega}H_1(e^{j\Omega})$.)*

---

## Resoluções do Bloco 6

### Resolução da Questão 18 *(Oppenheim Prob. 3.19a,b,c)*
- **(a) Achar $H(j\omega)$ pela EDO $\dfrac{dy(t)}{dt} + y(t) = x(t)$ (4 passos):**
  1. **Montar as 3 peças:** $x(t) = e^{j\omega t}$, $\;y(t) = H(j\omega)e^{j\omega t}\;$ e, derivando $y(t)$ em relação a $t$ *(lembrando que $H(j\omega)$ é constante em $t$!)*:
     $$\frac{dy(t)}{dt} = H(j\omega)\cdot\frac{d}{dt}\!\left(e^{j\omega t}\right) = j\omega\,H(j\omega)e^{j\omega t}$$
  2. **Substituir tudo na EDO:**
     $$j\omega\,H(j\omega)e^{j\omega t} + H(j\omega)e^{j\omega t} = e^{j\omega t}$$
  3. **Cortar $e^{j\omega t}$ dos dois lados** *(como $e^{j\omega t} \ne 0$, dividimos toda a equação por $e^{j\omega t}$)*:
     $$j\omega\,H(j\omega) + H(j\omega) = 1$$
  4. **Colocar $H(j\omega)$ em evidência e isolar:**
     $$H(j\omega)\,(1 + j\omega) = 1 \implies H(j\omega) = \frac{1}{1 + j\omega}$$
- **(b) Saída $y(t)$ para $x(t) = \cos(t)$ (5 passos):**
  1. **Ler a frequência $\omega_0$ da entrada:** em $x(t) = \cos(1\cdot t + 0)$, temos **$\omega_0 = 1\text{ rad/s}$** e $\phi_0 = 0$.
  2. **Avaliar $H(j\omega)$ em $\omega = 1$:** $H(j1) = \dfrac{1}{1 + j\cdot 1} = \dfrac{1}{1 + j}$.
  3. **Passar o denominador $1 + j$ para polar $r\,e^{j\theta}$** ($a = 1$, $b = 1$):
     - Módulo: $r = \sqrt{1^2 + 1^2} = \sqrt{2}$.
     - Ângulo: $\theta = \operatorname{arctg}(1/1) = 45^\circ = \dfrac{\pi}{4}$.
     - Logo: $1 + j = \sqrt{2}\,e^{+j\pi/4}$.
  4. **Subir a exponencial trocando o sinal do expoente** ($\frac{1}{e^{+j\theta}} = e^{-j\theta}$):
     $$H(j1) = \frac{1}{\sqrt{2}\,e^{+j\pi/4}} = \frac{1}{\sqrt{2}}\,e^{-j\pi/4} \implies \lvert H(j1)\rvert = \frac{1}{\sqrt{2}} \quad\text{e}\quad \measuredangle H(j1) = -\frac{\pi}{4}$$
  5. **Jogar na fórmula da saída senoidal:**
     $$y(t) = \lvert H(j1)\rvert\cos\big(1\cdot t + 0 + \measuredangle H(j1)\big) = \frac{1}{\sqrt{2}}\cos\!\left(t - \frac{\pi}{4}\right)$$
- **(c) Escrever como $y(t) = A\,x(t - t_0)$ (de onde saem $A$ e $t_0$ sem precisar decorar!):**
  - **O que significa $y(t) = A\,x(t - t_0)$?** Significa que a saída é a **mesma onda da entrada $x(t)$**, só que com a altura multiplicada por **$A$** (ganho) e **atrasada no tempo em $t_0$ segundos** (trocar todo $t$ por $t - t_0$).
  - **Passo 1 — Montar $A\,x(t - t_0)$ para a entrada $x(t) = \cos(t)$:** trocando $t$ por $(t - t_0)$ dentro do cosseno, temos $x(t - t_0) = \cos(t - t_0)$, logo:
    $$A\,x(t - t_0) = A\cos(t - t_0)$$
  - **Passo 2 — Comparar peça por peça com a saída que achamos no item (b):**
    $$A\cos(t - t_0) \;=\; \frac{1}{\sqrt{2}}\cos\!\left(t - \frac{\pi}{4}\right)$$
    - Quem está multiplicando na frente? **$A = \dfrac{1}{\sqrt{2}}$**.
    - Quem está sendo subtraído de $t$ lá dentro? $-t_0 = -\dfrac{\pi}{4} \implies$ **$t_0 = +\dfrac{\pi}{4}\text{ s}$**.
  - **De onde vêm as fórmulas gerais $A = \lvert H(j\omega_0)\rvert$ e $t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}$? (Quando $\omega_0 \ne 1$ — isso é exatamente o Ex. 6.1 da Lista 3!):**
    Se a entrada for um cosseno qualquer $x(t) = \cos(\omega_0 t + \phi_0)$, ao trocar $t$ por $(t - t_0)$ o $\omega_0$ multiplica os dois termos (distributiva!):
    $$A\,x(t - t_0) = A\cos\!\big(\omega_0(t - t_0) + \phi_0\big) = A\cos(\omega_0 t + \phi_0 \underbrace{-\,\omega_0 t_0}_{\text{fase do atraso}})$$
    Comparando com a saída do sistema LIT $y(t) = \lvert H(j\omega_0)\rvert\cos(\omega_0 t + \phi_0 \underbrace{+\,\measuredangle H(j\omega_0)}_{\text{fase do sistema}})$:
    - Na frente do cosseno: **$A = \lvert H(j\omega_0)\rvert$**.
    - Dentro do cosseno: $-\omega_0 t_0 = +\measuredangle H(j\omega_0) \implies$ passando $-\omega_0$ dividindo, **$t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}$**.
    - *(Exemplo rápido para fixar o $\div\omega_0$: se $x(t) = \cos(2t)$ e a saída deu $3\cos(2t - \pi)$, colocamos o $2$ em evidência: $2t - \pi = 2\!\left(t - \frac{\pi}{2}\right)$, então o atraso é $t_0 = \frac{\pi}{2}$, e não $\pi$ — exatamente $t_0 = -\frac{-\pi}{2} = +\frac{\pi}{2}$!)*

---

### Resolução da Questão 19 *(Oppenheim Prob. 6.4a,b)*
- **Tradutor Direto: Tempo Contínuo (Q18) $\longleftrightarrow$ Tempo Discreto (Q19):**  
  A Q19 faz **exatamente a mesma coisa que a Q18**, só trocando as letras do contínuo para o discreto:

| O que é na prática | Na **Q18** (Tempo Contínuo) | Na **Q19** (Tempo Discreto) | Valor aqui na **Q19** |
| :--- | :--- | :--- | :--- |
| Variável do tempo | $t$ (segundos) | $n$ (número da amostra) | $n \in \mathbb{Z}$ |
| Entrada / Saída | $x(t)$ e $y(t)$ | $x[n]$ e $y[n]$ | $x_1[n], x_2[n] \to y_1[n], y_2[n]$ |
| Resposta ao impulso | $h(t)$ real | $h[n]$ real | real ($\implies$ módulo par!) |
| Frequência angular | $\omega$ (e da entrada: $\omega_0$) | $\Omega$ (e da entrada: $\Omega_0$) | **(a)** $\frac{\pi}{2}$; **(b)** $\frac{7\pi}{2} \to -\frac{\pi}{2}$ |
| Resposta em frequência | $H(j\omega)$ | $H(e^{j\Omega})$ | — |
| Ganho (multiplica amplitude) | $A = \lvert H(j\omega_0)\rvert$ | $A = \lvert H(e^{j\Omega_0})\rvert$ | **$2$** (em $\Omega = \pm\frac{\pi}{2}$) |
| Fase (soma no ângulo) | $\measuredangle H(j\omega_0)$ | $\measuredangle H(e^{j\Omega_0})$ | **$-2\Omega$** (para $\Omega \in [-\pi, \pi]$) |
| Atraso de tempo | $t_0 = -\dfrac{\measuredangle H(j\omega_0)}{\omega_0}$ (segundos) | $n_0 = \tau(\Omega) = -\dfrac{\measuredangle H(e^{j\Omega_0})}{\Omega_0}$ (amostras) | **$n_0 = -\dfrac{-2\Omega}{\Omega} = 2$ amostras** |
| Fórmula da saída | $\lvert H(j\omega_0)\rvert\cos\big(\omega_0 t + \phi_0 + \measuredangle H(j\omega_0)\big)$ | $\lvert H(e^{j\Omega_0})\rvert\cos\big(\Omega_0 n + \phi_0 + \measuredangle H(e^{j\Omega_0})\big)$ | *(vale igual para $\operatorname{sen}$!)* |
| Forma "atrasada" | $y(t) = A\,x(t - t_0)$ | $y[n] = A\,x[n - n_0]$ | **$y[n] = 2\,x[n - 2]$** |
| **Única diferença do discreto** | $\omega$ pode ser qualquer real | $\Omega$ repete a cada $2\pi$ $\to$ **reduzir para $[-\pi, +\pi]$** | na **(b)**: $\frac{7\pi}{2} - 4\pi = -\frac{\pi}{2}$ |

- **(a) Para $x_1[n] = \cos\!\left(\dfrac{\pi}{2}n\right)$ (3 passos — espelho exato da Q18b!):**
  1. **Ler a frequência da entrada** *(igual a ler $\omega_0 = 1$ em $\cos(1\cdot t)$ na Q18b)*: aqui $\Omega_0 = \dfrac{\pi}{2}$ *(já está dentro de $[-\pi, \pi]$!)*.
  2. **Pegar ganho $A$ e fase em $\Omega_0 = \frac{\pi}{2}$** *(igual a achar $\lvert H(j1)\rvert$ e $\measuredangle H(j1)$ na Q18b)*:
     $$A = \left\lvert H\left(e^{j\pi/2}\right)\right\rvert = 2 \qquad \text{e} \qquad \measuredangle H\!\left(e^{j\pi/2}\right) = -2\left(\frac{\pi}{2}\right) = -\pi$$
  3. **Montar a saída** *(igual a $y(t) = \frac{1}{\sqrt{2}}\cos(t - \frac{\pi}{4})$ na Q18b; tirar $\pi = 180^\circ$ de um cosseno apenas inverte o sinal dele!)*:
     $$y_1[n] = 2\cos\!\left(\frac{\pi}{2}n - \pi\right) = -2\cos\!\left(\frac{\pi}{2}n\right)$$
     *(Conferência pelo formato $A\,x_1[n - n_0]$ da Q18c: $2\cos\big(\frac{\pi}{2}(n - 2)\big) = 2\cos\big(\frac{\pi}{2}n - \pi\big)$ — idêntico!)*
- **(b) Para $x_2[n] = \operatorname{sen}\!\left(\dfrac{7\pi}{2}n + \dfrac{\pi}{4}\right)$ (pegadinha do discreto: $\frac{7\pi}{2} = 3{,}5\pi$ passou de $\pi$!):**
  - **Jeito 1 — Reduzir $\Omega_0$ tirando voltas de $2\pi$ até cair em $[-\pi, +\pi]$:**
    1. Subtraímos $4\pi = \frac{8\pi}{2}$ *(2 voltas completas, que não mudam nada no tempo discreto pois $n$ é inteiro)*:
       $$\frac{7\pi}{2} - \frac{8\pi}{2} = -\frac{\pi}{2} \quad \text{(agora está dentro de } [-\pi, +\pi]\text{!)}$$
    2. Avaliamos ganho $A$ e fase em $\Omega_0 = -\dfrac{\pi}{2}$:
       - Ganho: $A = \left\lvert H\left(e^{-j\pi/2}\right)\right\rvert = \left\lvert H\left(e^{+j\pi/2}\right)\right\rvert = 2$ *(pois $h[n]$ é real $\implies$ módulo é par!)*.
       - Fase: $\measuredangle H\!\left(e^{-j\pi/2}\right) = -2\left(-\dfrac{\pi}{2}\right) = +\pi$.
    3. Montamos a saída somando $+\pi$ no ângulo *(como $+\pi$ e $-\pi$ são o mesmo giro de $180^\circ$, $\frac{\pi}{4} + \pi$ equivale a $\frac{\pi}{4} - \pi = -\frac{3\pi}{4}$)*:
       $$y_2[n] = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n + \frac{\pi}{4} + \pi\right) = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n - \frac{3\pi}{4}\right)$$
  - **Jeito 2 — Atalho direto pela forma $A\,x[n - n_0]$ (espelho da Q18c: $y(t) = A\,x(t - t_0)$!):**
    Como o ganho é $A = 2$ e o atraso é $n_0 = \tau(\Omega) = 2$ amostras, basta trocar $n$ por $(n - 2)$ e multiplicar por $2$:
    $$y_2[n] = 2\,x_2[n - 2] = 2\operatorname{sen}\!\left(\frac{7\pi}{2}(n - 2) + \frac{\pi}{4}\right) = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n - 7\pi + \frac{\pi}{4}\right)$$
    Como $-7\pi = -6\pi - \pi$ e $-6\pi$ são $3$ voltas completas (somem!), resta $-\pi + \frac{\pi}{4} = -\frac{3\pi}{4}$:
    $$y_2[n] = 2\operatorname{sen}\!\left(\frac{7\pi}{2}n - \frac{3\pi}{4}\right)$$

---

### Resolução da Questão 20 *(Oppenheim Prob. 3.15)*
- **Entendendo a história (intuição da "catraca de frequências"):**
  O filtro passa-baixas ideal funciona como uma peneira: tudo que tem frequência entre **$-100$ e $+100\text{ rad/s}$** passa multiplicado por **$1$** (intacto); tudo que está **fora** ($\lvert\omega\rvert > 100$) é multiplicado por **$0$** (apagado!). Se $x(t)$ entrou e saiu **idêntico** ($y(t) = x(t)$), é porque $x(t)$ já não tinha nenhuma harmônica fora de $[-100, +100]$!
1. **Calcular a frequência fundamental $\omega_0$ de $x(t)$** *(dividir por fração = multiplicar pelo inverso!)*:
   $$\omega_0 = \frac{2\pi}{T_0} = \frac{2\pi}{\pi/6} = 2\pi\cdot\frac{6}{\pi} = 12\text{ rad/s}$$
2. **Ver em qual frequência $\omega$ mora cada harmônica $k$:**
   Na Série de Fourier $x(t) = \sum a_k e^{jk\omega_0 t}$, cada coeficiente $a_k$ corresponde à frequência:
   $$\omega_k = k\omega_0 = 12k\text{ rad/s}$$
   *(Ex.: $k = 0 \to 0$; $k = \pm 1 \to \pm 12$; $\dots$; $k = \pm 8 \to \pm 96$; $k = \pm 9 \to \pm 108$.)*
3. **Aplicar a regra da saída periódica ($b_k = a_k\cdot H(jk\omega_0)$):**
   $$b_k = a_k\cdot H(j12k) = \begin{cases} a_k\cdot 1 = a_k, & \text{se } \lvert 12k\rvert \le 100 \text{ (passa intacto)} \\ a_k\cdot 0 = 0, & \text{se } \lvert 12k\rvert > 100 \text{ (cortado pelo filtro!)} \end{cases}$$
4. **Usar a condição do enunciado ($y(t) = x(t) \iff b_k = a_k$ para todo $k$):**
   - Para $\lvert 12k\rvert \le 100$: $b_k = a_k$ já vale automaticamente para qualquer $a_k$ (não podemos garantir que $a_k = 0$).
   - Para $\lvert 12k\rvert > 100$: o filtro força **$b_k = 0$**. Como precisamos ter $b_k = a_k$, fica garantido que **$a_k = 0$**!
5. **Descobrir quais inteiros $k$ satisfazem $\lvert 12k\rvert > 100$:**
   $$\lvert 12k\rvert > 100 \iff 12\lvert k\rvert > 100 \iff \lvert k\rvert > \frac{100}{12} = 8{,}333\dots$$
   Conferindo na prática (como $k$ só pode ser **inteiro**!):
   - $\lvert k\rvert = 8 \implies \lvert 12\cdot 8\rvert = 96 \le 100$ (**passa** pelo filtro — não precisa ser $0$!).
   - $\lvert k\rvert = 9 \implies \lvert 12\cdot 9\rvert = 108 > 100$ (**cortado** pelo filtro $\implies a_{\pm 9} = 0$!).
   - **Conclusão:** garante-se que **$a_k = 0$ para todo inteiro $k$ com $\lvert k\rvert > 8$** (isto é, **$\lvert k\rvert \ge 9$**, ou seja, $k = \pm 9, \pm 10, \pm 11, \dots$).

---

### Resolução da Questão 20B *(Lista 3, Q8 — Demonstração da Propriedade da Convolução na DTFT)*
1. **Escrever a definição da DTFT da saída $y[n]$:**
   $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty} y[n]\,e^{-j\Omega n}$$
2. **Substituir $y[n]$ pela definição da soma de convolução** ($y[n] = x[n] \ast h[n] = \sum_{k=-\infty}^{+\infty} x[k]\,h[n-k]$):
   $$Y(e^{j\Omega}) = \sum_{n=-\infty}^{+\infty}\left(\sum_{k=-\infty}^{+\infty} x[k]\,h[n-k]\right)e^{-j\Omega n}$$
3. **Trocar a ordem dos somatórios e puxar $x[k]$ para fora do somatório em $n$:**
   Como no somatório interno a única variável que muda é **$n$**, o termo $x[k]$ **não depende de $n$** (é constante para esse somatório!), então sai para fora:
   $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{n=-\infty}^{+\infty} h[n-k]\,e^{-j\Omega n}\right)$$
4. **Fazer a troca de variável $m = n - k$ no somatório interno:**
   - Definimos **$m = n - k$** para limpar o argumento de $h[n-k]$ para $h[m]$.
   - Isolando $n$: **$n = m + k$**.
   - **Limites:** com $k$ fixo, quando $n$ vai de $-\infty$ até $+\infty$, $m = n - k$ também percorre todos os inteiros de $-\infty$ até $+\infty$.
   $$Y(e^{j\Omega}) = \sum_{k=-\infty}^{+\infty} x[k]\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega(m+k)}\right)$$
5. **Quebrar a exponencial e separar os dois somatórios independentes:**
   Usando $e^{-j\Omega(m+k)} = e^{-j\Omega m}\cdot e^{-j\Omega k}$ e puxando $e^{-j\Omega k}$ para fora do somatório em $m$ *(pois não depende de $m$!)*:
   $$Y(e^{j\Omega}) = \underbrace{\left(\sum_{k=-\infty}^{+\infty} x[k]\,e^{-j\Omega k}\right)}_{=\,X(e^{j\Omega})}\cdot\underbrace{\left(\sum_{m=-\infty}^{+\infty} h[m]\,e^{-j\Omega m}\right)}_{=\,H(e^{j\Omega})} = X(e^{j\Omega})\cdot H(e^{j\Omega}) \qquad \text{(C.Q.D.)}$$
   *(A letra do contador — $n$, $k$ ou $m$ — é apenas uma variável muda de somatório; logo os dois parênteses são exatamente as definições de $X(e^{j\Omega})$ e $H(e^{j\Omega})$!)*
   - **Bônus (Tempo Contínuo — CTFT):** se cair $y(t) = x(t) \ast h(t) \implies Y(j\omega) = X(j\omega)\cdot H(j\omega)$, são exatamente os mesmos 5 passos, trocando $\sum \to \int$, $n \to t$, $k \to \tau$, $m = t - \tau$ ($dt = dm$) e $\Omega \to \omega$.

---

## Resoluções e Gráficos do Bloco 7

### Resolução da Questão 21 *(Espectro de Hastes da Série de Fourier)*
1. Abrindo por Euler:
   $$x(t) = 1 + 2\left(\frac{1}{2}e^{j\omega_0 t} + \frac{1}{2}e^{-j\omega_0 t}\right) + 4\left(\frac{1}{2j}e^{j2\omega_0 t} - \frac{1}{2j}e^{-j2\omega_0 t}\right) = 1 + e^{j\omega_0 t} + e^{-j\omega_0 t} - 2j\,e^{j2\omega_0 t} + 2j\,e^{-j2\omega_0 t}$$
2. Passando cada $a_k$ para forma polar (Módulo e Fase):
   - $k = 0$: $a_0 = 1 = 1\,e^{j0} \implies \lvert a_0\rvert = 1$, $\;\measuredangle a_0 = 0$
   - $k = \pm 1$: $a_1 = a_{-1} = 1 = 1\,e^{j0} \implies \lvert a_{\pm 1}\rvert = 1$, $\;\measuredangle a_{\pm 1} = 0$
   - $k = +2$: $a_2 = -2j = 2\,e^{-j\pi/2} \implies \lvert a_2\rvert = 2$, $\;\measuredangle a_2 = -\dfrac{\pi}{2}$
   - $k = -2$: $a_{-2} = +2j = 2\,e^{+j\pi/2} \implies \lvert a_{-2}\rvert = 2$, $\;\measuredangle a_{-2} = +\dfrac{\pi}{2}$
   - $k = \pm 3$: $a_{\pm 3} = 0$.

![Gabarito Gráfico Q21](graficos/q21_espectro_serie.png)

---

### Resolução da Questão 22 *(Rebatimento da Magnitude + Saltos de $\pi$ na Fase)*
1. **Zeros:** $2\cos(\omega) = 0 \iff \omega = \pm\dfrac{\pi}{2}, \pm\dfrac{3\pi}{2}$ dentro de $[-2\pi, 2\pi]$.
2. **Magnitude:** $\lvert X(j\omega)\rvert = 2\lvert\cos(\omega)\rvert$ — os vales negativos em $(\frac{\pi}{2}, \frac{3\pi}{2})$ e $(-\frac{3\pi}{2}, -\frac{\pi}{2})$ são **rebatidos para cima** com pico $+2$ em $\omega = 0, \pm\pi, \pm 2\pi$.
3. **Fase:**
   - Onde $\cos(\omega) > 0$, isto é, em $\left(-2\pi, -\frac{3\pi}{2}\right) \cup \left(-\frac{\pi}{2}, \frac{\pi}{2}\right) \cup \left(\frac{3\pi}{2}, 2\pi\right)$: $\measuredangle X(j\omega) = 0$.
   - Onde $\cos(\omega) < 0$, isto é, em $\left(-\frac{3\pi}{2}, -\frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{2}\right)$: $\measuredangle X(j\omega) = \pi$ (ou $-\pi$).

![Gabarito Gráfico Q22](graficos/q22_cosseno_rebate_saltos.png)

---

### Resolução da Questão 23 *(Magnitude em Sino + Soma de Fases)*
1. Escrevendo numerador e denominador na forma polar ($2 + j\omega = \sqrt{4 + \omega^2}\,e^{j\operatorname{arctg}(\omega/2)}$):
   $$X(j\omega) = \frac{1\cdot e^{-j\omega}}{\sqrt{4 + \omega^2}\,e^{j\operatorname{arctg}(\omega/2)}} = \frac{1}{\sqrt{4 + \omega^2}}\,e^{j\big(-\omega - \operatorname{arctg}(\omega/2)\big)}$$
2. **Pontos-chave para o esboço no papel:**
   - Em $\omega = 0$: $\lvert X(j0)\rvert = \dfrac{1}{2} = 0{,}5$ e $\measuredangle X(j0) = 0$.
   - Em $\omega = +2$: $\lvert X(j2)\rvert = \dfrac{1}{\sqrt{8}} = \dfrac{1}{2\sqrt{2}} \approx 0{,}35$ e $\measuredangle X(j2) = -2 - \dfrac{\pi}{4} \approx -2{,}79\text{ rad}$.
   - Em $\omega = -2$: $\lvert X(-j2)\rvert = \dfrac{1}{2\sqrt{2}} \approx 0{,}35$ (par!) e $\measuredangle X(-j2) = +2 + \dfrac{\pi}{4} \approx +2{,}79\text{ rad}$ (ímpar!).
   - Quando $\omega \to \pm\infty$: $\lvert X(j\omega)\rvert \to 0$.

![Gabarito Gráfico Q23](graficos/q23_exponencial_atrasada.png)

---

### Resolução da Questão 24 *(Treino Visual Completo da Questão 2 da Prova Antiga / Lista 3 Q3)*
1. **Transformada $X(j\omega) = \frac{2\operatorname{sen}(\omega)}{\omega}$:**
   - Curva contínua com pico $X(j0) = 2$ e zeros em $\omega = \pm\pi, \pm 2\pi, \pm 3\pi$.
   - Lóbulos laterais em $(\pi, 2\pi)$ e $(-2\pi, -\pi)$ são negativos em $X(j\omega)$, portanto **rebatem para cima** em $\lvert X(j\omega)\rvert$ e geram **fase $\pm\pi$** em $\measuredangle X(j\omega)$!
2. **Série de Fourier $a_k = \frac{\operatorname{sen}(k\pi/2)}{k\pi}$ ($T_0 = 4, \omega_0 = \frac{\pi}{2}$):**
   - Calculando alguns pontos para guiar as hastes:
     - $k = 0 \implies a_0 = \dfrac{1}{2}$ (fase $0$)
     - $k = \pm 1 \implies a_{\pm 1} = +\dfrac{1}{\pi} \approx 0{,}32$ (fase $0$)
     - $k = \pm 2 \implies a_{\pm 2} = 0$ (cai exatamente no 1º zero da envoltória!)
     - $k = \pm 3 \implies a_{\pm 3} = -\dfrac{1}{3\pi} \approx -0{,}11 \implies \lvert a_{\pm 3}\rvert = \dfrac{1}{3\pi}$ e **fase $\pm\pi$** (pois $a_{\pm 3} < 0$!)
     - $k = \pm 4 \implies a_{\pm 4} = 0$; $\; k = \pm 5 \implies a_{\pm 5} = +\dfrac{1}{5\pi}$ (fase $0$).

![Gabarito Gráfico Q24](graficos/q24_pulso_ctft_vs_ctfs.png)

---

### Resolução da Questão 25 *(Treino Visual Completo da Questão 2 da Lista 3 com $N = 4$)*
1. Escrevendo $H_1(e^{j\Omega}) = R(\Omega)\,e^{-j\frac{3}{2}\Omega}$, onde $R(\Omega) = \dfrac{\operatorname{sen}(2\Omega)}{\operatorname{sen}(\Omega/2)}$:
   - **Pico principal:** em $\Omega = 0$ e $\Omega = \pm 2\pi$, $\lvert H_1\rvert = N = 4$.
   - **Zeros:** ocorrem onde $\operatorname{sen}(2\Omega) = 0$ com $\operatorname{sen}(\Omega/2) \ne 0$, ou seja, em $\Omega = \pm\dfrac{\pi}{2}, \pm\pi, \pm\dfrac{3\pi}{2}$.
2. **Como desenhar a fase sem errar:**
   - No lóbulo central $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, temos $R(\Omega) > 0$, então a fase é simplesmente a reta $\measuredangle H_1(e^{j\Omega}) = -\dfrac{3}{2}\Omega$ (vai de $+\frac{3\pi}{4}$ até $-\frac{3\pi}{4}$).
   - Em $\Omega = \frac{\pi}{2}$, $R(\Omega)$ fica **negativo**, então a fase dá um **salto vertical de $+\pi$** (sobe de $-\frac{3\pi}{4}$ para $+\frac{\pi}{4}$) e continua descendo com a mesma inclinação $-\frac{3}{2}$ até $-\frac{\pi}{2}$ em $\Omega = \pi$.
   - Em $\Omega = \pi$, $R(\Omega)$ volta a ficar **positivo**, dando novo salto de $+\pi$ (sobe para $+\frac{\pi}{2}$) e segue repetindo com período $2\pi$!

![Gabarito Gráfico Q25](graficos/q25_dtft_pg_n4.png)

