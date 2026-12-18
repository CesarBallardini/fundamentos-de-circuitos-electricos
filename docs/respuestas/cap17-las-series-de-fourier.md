# Respuestas del capítulo 17: Las series de Fourier

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap17/soluciones_cap17.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.

## Sección 17.2

<div class="problema" id="p17-1" markdown>

**17.1** — a) T = 2 s; b) = no es periódica; c) T = 6.283 s; d) T = 3.142 s; e) T = 10 s; f) = periódica con cualquier T: una constante no tiene período fundamental; g) = no es periódica; si se exige un período fundamental: f) = no es periódica

Una suma de senoides es periódica si sus frecuencias son múltiplos enteros de una ω0 (su máximo común divisor) y entonces T = 2π/ω0: a) ω0 = π; b) 1 y 2π no tienen razón racional; c) sen 3t cos 4t = (sen 7t − sen t)/2, ω0 = 1; d) cos² t = (1 + cos 2t)/2, ω0 = 2; e) 0.4π y 0.6π, ω0 = 0.2π; g) la exponencial decrece siempre. *Nota: El enunciado admite dos lecturas para f), la constante 10. Si ser periódica sólo exige f(t + T) = f(t) para algún T > 0, la constante lo cumple con cualquier T y es periódica. Si además se exige un período fundamental, el menor T > 0 que lo cumple, no es periódica, porque ningún T es el mínimo.*

??? example "Código del problema 17.1"

    === "Python"

        ```python title="problema_17_1.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_1.py"
        ```

    === "Octave"

        ```matlab title="problema_17_1.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_1.m"
        ```

</div>

<div class="problema" id="p17-2" markdown>

**17.2** — f(t) = $\dfrac{\lvert t\rvert}{\pi}$ en $-\pi < t < \pi$, $T = 2\pi$ s; error máximo con n ≤ 1, 5, 25 = 0.09472, 0.03347, 0.00779

Es la onda triangular de la tabla 17.3 con A = 1 y T = 2π: vale 0 en t = 0 y 1 en t = ±π, con tramos rectos; se suman los términos con NumPy hasta el orden N y se compara con ∣t∣/π. *Nota: La gráfica pedida es la de la suma truncada; el error máximo, en los vértices, decae como 1/N.*

??? example "Código del problema 17.2"

    === "Python"

        ```python title="problema_17_2.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_2.py"
        ```

    === "Octave"

        ```matlab title="problema_17_2.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_2.m"
        ```

</div>

<div class="problema" id="p17-3" markdown>

[![Figura 17.47 del libro](img/cap17/fig-17-47.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-47.png)

**17.3** — a0 = 3.75; an = $-\dfrac{5}{n\pi}\,\text{sen}\dfrac{n\pi}{2}$; bn = $\dfrac{5}{n\pi}\left(1 + \cos\dfrac{n\pi}{2} - 2\cos n\pi\right)$; a1…a4 = −1.592, 0, 0.5305, 0; b1…b4 = 4.775, −1.592, 1.592, 0; An (n = 1…6) = 5.033, 1.592, 1.678, 0, 1.007, 0.5305; φn (n = 1…6) = −108.4, 90, −71.57, 0, −108.4, 90°

T = 4, ω0 = π/2; integrales de (17.8) y (17.9) por tramos constantes, ∫cos = sen/ω. Espectros: An∠φn = an − j·bn.

??? example "Código del problema 17.3"

    === "Python"

        ```python title="problema_17_3.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_3.py"
        ```

    === "Octave"

        ```matlab title="problema_17_3.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_3.m"
        ```

</div>

<div class="problema" id="p17-4" markdown>

[![Figura 17.48 del libro](img/cap17/fig-17-48.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-48.png)

**17.4** — f(t) = $5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1}{n}\,\text{sen}\,n\pi t$; An (n = 1…4) = 3.183, 1.592, 1.061, 0.7958; φn (n = 1…4) = −90, −90, −90, −90°

f = 10 − 5t en 0 < t < 2 (ω0 = π): es 10 menos el diente de sierra de la tabla 17.3 con A = 10; a0 = 5, an = 0, bn = 10/(nπ). An = 10/(nπ) y φn = −90° (senos puros).

??? example "Código del problema 17.4"

    === "Python"

        ```python title="problema_17_4.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_4.py"
        ```

    === "Octave"

        ```matlab title="problema_17_4.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_4.m"
        ```

</div>

<div class="problema" id="p17-5" markdown>

[![Figura 17.49 del libro](img/cap17/fig-17-49.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-49.png)

**17.5** — z(t) = $-\dfrac12 + \dfrac{6}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}\,\text{sen}\,nt$; a1…a5 = 0, 0, 0, 0, 0; b1…b5 = 1.91, 0, 0.6366, 0, 0.382

a0 = (1 − 2)/2; an = 0; bn = (1/π)[(1 − cos nπ)/n + 2(1 − cos nπ)/n] = 6/(nπ) para n impar. Es −1/2 más una cuadrada de ±1.5, impar y de media onda.

??? example "Código del problema 17.5"

    === "Python"

        ```python title="problema_17_5.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_5.py"
        ```

    === "Octave"

        ```matlab title="problema_17_5.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_5.m"
        ```

</div>

<div class="problema" id="p17-6" markdown>

**17.6** — f(t) = $7.5 - \dfrac{10}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}\,\text{sen}\,nt$; a1…a5 = 0, 0, 0, 0, 0; b1…b5 = −3.183, 0, −1.061, 0, −0.6366

a0 = (5 + 10)/2; an = 0; bn = (1/π)[5(1 − cos nπ) − 10(1 − cos nπ)]/n = −10/(nπ) para n impar.

??? example "Código del problema 17.6"

    === "Python"

        ```python title="problema_17_6.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_6.py"
        ```

    === "Octave"

        ```matlab title="problema_17_6.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_6.m"
        ```

</div>

<div class="problema" id="p17-7" markdown>

[![Figura 17.50 del libro](img/cap17/fig-17-50.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-50.png)

**17.7** — a0 = 1; an = $\dfrac{3}{n\pi}\,\text{sen}\dfrac{4n\pi}{3}$; bn = $\dfrac{3}{n\pi}\left(1 - \cos\dfrac{4n\pi}{3}\right)$; a1…a4 = −0.827, 0.4135, 0, −0.2067; b1…b4 = 1.432, 0.7162, 0, 0.3581; An (n = 1…4) = 1.654, 0.827, 0, 0.4135; φn (n = 1…4) = −120, −60, 0, −120°

T = 3, ω0 = 2π/3; a0 = (2·2 − 1)/3; an y bn por tramos, con sen 2nω0 = sen(4nπ/3) y sen 3nω0 = 0. Las armónicas múltiplos de 3 se anulan.

??? example "Código del problema 17.7"

    === "Python"

        ```python title="problema_17_7.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_7.py"
        ```

    === "Octave"

        ```matlab title="problema_17_7.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_7.m"
        ```

</div>

<div class="problema" id="p17-8" markdown>

[![Figura 17.51 del libro](img/cap17/fig-17-51.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-51.png)

**17.8** — cn = $\dfrac52\left[\dfrac{1 - (-1)^n}{n^2\pi^2} - \dfrac{j}{n\pi}\right]$, $n \neq 0$; c0 = 1.25; c1…c3 = 0.9433∠−57.52°, 0.3979∠−90.00°, 0.2712∠−78.02°; f(t) = $\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t}$

cn = (1/2)∫ 5(1 − t)e^(−jnπt) dt de 0 a 1, por partes: ∫(1 − t)e^(−jat) = 1/(ja) + (1 − e^(−ja))/a², con a = nπ; c0 = área/T = 2.5/2.

??? example "Código del problema 17.8"

    === "Python"

        ```python title="problema_17_8.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_8.py"
        ```

    === "Octave"

        ```matlab title="problema_17_8.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_8.m"
        ```

</div>

<div class="problema" id="p17-9" markdown>

[![Figura 17.52 del libro](img/cap17/fig-17-52.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-52.png)

**17.9** — a0 = 3.183; an = $a_1 = 5$; $a_n = \dfrac{20\cos(n\pi/2)}{\pi(1 - n^2)}$, $n \geq 2$; bn = 0; a1…a4 = 5, 2.122, 0, −0.4244

Función par (bn = 0), ω0 = π/4; an = (4/T)∫ 10 cos(πt/4) cos(nπt/4) dt de 0 a 2, con el producto de cosenos como suma. *Nota: Los tres primeros términos armónicos son n = 1, 2, 3: a1 = 5, a2 = 2.122 y a3 = 0; si se cuentan sólo los no nulos, el tercero es a4 = −0.4244. Las armónicas impares mayores que 1 se anulan.*

??? example "Código del problema 17.9"

    === "Python"

        ```python title="problema_17_9.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_9.py"
        ```

    === "Octave"

        ```matlab title="problema_17_9.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_9.m"
        ```

</div>

<div class="problema" id="p17-10" markdown>

[![Figura 17.53 del libro](img/cap17/fig-17-53.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-53.png)

**17.10** — cn = $-\dfrac{jV_o}{n\pi}$ para $n$ impar; 0 para $n$ par $\neq 0$; $c_0 = \dfrac{V_o}{2}$; v(t) = $\dfrac{V_o}{2} - \dfrac{jV_o}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}e^{jnt}$; c1, c3 con Vo = 1 = 0.3183∠−90.00°, 0.1061∠−90.00°

cn = (1/2π)∫ Vo e^(−jnt) dt de 0 a π = Vo(1 − e^(−jnπ))/(j2πn); la suma va sobre los n impares positivos y negativos.

??? example "Código del problema 17.10"

    === "Python"

        ```python title="problema_17_10.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_10.py"
        ```

    === "Octave"

        ```matlab title="problema_17_10.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_10.m"
        ```

</div>

<div class="problema" id="p17-11" markdown>

[![Figura 17.54 del libro](img/cap17/fig-17-54.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-54.png)

**17.11** — cn = $\dfrac14\left[\dfrac{j e^{-jn\pi/2}}{n\pi/2} + \dfrac{1 - e^{jn\pi/2}}{(n\pi/2)^2}\right]$, $n \neq 0$; $c_0 = \dfrac38$; c0 = 0.375; c1…c3 = 0.2795∠−21.26°, 0.09433∠−57.52°, 0.04328∠164.92°; y(t) = $\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t/2}$

ω0 = π/2; cn = (1/4)[∫(t + 1)e^(−jat) de −1 a 0 + ∫e^(−jat) de 0 a 1], con a = nπ/2 e integración por partes; c0 = área/T = 1.5/4.

??? example "Código del problema 17.11"

    === "Python"

        ```python title="problema_17_11.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_11.py"
        ```

    === "Octave"

        ```matlab title="problema_17_11.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_11.m"
        ```

</div>

<div class="problema" id="p17-12" markdown>

**17.12** — v(t) = $\dfrac{2\pi^2}{3} - 4\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos nt}{n^2}$ V; a0 = 6.58 V; a1…a3 = −4, −1, −0.4444; b1…b3 = 0, 0, 0

a0 = (1/2π)∫(2πt − t²)dt = 2π²/3; con ∫t cos nt = 0, ∫t² cos nt = 4π/n², ∫t sen nt = −2π/n y ∫t² sen nt = −4π²/n (de 0 a 2π): an = −4/n² y bn = 0 (la onda es par respecto de t = π).

??? example "Código del problema 17.12"

    === "Python"

        ```python title="problema_17_12.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_12.py"
        ```

    === "Octave"

        ```matlab title="problema_17_12.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_12.m"
        ```

</div>

<div class="problema" id="p17-13" markdown>

**17.13** — h(t) = $\dfrac{30}{\pi} - 5\,\text{sen}\,t - \dfrac{60}{\pi}\displaystyle\sum_{n\ \text{par}}\dfrac{\cos nt}{n^2 - 1}$; a0 = 9.549; a1…a4 = 0, −6.366, 0, −1.273; b1…b4 = −5, 0, 0, 0

h = 15∣sen t∣ − 5 sen t (en 0 < t < π da 10 sen t y en π < t < 2π, −20 sen t = 20 sen(t − π)); 15∣sen t∣ es la rectificada de onda completa de la tabla 17.3 con A = 15.

??? example "Código del problema 17.13"

    === "Python"

        ```python title="problema_17_13.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_13.py"
        ```

    === "Octave"

        ```matlab title="problema_17_13.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_13.m"
        ```

</div>

<div class="problema" id="p17-14" markdown>

**17.14** — f(t) = $2 + \displaystyle\sum_{n=1}^{\infty}\dfrac{10}{n^3 + 1}\left(\cos\dfrac{n\pi}{4}\cos 2nt - \text{sen}\dfrac{n\pi}{4}\,\text{sen}\,2nt\right)$; an = $\dfrac{10\cos(n\pi/4)}{n^3 + 1}$; bn = $-\dfrac{10\,\text{sen}(n\pi/4)}{n^3 + 1}$; a1…a3 = 3.536, 0, −0.2525; b1…b3 = −3.536, −1.111, −0.2525

cos(x + θ) = cos θ cos x − sen θ sen x, con x = 2nt y θ = nπ/4.

??? example "Código del problema 17.14"

    === "Python"

        ```python title="problema_17_14.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_14.py"
        ```

    === "Octave"

        ```matlab title="problema_17_14.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_14.m"
        ```

</div>

<div class="problema" id="p17-15" markdown>

**17.15** — An = $\sqrt{\dfrac{16}{(n^2 + 1)^2} + \dfrac{1}{n^6}}$; a) φn = $-\tan^{-1}\dfrac{n^2 + 1}{4n^3}$, con $f = 10 + \sum A_n\cos(10nt + \phi_n)$; b) θn = $\tan^{-1}\dfrac{4n^3}{n^2 + 1}$, con $f = 10 + \sum A_n\,\text{sen}(10nt + \theta_n)$; A1…A3 = 2.236, 0.8097, 0.4017; a) φ1…φ3 = −26.57, −8.881, −5.29°; b) θ1…θ3 = 63.43, 81.12, 84.71°

an cos x + bn sen x = An cos(x + φn) con An∠φn = an − j·bn, y = An sen(x + θn) con θn = φn + 90°.

??? example "Código del problema 17.15"

    === "Python"

        ```python title="problema_17_15.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_15.py"
        ```

    === "Octave"

        ```matlab title="problema_17_15.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_15.m"
        ```

</div>

<div class="problema" id="p17-16" markdown>

[![Figura 17.55 del libro](img/cap17/fig-17-55.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-55.png)

**17.16** — v2(t) = $\dfrac{8}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{(-1)^{(n-1)/2}}{n^2}\,\text{sen}\dfrac{n\pi t}{2}$ V; a1…a5 = 0, 0, 0, 0, 0; b1…b5 = 0.8106, 0, −0.09006, 0, 0.03242

v2(t) = 2·v1((t + 1)/2) − 1 (doble amplitud, doble período, corrida un segundo y sin cd); en la serie de v1, cos(nπ(t + 1)/2) = −(−1)^((n−1)/2) sen(nπt/2) para n impar.

??? example "Código del problema 17.16"

    === "Python"

        ```python title="problema_17_16.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_16.py"
        ```

    === "Octave"

        ```matlab title="problema_17_16.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_16.m"
        ```

</div>

## Sección 17.3

<div class="problema" id="p17-17" markdown>

**17.17** — a) 1 + t = ninguna; b) t² − 1 = par; c) cos nπt sen nπt = impar; d) sen² πt = par; e) e^(−t) = ninguna

Se compara f(−t) con f(t) y con −f(t); c) es (1/2) sen 2nπt, impar; a) y e) suman una parte par y una impar no nulas (e^(−t) = cosh t − senh t).

??? example "Código del problema 17.17"

    === "Python"

        ```python title="problema_17_17.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_17.py"
        ```

    === "Octave"

        ```matlab title="problema_17_17.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_17.m"
        ```

</div>

<div class="problema" id="p17-18" markdown>

[![Figura 17.56 del libro](img/cap17/fig-17-56.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-56.png)

**17.18** — f1: ω0 = 3.142 rad/s; f1: simetría = impar y de media onda (cuarto de onda impar); f2: ω0 = 2.094 rad/s; f2: simetría = par (el pulso de 1 < t < 2 se repite en −2 < t < −1); f3: ω0 = 1.571 rad/s; f3: simetría = par y de media onda (cuarto de onda par)

ω0 = 2π/T con T = 2, 3 y 4 s; se comparan f(−t) con ±f(t) y f(t + T/2) con −f(t). *Nota: f1: sólo bn de n impar, 8/(nπ); f2: sólo an (y cd 4/3); f3: sólo an de n impar, sin cd.*

??? example "Código del problema 17.18"

    === "Python"

        ```python title="problema_17_18.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_18.py"
        ```

    === "Octave"

        ```matlab title="problema_17_18.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_18.m"
        ```

</div>

<div class="problema" id="p17-19" markdown>

[![Figura 17.57 del libro](img/cap17/fig-17-57.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-57.png)

**17.19** — f(t) = $\dfrac{A}{4} + \displaystyle\sum_{n=1}^{\infty}\dfrac{4A}{n^2\pi^2}\left(1 - \cos\dfrac{n\pi}{2}\right)\cos\dfrac{n\pi(t - 1)}{2}$; a1…a4 = 0, −0.2026, 0, 0; b1…b4 = 0.4053, 0, −0.04503, 0

Se desplaza el origen al vértice: g(u) = A(1 − ∣u∣) es par y tiene an = 4A(1 − cos(nπ/2))/(n²π²); luego f(t) = g(t − 1), de modo que an = A·cos(nπ/2)·(…) y bn = A·sen(nπ/2)·(…). Valores con A = 1. *Nota: La figura no rotula la altura de los triángulos; se toma A = 1 y la serie escala con A.*

??? example "Código del problema 17.19"

    === "Python"

        ```python title="problema_17_19.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_19.py"
        ```

    === "Octave"

        ```matlab title="problema_17_19.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_19.m"
        ```

</div>

<div class="problema" id="p17-20" markdown>

[![Figura 17.58 del libro](img/cap17/fig-17-58.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-58.png)

**17.20** — f(t) = $2 + \dfrac{24}{\pi^2}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2n\pi/3) - \cos(n\pi/3)}{n^2}\cos\dfrac{n\pi t}{3}$; a1, a3, a5 = −2.432, 0.5404, −0.09727; f(2) con cd y n = 1, 3, 5 = 3.805; f(2) exacto = 4

Par (bn = 0), ω0 = π/3; an = (4/T)[∫4(t − 1)cos ωt de 1 a 2 + ∫4 cos ωt de 2 a 3]; se anulan las armónicas pares (2, 4, 6…) además de bn. *Nota: Se toman como «tres primeras armónicas distintas de cero» las de n = 1, 3 y 5, más la cd.*

??? example "Código del problema 17.20"

    === "Python"

        ```python title="problema_17_20.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_20.py"
        ```

    === "Octave"

        ```matlab title="problema_17_20.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_20.m"
        ```

</div>

<div class="problema" id="p17-21" markdown>

[![Figura 17.59 del libro](img/cap17/fig-17-59.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-59.png)

**17.21** — f(t) = $\dfrac12 + \dfrac{8}{\pi^2}\displaystyle\sum_{n=1}^{\infty}\dfrac{1 - \cos(n\pi/2)}{n^2}\cos\dfrac{n\pi t}{2}$; a1…a4 = 0.8106, 0.4053, 0.09006, 0; b1…b4 = 0, 0, 0, 0

Par, ω0 = π/2: a0 = área/T = 2/4; an = (4/T)∫2(1 − t)cos ωt dt de 0 a 1 = 2(1 − cos ω)/ω².

??? example "Código del problema 17.21"

    === "Python"

        ```python title="problema_17_21.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_21.py"
        ```

    === "Octave"

        ```matlab title="problema_17_21.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_21.m"
        ```

</div>

<div class="problema" id="p17-22" markdown>

[![Figura 17.60 del libro](img/cap17/fig-17-60.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-60.png)

**17.22** — a0 = 1; an = $\dfrac{8}{n\pi}\,\text{sen}\dfrac{n\pi}{2} + \dfrac{16}{n^2\pi^2}\left(\cos\dfrac{n\pi}{2} - 1\right)$; bn = 0; a1…a4 = 0.9253, −0.8106, −1.029, 0

Par, ω0 = π/2; an = (4/T)∫4t cos ωt dt de 0 a 1 = 4[sen ω/ω + (cos ω − 1)/ω²].

??? example "Código del problema 17.22"

    === "Python"

        ```python title="problema_17_22.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_22.py"
        ```

    === "Octave"

        ```matlab title="problema_17_22.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_22.m"
        ```

</div>

<div class="problema" id="p17-23" markdown>

[![Figura 17.61 del libro](img/cap17/fig-17-61.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-61.png)

**17.23** — f(t) = $\dfrac{2}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{(-1)^{n+1}}{n}\,\text{sen}\,n\pi t$; a1…a4 = 0, 0, 0, 0; b1…b4 = 0.6366, −0.3183, 0.2122, −0.1592

Impar (a0 = an = 0), ω0 = π; bn = (4/T)∫t sen nπt dt de 0 a 1 = −2 cos nπ/(nπ).

??? example "Código del problema 17.23"

    === "Python"

        ```python title="problema_17_23.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_23.py"
        ```

    === "Octave"

        ```matlab title="problema_17_23.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_23.m"
        ```

</div>

<div class="problema" id="p17-24" markdown>

[![Figura 17.62 del libro](img/cap17/fig-17-62.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-62.png)

**17.24** — bn = $\dfrac{2}{n\pi}\left[1 - 2(-1)^n\right]$ (an = 0, a0 = 0); a) a2 = 0; a) b2 = −0.3183; b) ω = 10 rad/s: An∠φn = 0.06366∠90.00°; c) f(π/2) con n = 1…4 = 1.273; c) f(π/2) exacto = 1.5; d) = en $t = \pi/2$: $\tfrac32 = \tfrac{6}{\pi}\left(1 - \tfrac13 + \tfrac15 - \cdots\right)$, de donde $\tfrac{\pi}{4} = 1 - \tfrac13 + \tfrac15 - \cdots$

Impar, ω0 = 1; bn = (2/π)∫(1 + t/π)sen nt dt de 0 a π. b) n = 10: b10 sen 10t = 0.06366 cos(10t + 90°). d) en t = π/2 sólo quedan los n impares, con sen(nπ/2) = (−1)^((n−1)/2). *Nota: No tiene simetría de media onda, por eso aparecen armónicas pares (bn = −2/(nπ)). En c) los cuatro primeros términos no nulos son n = 1…4, pero los pares valen 0 en t = π/2.*

??? example "Código del problema 17.24"

    === "Python"

        ```python title="problema_17_24.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_24.py"
        ```

    === "Octave"

        ```matlab title="problema_17_24.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_24.m"
        ```

</div>

<div class="problema" id="p17-25" markdown>

[![Figura 17.63 del libro](img/cap17/fig-17-63.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-63.png)

**17.25** — cn = $\dfrac{1 - e^{-j4n\pi/3}}{3}\left[\dfrac{je^{-j\theta}}{\theta} - \dfrac{1 - e^{-j\theta}}{\theta^2}\right]$, $\theta = \dfrac{2n\pi}{3}$; f(t) = $\displaystyle\sum_{n=1}^{\infty}\left(a_n\cos\dfrac{2n\pi t}{3} + b_n\,\text{sen}\dfrac{2n\pi t}{3}\right)$, $a_n = 2\,\text{Re}\,c_n$, $b_n = -2\,\text{Im}\,c_n$; a1…a4 = −0.1803, −0.2518, 0, 0.04042; b1…b4 = 0.4775, 0.2387, 0, 0.1194

ω0 = 2π/3; el tramo de 2 < t < 3 es el primero negado y retardado 2 s, así que cn = (1/3)(1 − e^(−j2θ))·∫t e^(−jθt) dt de 0 a 1. a0 = 0 y las armónicas múltiplos de 3 se anulan.

??? example "Código del problema 17.25"

    === "Python"

        ```python title="problema_17_25.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_25.py"
        ```

    === "Octave"

        ```matlab title="problema_17_25.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_25.m"
        ```

</div>

<div class="problema" id="p17-26" markdown>

[![Figura 17.64 del libro](img/cap17/fig-17-64.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-64.png)

**17.26** — f(t) = $4 - \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}(2n\pi/5) + \text{sen}(4n\pi/5)}{n}\cos\dfrac{2n\pi t}{5}$; a1…a5 = −4.898, 0.5782, −0.3854, 1.225, 0

Par (bn = 0), ω0 = 2π/5; an = (2/T)Σ altura·(sen ω·t1 − sen ω·t0)/ω por tramos, y con sen(8nπ/5) = −sen(2nπ/5) y sen(6nπ/5) = −sen(4nπ/5).

??? example "Código del problema 17.26"

    === "Python"

        ```python title="problema_17_26.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_26.py"
        ```

    === "Octave"

        ```matlab title="problema_17_26.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_26.m"
        ```

</div>

<div class="problema" id="p17-27" markdown>

[![Figura 17.65 del libro](img/cap17/fig-17-65.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-65.png)

**17.27** — a) simetría = impar (sin media onda); b) a3 = 0; b) b3 = −0.04503; bn = $-\dfrac{2}{n\pi}\cos\dfrac{n\pi}{2} + \dfrac{4}{n^2\pi^2}\,\text{sen}\dfrac{n\pi}{2}$; c) Frms con n = 1…5 = 0.3829; c) Frms exacto = 0.4082

Impar, ω0 = π/2; bn = (4/T)∫t sen ωt dt de 0 a 1. c) Parseval con las cinco primeras armónicas, todas no nulas: Frms = sqrt(Σ bn²/2); el exacto es sqrt((1/4)∫t² dt de −1 a 1).

??? example "Código del problema 17.27"

    === "Python"

        ```python title="problema_17_27.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_27.py"
        ```

    === "Octave"

        ```matlab title="problema_17_27.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_27.m"
        ```

</div>

<div class="problema" id="p17-28" markdown>

[![Figura 17.66 del libro](img/cap17/fig-17-66.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-66.png)

**17.28** — v(t) = $\displaystyle\sum_{n\ \text{impar}}\left(\dfrac{8}{n^2\pi^2}\cos n\pi t + \dfrac{4}{n\pi}\,\text{sen}\,n\pi t\right)$ V; a1…a5 = 0.8106, 0, 0.09006, 0, 0.03242; b1…b5 = 1.273, 0, 0.4244, 0, 0.2546

Media onda (a0 = 0, sólo n impar), ω0 = π; an = (4/T)∫2(1 − t)cos nπt dt de 0 a 1 = 4(1 − cos nπ)/(nπ)², bn = (4/T)∫2(1 − t)sen nπt dt = 4/(nπ).

??? example "Código del problema 17.28"

    === "Python"

        ```python title="problema_17_28.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_28.py"
        ```

    === "Octave"

        ```matlab title="problema_17_28.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_28.m"
        ```

</div>

<div class="problema" id="p17-29" markdown>

[![Figura 17.67 del libro](img/cap17/fig-17-67.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-67.png)

**17.29** — f(t) = $\displaystyle\sum_{n\ \text{impar}}\left(\dfrac{4}{\pi n^2}\cos nt - \dfrac{2}{n}\,\text{sen}\,nt\right)$; a1…a5 = 1.273, 0, 0.1415, 0, 0.05093; b1…b5 = −2, 0, −0.6667, 0, −0.4

f(t + π) = −f(t): media onda, a0 = 0 y sólo n impar; an = (2/π)∫(−t)cos nt dt de 0 a π = 2(1 − cos nπ)/(πn²), bn = (2/π)∫(−t)sen nt dt = 2 cos nπ/n.

??? example "Código del problema 17.29"

    === "Python"

        ```python title="problema_17_29.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_29.py"
        ```

    === "Octave"

        ```matlab title="problema_17_29.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_29.m"
        ```

</div>

<div class="problema" id="p17-30" markdown>

**17.30** — a) f par = $c_n = \dfrac1T\displaystyle\int_{-T/2}^{T/2} f\cos n\omega_0t\,dt = \dfrac2T\int_0^{T/2} f\cos n\omega_0t\,dt$; b) f impar = $c_n = -\dfrac{j}{T}\displaystyle\int_{-T/2}^{T/2} f\,\text{sen}\,n\omega_0t\,dt = -\dfrac{j2}{T}\int_0^{T/2} f\,\text{sen}\,n\omega_0t\,dt$

cn = (1/T)∫f(cos nω0t − j sen nω0t)dt sobre un período centrado; si f es par, f·sen es impar y su integral se anula, y f·cos es par (el doble de la mitad); si f es impar, al revés.

??? example "Código del problema 17.30"

    === "Python"

        ```python title="problema_17_30.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_30.py"
        ```

    === "Octave"

        ```matlab title="problema_17_30.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_30.m"
        ```

</div>

<div class="problema" id="p17-31" markdown>

**17.31** — a'n = an; b'n = bn; ω'0 = α·ω0

f(αt) = a0 + Σ[an cos(nω0αt) + bn sen(nω0αt)]: los coeficientes no cambian y la frecuencia fundamental se multiplica por α (el período se divide por α). *Nota: Vale para α > 0; con α < 0 la onda además se refleja y b′n = −bn.*

??? example "Código del problema 17.31"

    === "Python"

        ```python title="problema_17_31.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_31.py"
        ```

    === "Octave"

        ```matlab title="problema_17_31.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_31.m"
        ```

</div>

## Sección 17.4

<div class="problema" id="p17-32" markdown>

[![Figura 17.68 del libro](img/cap17/fig-17-68.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-68.png)

**17.32** — i(t) = $\dfrac13 + \displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(3nt - \tan^{-1}2n)}{3n^2\sqrt{1 + 4n^2}}$ A; I1, I2, I3 = 0.1491∠−63.43°, 0.02021∠−75.96°, 0.006089∠−80.54° A

Divisor de corriente armónica por armónica: I = Is·1/(1 + 2 + j2ω) con ω = 3n; en cd la bobina es un corto e i = 1/3 A.

??? example "Código del problema 17.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_32.cir"
        ```

    === "Python"

        ```python title="problema_17_32.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_32.py"
        ```

    === "Octave"

        ```matlab title="problema_17_32.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_32.m"
        ```

</div>

<div class="problema" id="p17-33" markdown>

[![Figura 17.69 del libro](img/cap17/fig-17-69.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-69.png)

**17.33** — vo(t) = $\displaystyle\sum_{n=1}^{\infty}\dfrac{8\cos(n\pi t - \theta_n)}{\sqrt{(10 - 5n^2\pi^2)^2 + 4n^2\pi^2}}$, $\theta_n = 180^\circ - \tan^{-1}\dfrac{2n\pi}{5n^2\pi^2 - 10}$ V; Vo1, Vo2, Vo3 = 0.2008∠−170.93°, 0.0426∠−176.16°, 0.01841∠−177.51° V

H = Zp/(10 + Zp) con Zp = j2ω/(1 − 0.5ω²): H(s) = 2s/(5s² + 2s + 10); en cd la bobina cortocircuita la salida y vo no tiene cd. *Nota: Se usa la serie tal como está impresa, con todos los n; la resonancia del paralelo (1.414 rad/s) queda por debajo de la fundamental (π rad/s).*

??? example "Código del problema 17.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_33.cir"
        ```

    === "Python"

        ```python title="problema_17_33.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_33.py"
        ```

    === "Octave"

        ```matlab title="problema_17_33.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_33.m"
        ```

</div>

<div class="problema" id="p17-34" markdown>

[![Figura 17.70 del libro](img/cap17/fig-17-70.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-70.png)

**17.34** — vo(t) = $\displaystyle\sum_{n=1}^{\infty}\dfrac{20}{n^2\sqrt{n^4 + 4}}\cos\left(nt + \dfrac{n\pi}{4} - \theta_n\right)$, $\theta_n = \tan^{-1}\dfrac{2n}{2 - n^2}$ (en el cuadrante de $2 - n^2 + j2n$) V; Vo1, Vo2, Vo3 = 8.944∠−18.43°, 1.118∠−26.57°, 0.241∠−4.40° V

Divisor de tensión: H = (1/(jωC))/(R + jωL + 1/(jωC)) = 2/(2 − ω² + j2ω), con ∣2 − n² + j2n∣ = sqrt(n⁴ + 4).

??? example "Código del problema 17.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_34.cir"
        ```

    === "Python"

        ```python title="problema_17_34.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_34.py"
        ```

    === "Octave"

        ```matlab title="problema_17_34.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_34.m"
        ```

</div>

<div class="problema" id="p17-35" markdown>

[![Figura 17.56 del libro](img/cap17/fig-17-56.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-56.png) [![Figura 17.71 del libro](img/cap17/fig-17-71.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-71.png)

**17.35** — vs(t) = $\dfrac43 + \displaystyle\sum_{n=1}^{\infty}\dfrac{2(-1)^n}{n\pi}\,\text{sen}\dfrac{n\pi}{3}\cos\dfrac{2n\pi t}{3}$ V; vo cd = 0.6667 V; Vo1, Vo2, Vo4 = 0.1144∠60.33°, 0.01561∠−151.68°, 0.001963∠13.81° V

f2 es par: cd 4/3 más un pulso de ancho 1 centrado en t = 1.5 (fila 2 de la tabla 17.3 corrida medio período). H(s) = Zp/(1 + s + Zp) con Zp = 1/(1 + s): H = 1/(s² + 2s + 2), H(0) = 1/2. *Nota: Las tres primeras armónicas no nulas son n = 1, 2 y 4 (ω = 2.094, 4.189 y 8.378 rad/s); la de n = 3 se anula porque sen π = 0.*

??? example "Código del problema 17.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_35.cir"
        ```

    === "Python"

        ```python title="problema_17_35.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_35.py"
        ```

    === "Octave"

        ```matlab title="problema_17_35.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_35.m"
        ```

</div>

<div class="problema" id="p17-36" markdown>

[![Figura 17.72 del libro](img/cap17/fig-17-72.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-72.png)

**17.36** — vs(t) = $5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}\,2n\pi t}{n}$ V; io(t) = $\displaystyle\sum_{n=1}^{\infty}\dfrac{20\cos(2n\pi t - \theta_n)}{\sqrt{(10 - 4n^2\pi^2)^2 + 100n^2\pi^2}}$, $\theta_n = \tan^{-1}\dfrac{10n\pi}{10 - 4n^2\pi^2}$ (segundo cuadrante) A; Io1, Io2, Io3 = 0.4642∠−133.18°, 0.1245∠−156.98°, 0.05588∠−164.73° A

Y = 1/(5 + jω + 10/(jω)) = jω/(10 − ω² + j5ω) con ω = 2nπ; el capacitor bloquea la cd. *Nota: El eje de la figura rotula 0, 1, 2 y «4» con marcas equidistantes: el «4» está donde va el 3, y se toma T = 1 s (cada diente dura 1 s).*

??? example "Código del problema 17.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_36.cir"
        ```

    === "Python"

        ```python title="problema_17_36.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_36.py"
        ```

    === "Octave"

        ```matlab title="problema_17_36.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_36.m"
        ```

</div>

<div class="problema" id="p17-37" markdown>

[![Figura 17.73 del libro](img/cap17/fig-17-73.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-73.png)

**17.37** — is(t) = $1 + \dfrac{8}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{\text{sen}\,n\pi t}{n}$ A; vo(t) = $\displaystyle\sum_{n\ \text{impar}}\dfrac{8}{\sqrt{1 + n^2\pi^2}}\cos(n\pi t - \tan^{-1}n\pi)$ V; Vo1, Vo3, Vo5 = 2.427∠−72.34°, 0.8441∠−83.94°, 0.5083∠−86.36° V

IL = Is·1/(3 + j3ω) y vo = j3ω·IL = Is·jω/(1 + jω); en cd la bobina es un corto y vo no tiene cd.

??? example "Código del problema 17.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_37.cir"
        ```

    === "Python"

        ```python title="problema_17_37.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_37.py"
        ```

    === "Octave"

        ```matlab title="problema_17_37.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_37.m"
        ```

</div>

<div class="problema" id="p17-38" markdown>

[![Figura 17.74 del libro](img/cap17/fig-17-74.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-74.png)

**17.38** — vo(t) = $\displaystyle\sum_{n\ \text{impar}}\dfrac{2}{\sqrt{1 + n^2\pi^2}}\cos(n\pi t - \tan^{-1}n\pi)$ V; Vo1, Vo3, Vo5 = 0.6066∠−72.34°, 0.211∠−83.94°, 0.1271∠−86.36° V

vs = 1/2 + Σ 2/(nπ) sen nπt (n impar); H = jω/(1 + jω), que anula la cd.

??? example "Código del problema 17.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_38.cir"
        ```

    === "Python"

        ```python title="problema_17_38.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_38.py"
        ```

    === "Octave"

        ```matlab title="problema_17_38.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_38.m"
        ```

</div>

<div class="problema" id="p17-39" markdown>

[![Figura 17.75 del libro](img/cap17/fig-17-75.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-75.png)

**17.39** — vs(t) = $5 + \dfrac{10}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{\text{sen}\,n\pi t}{n}$ V; io(t) = $\dfrac{1}{12} + \displaystyle\sum_{n\ \text{impar}}\dfrac{10\,\text{sen}(n\pi t - \theta_n)}{n\pi\sqrt{(60 - 0.1n^2\pi^2)^2 + (40.1n\pi)^2}}$, $\theta_n = \tan^{-1}\dfrac{40.1n\pi}{60 - 0.1n^2\pi^2}$ A; Io1, Io3, Io5 = 0.02288∠−154.90°, 0.002782∠−172.30°, 0.001009∠−176.79° A

Nodal en el nodo del capacitor: Io/Vs = 1/[(40 + jωL)(1 + 20jωC) + 20] = 1/(60 − 0.1ω² + j40.1ω); en cd, io = 5/(20 + 40).

??? example "Código del problema 17.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_39.cir"
        ```

    === "Python"

        ```python title="problema_17_39.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_39.py"
        ```

    === "Octave"

        ```matlab title="problema_17_39.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_39.m"
        ```

</div>

<div class="problema" id="p17-40" markdown>

[![Figura 17.76 del libro](img/cap17/fig-17-76.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-76.png)

**17.40** — vs(t) = $\dfrac12 + \displaystyle\sum_{n=1}^{\infty}\left[\dfrac{2(1 - (-1)^n)}{n^2\pi^2}\cos n\pi t + \dfrac{2}{n\pi}\,\text{sen}\,n\pi t\right]$ V; vo(t) = $0.75 + \displaystyle\sum_{n=1}^{\infty}\dfrac{12}{\sqrt{64 + n^2\pi^2}}\left[a_n\cos(n\pi t - \theta_n) + b_n\,\text{sen}(n\pi t - \theta_n)\right]$, $\theta_n = \tan^{-1}\dfrac{n\pi}{8}$ V; Vo1, Vo2, Vo3 = 1.054∠−78.96°, 0.3755∠−128.15°, 0.2106∠−127.69° V

LCK en el nodo del capacitor: vs − vx = 0.25 s·vx + vo/3, con vo = vx + 2vx = 3vx; H(s) = 12/(s + 8), H(0) = 1.5. an y bn son los de vs.

??? example "Código del problema 17.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_40.cir"
        ```

    === "Python"

        ```python title="problema_17_40.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_40.py"
        ```

    === "Octave"

        ```matlab title="problema_17_40.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_40.m"
        ```

</div>

<div class="problema" id="p17-41" markdown>

[![Figura 17.77 del libro](img/cap17/fig-17-77.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-77.png)

**17.41** — vent(t) = $\dfrac{2}{\pi} - \dfrac{4}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos 2nt}{4n^2 - 1}$ V; vo(t) = $\dfrac{2}{\pi} - \dfrac{40}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2nt - \theta_n)}{(4n^2 - 1)\sqrt{(10 - 8n^2)^2 + 16n^2}}$, $\theta_n = \tan^{-1}\dfrac{4n}{10 - 8n^2}$ (segundo cuadrante si $n \geq 2$) V; vo cd = 0.6366 V; Vo1, Vo2, Vo3 = 0.949∠116.57°, 0.03626∠19.98°, 0.005761∠10.95° V

Rectificada de onda completa de la tabla 17.3 (A = 1, T = π, ω0 = 2); H = Zp/(j2ω + Zp) con Zp = 10/(1 + jω): H(s) = 5/(s² + s + 5), que deja pasar la cd entera.

??? example "Código del problema 17.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_41.cir"
        ```

    === "Python"

        ```python title="problema_17_41.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_41.py"
        ```

    === "Octave"

        ```matlab title="problema_17_41.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_41.m"
        ```

</div>

<div class="problema" id="p17-42" markdown>

[![Figura 17.78 del libro](img/cap17/fig-17-78.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-78.png)

**17.42** — vo(t) = $\dfrac{10^5}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{\cos n\pi t}{n^2}$ V; Vo1, Vo3, Vo5 = $1.013\times 10^{4}$, 1126, 405.3 V; vo pico = $1.25\times 10^{4}$ V

Amplificador ideal: vo = −(1/RC)∫vs dt, H = −1/(jωRC) con RC = 0.4 ms; cada término (40/(nπ)) sen nπt da (40/(nπ))(2500/(nπ)) cos nπt. Es una triangular de ±12.5 kV. *Nota: La figura lleva la entrada y el capacitor al borne no inversor y el inversor a tierra; con las reglas del amplificador ideal (v+ = v−, sin corriente de entrada) el resultado es el mismo, pero así conectado el circuito sería inestable: se entiende que es el integrador inversor. La cd de vo queda indeterminada en un integrador ideal; se toma nula.*

??? example "Código del problema 17.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_42.cir"
        ```

    === "Python"

        ```python title="problema_17_42.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_42.py"
        ```

    === "Octave"

        ```matlab title="problema_17_42.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_42.m"
        ```

</div>

## Sección 17.5

<div class="problema" id="p17-43" markdown>

**17.43** — V1 (60π rad/s) = 22.36∠18.43° V; a) Vrms = 33.91 V; b) Irms = 6.782 A; c) P = 224.2 W

Los dos cosenos de v tienen la misma frecuencia y se suman como fasores: V1 = 20∠45° + 10∠−45°. Vrms² = V0² + ∣V1∣²/2; P = V0·I0 + (1/2)Re(V1·I1∗); la armónica de 120π rad/s de i no tiene tensión de su frecuencia y no aporta potencia. *Nota: Como 45° y −45° difieren en 90°, ∣V1∣² = 20² + 10² y Vrms resulta igual que si fueran armónicas distintas; la potencia, en cambio, necesita la suma fasorial.*

??? example "Código del problema 17.43"

    === "Python"

        ```python title="problema_17_43.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_43.py"
        ```

    === "Octave"

        ```matlab title="problema_17_43.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_43.m"
        ```

</div>

<div class="problema" id="p17-44" markdown>

**17.44** — a) P = 30.72 W; b) P1, P2, P3 = 27.19, 3.536, 0 W

P = Σ (1/2)Vn·In·cos(θn − φn) por armónica: 25° − 0° en la fundamental y 35° − (−10°) en la segunda; la tercera no tiene corriente. El espectro de potencia es la lista de Pn en ω = 1, 2, 3 rad/s.

??? example "Código del problema 17.44"

    === "Python"

        ```python title="problema_17_44.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_44.py"
        ```

    === "Octave"

        ```matlab title="problema_17_44.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_44.m"
        ```

</div>

<div class="problema" id="p17-45" markdown>

**17.45** — I1, I2, I3 = 3.987∠66.50°, 3.81∠40.36°, 2.435∠13.13° A; Ief = 4.263 A; P = 181.7 W

Superposición de las tres armónicas: In = Vn/[R + j(nωL − 1/(nωC))]; Ief = sqrt(Σ ∣In∣²/2) y P = R·Ief² (sólo la resistencia absorbe potencia).

??? example "Código del problema 17.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_45.cir"
        ```

    === "Python"

        ```python title="problema_17_45.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_45.py"
        ```

    === "Octave"

        ```matlab title="problema_17_45.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_45.m"
        ```

</div>

<div class="problema" id="p17-46" markdown>

**17.46** — a) 5 cos 3t − 2 cos(3t − π/3) = 4.359 cos(3t + 23.41°); b) 8 sen(πt + π/4) + 10 cos(πt − π/8) = 17.66 cos(πt − 32.48°)

Suma fasorial con referencia coseno: sen x = cos(x − 90°), así que 8 sen(πt + 45°) es 8∠−45°. Las gráficas en 0 < t < 5 s son esas senoides (períodos 2π/3 y 2 s). *Nota: Las gráficas se generan con NumPy; la prueba compara la suma original con la senoide equivalente en todo el intervalo.*

??? example "Código del problema 17.46"

    === "Python"

        ```python title="problema_17_46.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_46.py"
        ```

    === "Octave"

        ```matlab title="problema_17_46.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_46.m"
        ```

</div>

<div class="problema" id="p17-47" markdown>

[![Figura 17.79 del libro](img/cap17/fig-17-79.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-79.png)

**17.47** — P total = $2\times 10^{4}$ W; P cd = 2000 W; fracción de cd = 10 %

Irms² = (4² + 2²)/2 = 10 A² por integración directa; la cd es (4 − 2)/2 = 1 A. El porcentaje no depende de R. *Nota: La figura no da unidades; se toma i en amperes.*

??? example "Código del problema 17.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_47.cir"
        ```

    === "Python"

        ```python title="problema_17_47.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_47.py"
        ```

    === "Octave"

        ```matlab title="problema_17_47.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_47.m"
        ```

</div>

<div class="problema" id="p17-48" markdown>

[![Figura 17.80 del libro](img/cap17/fig-17-80.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-80.png)

**17.48** — a) v(t) = 40 + 14.31 cos(10t − 18.43°) + 5.821 cos(20t − 135.96°) V; V0, V1, V2 = 40, 14.31∠−18.43°, 5.821∠−135.96° V; b) P = 0.8597 W

Z = R/(1 + jωRC) por armónica, con RC = 0.2 s: en cd sólo la resistencia; P = Vrms²/R con Vrms² = V0² + Σ ∣Vn∣²/2.

??? example "Código del problema 17.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_48.cir"
        ```

    === "Python"

        ```python title="problema_17_48.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_48.py"
        ```

    === "Octave"

        ```matlab title="problema_17_48.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_48.m"
        ```

</div>

<div class="problema" id="p17-49" markdown>

**17.49** — a) Zrms = 1.581; b) Zrms con cd y n = 1, 3, 5, 7, 9 = 1.552; c) error = −1.835 %

a) integración directa: z² vale 1 y 4 durante medio período cada uno. b) Parseval: Zrms² = a0² + Σ bn²/2 con bn = 6/(nπ). *Nota: Se toman como «cinco términos armónicos» las cinco primeras armónicas no nulas; con los órdenes 1 a 5 (sólo 1, 3 y 5 son no nulos) resulta Zrms = 1.5328 y un error de −3.06 %.*

??? example "Código del problema 17.49"

    === "Python"

        ```python title="problema_17_49.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_49.py"
        ```

    === "Octave"

        ```matlab title="problema_17_49.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_49.m"
        ```

</div>

## Sección 17.6

<div class="problema" id="p17-50" markdown>

**17.50** — cn = $\dfrac{j(-1)^n}{n\pi}$, $n \neq 0$; $c_0 = 0$; f(t) = $\displaystyle\sum_{n \neq 0}\dfrac{j(-1)^n}{n\pi}e^{jn\pi t}$; c0 = 0; c1…c3 = 0.3183∠−90.00°, 0.1592∠90.00°, 0.1061∠−90.00°

cn = (1/2)∫t e^(−jnπt) dt de −1 a 1, por partes; los términos con sen nπ se anulan. Es −j·bn/2 con los bn del problema 17.23 (función impar: cn imaginario puro).

??? example "Código del problema 17.50"

    === "Python"

        ```python title="problema_17_50.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_50.py"
        ```

    === "Octave"

        ```matlab title="problema_17_50.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_50.m"
        ```

</div>

<div class="problema" id="p17-51" markdown>

**17.51** — cn (T general) = $T^2\left(\dfrac{1}{2\pi^2n^2} + \dfrac{j}{2\pi n}\right)$, $c_0 = \dfrac{T^2}{3}$; cn (T = 2) = $\dfrac{2}{\pi^2n^2} + j\dfrac{2}{\pi n}$, $c_0 = \dfrac43$; c0 = 1.333; c1…c3 = 0.6681∠72.34°, 0.3223∠80.96°, 0.2134∠83.94°; f(t) (T = 2) = $\dfrac43 + \displaystyle\sum_{n \neq 0}\left(\dfrac{2}{\pi^2n^2} + j\dfrac{2}{\pi n}\right)e^{jn\pi t}$

∫t²e^(−jωt)dt = e^(−jωt)(jt²/ω + 2t/ω² − 2j/ω³); entre 0 y T, con e^(−jωT) = 1 para ω = nω0, quedan jT²/ω + 2T/ω².

??? example "Código del problema 17.51"

    === "Python"

        ```python title="problema_17_51.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_51.py"
        ```

    === "Octave"

        ```matlab title="problema_17_51.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_51.m"
        ```

</div>

<div class="problema" id="p17-52" markdown>

**17.52** — cn = $\dfrac{(-1)^n\,\text{senh}\,\pi}{\pi(1 - jn)} = \dfrac{(-1)^n(1 + jn)\,\text{senh}\,\pi}{\pi(1 + n^2)}$; c0 = 3.676; c1…c3 = 2.599∠−135.00°, 1.644∠63.43°, 1.162∠−108.43°; f(t) = $\dfrac{\text{senh}\,\pi}{\pi}\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{(-1)^n}{1 - jn}e^{jnt}$

cn = (1/2π)∫e^((1 − jn)t)dt de −π a π = [e^((1−jn)π) − e^(−(1−jn)π)]/(2π(1 − jn)), con e^(∓jnπ) = (−1)^n.

??? example "Código del problema 17.52"

    === "Python"

        ```python title="problema_17_52.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_52.py"
        ```

    === "Octave"

        ```matlab title="problema_17_52.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_52.m"
        ```

</div>

<div class="problema" id="p17-53" markdown>

**17.53** — cn = $\dfrac{1 - e^{-1}}{1 + j2n\pi}$; c0 = 0.6321; c1…c3 = 0.09935∠−80.96°, 0.05014∠−85.45°, 0.03349∠−86.96°; f(t) = $\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{0.6321}{1 + j2n\pi}e^{j2n\pi t}$

cn = ∫e^(−(1 + j2nπ)t)dt de 0 a 1 = (1 − e^(−1)e^(−j2nπ))/(1 + j2nπ), con e^(−j2nπ) = 1.

??? example "Código del problema 17.53"

    === "Python"

        ```python title="problema_17_53.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_53.py"
        ```

    === "Octave"

        ```matlab title="problema_17_53.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_53.m"
        ```

</div>

<div class="problema" id="p17-54" markdown>

[![Figura 17.81 del libro](img/cap17/fig-17-81.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-81.png)

**17.54** — cn = $\dfrac{3 - e^{-jn\pi/2} - 2(-1)^n}{j2n\pi}$, $c_0 = \dfrac14$; c0 = 0.25; c1…c4 = 0.8115∠−78.69°, 0.1592∠−90.00°, 0.2705∠−101.31°, 0; f(t) = $\displaystyle\sum_{n=-\infty}^{\infty} c_n e^{jn\pi t/2}$

ω0 = π/2; cn = (1/4)Σ altura·(e^(−jω·t0) − e^(−jω·t1))/(jω) por tramos, con z = e^(−jnπ/2): 2(1 − z) + (z − z²) − (z² − 1) = 3 − z − 2z². Las armónicas múltiplos de 4 se anulan.

??? example "Código del problema 17.54"

    === "Python"

        ```python title="problema_17_54.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_54.py"
        ```

    === "Octave"

        ```matlab title="problema_17_54.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_54.m"
        ```

</div>

<div class="problema" id="p17-55" markdown>

[![Figura 17.82 del libro](img/cap17/fig-17-82.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-82.png)

**17.55** — cn = $\dfrac{1 + (-1)^n}{2\pi(1 - n^2)}$, $n \neq \pm 1$; $c_{\pm 1} = \mp\dfrac{j}{4}$; c0 = 0.3183; c1…c4 = 0.25∠−90.00°, −0.1061, 0, −0.02122; i(t) = $\dfrac{1}{\pi} - \dfrac{j}{4}\left(e^{jt} - e^{-jt}\right) + \displaystyle\sum_{n\ \text{par} \neq 0}\dfrac{e^{jnt}}{\pi(1 - n^2)}$

cn = (1/2π)∫sen t·e^(−jnt)dt de 0 a π = (1 + e^(−jnπ))/(2π(1 − n²)) para n ≠ ±1; para n = 1, (1/2π)∫sen t(cos t − j sen t)dt = −j/4. Las impares mayores que 1 se anulan.

??? example "Código del problema 17.55"

    === "Python"

        ```python title="problema_17_55.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_55.py"
        ```

    === "Octave"

        ```matlab title="problema_17_55.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_55.m"
        ```

</div>

<div class="problema" id="p17-56" markdown>

**17.56** — cn = $\dfrac{1 - jn}{2(n^2 + 1)} = \dfrac{1}{2(1 + jn)}$, $c_0 = 10$; f(t) = $10 + \displaystyle\sum_{n \neq 0}\dfrac{1}{2(1 + jn)}e^{jn\pi t}$; c0 = 10; c1…c3 = 0.3536∠−45.00°, 0.2236∠−63.43°, 0.1581∠−71.57°

cn = (an − j·bn)/2 y c(−n) = conj(cn); la misma fórmula vale para n negativo.

??? example "Código del problema 17.56"

    === "Python"

        ```python title="problema_17_56.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_56.py"
        ```

    === "Octave"

        ```matlab title="problema_17_56.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_56.m"
        ```

</div>

<div class="problema" id="p17-57" markdown>

**17.57** — cn = $\dfrac{3}{\lvert n\rvert^3 - 2}$, $n \neq 0$; $c_0 = a_0 = -3$; f(t) = $-3 + \displaystyle\sum_{n \neq 0}\dfrac{3}{\lvert n\rvert^3 - 2}e^{j50nt}$; c0 = −3; c1…c3 = −3, 0.5, 0.12

Con bn = 0, cn = c(−n) = an/2; la cd es el término n = 0 de la fórmula, a0 = 6/(0 − 2). *Nota: Se toma a0 = −3 tal como resulta de la fórmula con n = 0 (el enunciado la extiende a n = 0).*

??? example "Código del problema 17.57"

    === "Python"

        ```python title="problema_17_57.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_57.py"
        ```

    === "Octave"

        ```matlab title="problema_17_57.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_57.m"
        ```

</div>

<div class="problema" id="p17-58" markdown>

**17.58** — cn = $\dfrac{(-1)^n - 1}{2\pi n^2} - j\dfrac{(-1)^n}{2n}$, $n \neq 0$; $c_0 = \dfrac{\pi}{4}$; f(t) = $\dfrac{\pi}{4} + \displaystyle\sum_{n \neq 0}\left[\dfrac{(-1)^n - 1}{2\pi n^2} - j\dfrac{(-1)^n}{2n}\right]e^{jnt}$; c0 = 0.7854; c1…c3 = 0.5927∠122.48°, 0.25∠−90.00°, 0.1704∠101.98°

cn = (an − j·bn)/2; al cambiar n por −n el término en j cambia de signo, como pide c(−n) = conj(cn), así que la fórmula vale para todo n ≠ 0. *Nota: Son los coeficientes de f = −t en −π < t < 0 y 0 en 0 < t < π, como comprueba la prueba.*

??? example "Código del problema 17.58"

    === "Python"

        ```python title="problema_17_58.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_58.py"
        ```

    === "Octave"

        ```matlab title="problema_17_58.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_58.m"
        ```

</div>

<div class="problema" id="p17-59" markdown>

[![Figura 17.83 del libro](img/cap17/fig-17-83.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-83.png)

**17.59** — h(t) = $\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{4j\,e^{-j(2n+1)\pi t}}{(2n+1)\pi}$; ck (k impar) = $-\dfrac{4j}{k\pi}$; c1, c3 = 1.273∠−90.00°, 0.4244∠−90.00°

h(t) = 4f(πt) − 2: el escalamiento cambia e^(−j(2n+1)t) por e^(−j(2n+1)πt), el factor 4 multiplica los coeficientes y el −2 anula la cd 4·(1/2). *Nota: La serie impresa de f, 1/2 − Σ j e^(−j(2n+1)t)/((2n+1)π), es la de f desplazada medio período (1 en π < t < 2π); la de la figura lleva +, porque c(−1) = (1/2π)∫e^(jt)dt de 0 a π = j/π. Con el signo impreso la serie de h resultaría con el signo cambiado.*

??? example "Código del problema 17.59"

    === "Python"

        ```python title="problema_17_59.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_59.py"
        ```

    === "Octave"

        ```matlab title="problema_17_59.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_59.m"
        ```

</div>

<div class="problema" id="p17-60" markdown>

[![Figura 17.62 del libro](img/cap17/fig-17-62.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-62.png)

**17.60** — cn = $-j\dfrac{1 - 2(-1)^n}{n\pi}$, $n \neq 0$; $c_0 = 0$; c0 = 0; c1…c4 = 0.9549∠−90.00°, 0.1592∠90.00°, 0.3183∠−90.00°, 0.07958∠90.00°

Función impar: cn = −j·bn/2 con bn = 2(1 − 2(−1)^n)/(nπ) del problema 17.24; la fórmula vale también para n negativo.

??? example "Código del problema 17.60"

    === "Python"

        ```python title="problema_17_60.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_60.py"
        ```

    === "Octave"

        ```matlab title="problema_17_60.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_60.m"
        ```

</div>

<div class="problema" id="p17-61" markdown>

[![Figura 17.84 del libro](img/cap17/fig-17-84.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-84.png)

**17.61** — a) f(t) = 6 + 4 cos(t − 50°) + 2 cos(2t − 35°) + cos(3t − 25°) + 0.5 cos(4t − 20°); a1…a4 = 2.571, 1.638, 0.9063, 0.4698; b1…b4 = 3.064, 1.147, 0.4226, 0.171; b) Frms = 6.828

Forma de amplitud y fase (17.10) leída de las gráficas; an = An cos φn y bn = −An sen φn. Frms = sqrt(A0² + Σ An²/2).

??? example "Código del problema 17.61"

    === "Python"

        ```python title="problema_17_61.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_61.py"
        ```

    === "Octave"

        ```matlab title="problema_17_61.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_61.m"
        ```

</div>

<div class="problema" id="p17-62" markdown>

[![Figura 17.85 del libro](img/cap17/fig-17-85.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-85.png)

**17.62** — a) v(t) = 12 + 10 cos(2ω0t + 90°) + 8 cos(4ω0t − 90°) + 5 cos(6ω0t + 90°) + 3 cos(8ω0t − 90°); a) en senos = 12 − 10 sen 2ω0t + 8 sen 4ω0t − 5 sen 6ω0t + 3 sen 8ω0t; b) = ni par ni impar: la parte alterna es impar, pero la cd de 12 rompe la simetría

v = A0 + Σ An cos(nω0t + φn) (17.10), con cos(x ± 90°) = ∓sen x.

??? example "Código del problema 17.62"

    === "Python"

        ```python title="problema_17_62.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_62.py"
        ```

    === "Octave"

        ```matlab title="problema_17_62.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_62.m"
        ```

</div>

<div class="problema" id="p17-63" markdown>

[![Figura 17.56 del libro](img/cap17/fig-17-56.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-56.png)

**17.63** — A0 = 1.333; A1…A4 = 0.5513, 0.2757, 0, 0.1378; φ1…φ4 = 180, 0, 0, 180°

De la serie de 17.35: an = 2(−1)^n sen(nπ/3)/(nπ), bn = 0, ω0 = 2π/3; An = ∣an∣ y la fase es 0° o 180° según el signo de an. *Nota: Los cinco primeros términos son n = 0…4 (en ω = 0, 2.094, 4.189, 6.283 y 8.378 rad/s); el de n = 3 es nulo y su fase no está definida (se pone 0°).*

??? example "Código del problema 17.63"

    === "Python"

        ```python title="problema_17_63.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_63.py"
        ```

    === "Octave"

        ```matlab title="problema_17_63.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_63.m"
        ```

</div>

<div class="problema" id="p17-64" markdown>

**17.64** — ω = 0, 6.283, 12.57, 18.85 rad/s; An = 3.183, 1.592, 2.122, 0.4244; φn = 0, 0, 0, 180°

Se distribuye 10/π en cada término; el signo menos del término en 6πt se traslada a la fase, 180°. ω0 = 2π rad/s. *Nota: Se usa la serie tal como está impresa; los puntos suspensivos no dan términos de orden mayor que 3.*

??? example "Código del problema 17.64"

    === "Python"

        ```python title="problema_17_64.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_64.py"
        ```

    === "Octave"

        ```matlab title="problema_17_64.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_64.m"
        ```

</div>

<div class="problema" id="p17-65" markdown>

**17.65** — An (n = 1, 3, 5, 7, 9) = 2.24, 0.3899, 0.2075, 0.1425, 0.109; φn (n = 1, 3, 5, 7, 9) = 25.23, 54.73, 67, 73.14, 76.73°; An = $\sqrt{\dfrac{400}{n^4\pi^4} + \dfrac{9}{n^2\pi^2}}$; φn = $\tan^{-1}\dfrac{3n\pi}{20}$

An∠φn = an − j·bn = 20/(n²π²) + j3/(nπ), en ω = 2n rad/s (n = 1, 3, 5, 7, 9; las pares no existen).

??? example "Código del problema 17.65"

    === "Python"

        ```python title="problema_17_65.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_65.py"
        ```

    === "Octave"

        ```matlab title="problema_17_65.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_65.m"
        ```

</div>

## Sección 17.7

<div class="problema" id="p17-66" markdown>

[![Figura 17.48 del libro](img/cap17/fig-17-48.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-48.png)

**17.66** — f0 = 0.5 Hz; cd = 5; A1…A5 = 3.183, 1.592, 1.061, 0.7958, 0.6366; ψ1…ψ5 = 0, 0, 0, 0, 0°

Fuente PWL periódica sobre 1 Ω; serie exacta 5 + Σ 10/(nπ) sen nπt (problema 17.4): An = 10/(nπ), ψn = 0°. *Nota: Resultados en la forma de .four: An sen(nω0t + ψn), con ψn = φn + 90°; la prueba los mide con ngspice en un .tran de varios períodos, integrando v·cos y v·sen en el último período con líneas .meas. Si se usa .four, conviene .options fourgridsize=20000: con la grilla de 200 puntos por omisión, las fases atrasan unos 0.9°·n.*

??? example "Código del problema 17.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_66.cir"
        ```

    === "Python"

        ```python title="problema_17_66.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_66.py"
        ```

    === "Octave"

        ```matlab title="problema_17_66.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_66.m"
        ```

</div>

<div class="problema" id="p17-67" markdown>

[![Figura 17.58 del libro](img/cap17/fig-17-58.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-58.png)

**17.67** — f0 = 0.1667 Hz; cd = 2; A1…A6 = 2.432, 0, 0.5404, 0, 0.09727, 0; ψ1…ψ6 = −90, 0, 90, 0, −90, 0°

Fuente PWL periódica sobre 1 Ω; serie exacta del problema 17.20 (sólo cosenos, ψn = ±90°; las armónicas pares son nulas). *Nota: Resultados en la forma de .four: An sen(nω0t + ψn), con ψn = φn + 90°; la prueba los mide con ngspice en un .tran de varios períodos, integrando v·cos y v·sen en el último período con líneas .meas. Si se usa .four, conviene .options fourgridsize=20000: con la grilla de 200 puntos por omisión, las fases atrasan unos 0.9°·n.*

??? example "Código del problema 17.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_67.cir"
        ```

    === "Python"

        ```python title="problema_17_67.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_67.py"
        ```

    === "Octave"

        ```matlab title="problema_17_67.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_67.m"
        ```

</div>

<div class="problema" id="p17-68" markdown>

**17.68** — f0 = 0.3333 Hz; cd = 1; A1…A6 = 1.654, 0.827, 0, 0.4135, 0.3308, 0; ψ1…ψ6 = −30, 30, 0, −30, 30, 0°

Fuente PWL periódica sobre 1 Ω; serie exacta del problema 17.7 (las armónicas múltiplos de 3 son nulas). *Nota: Resultados en la forma de .four: An sen(nω0t + ψn), con ψn = φn + 90°; la prueba los mide con ngspice en un .tran de varios períodos, integrando v·cos y v·sen en el último período con líneas .meas. Si se usa .four, conviene .options fourgridsize=20000: con la grilla de 200 puntos por omisión, las fases atrasan unos 0.9°·n.*

??? example "Código del problema 17.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_68.cir"
        ```

    === "Python"

        ```python title="problema_17_68.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_68.py"
        ```

    === "Octave"

        ```matlab title="problema_17_68.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_68.m"
        ```

</div>

<div class="problema" id="p17-69" markdown>

[![Figura 17.55 del libro](img/cap17/fig-17-55.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-55.png)

**17.69** — f0 = 0.5 Hz; cd = 0.5; A1…A5 = 0.4053, 0, 0.04503, 0, 0.01621; ψ1…ψ5 = −90, 0, −90, 0, −90°

Fuente PWL periódica sobre 1 Ω; serie exacta 1/2 − (4/π²)Σ cos nπt/n² (n impar): ψn = −90°. *Nota: Resultados en la forma de .four: An sen(nω0t + ψn), con ψn = φn + 90°; la prueba los mide con ngspice en un .tran de varios períodos, integrando v·cos y v·sen en el último período con líneas .meas. Si se usa .four, conviene .options fourgridsize=20000: con la grilla de 200 puntos por omisión, las fases atrasan unos 0.9°·n.*

??? example "Código del problema 17.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_69.cir"
        ```

    === "Python"

        ```python title="problema_17_69.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_69.py"
        ```

    === "Octave"

        ```matlab title="problema_17_69.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_69.m"
        ```

</div>

<div class="problema" id="p17-70" markdown>

[![Figura 17.76 del libro](img/cap17/fig-17-76.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-76.png)

**17.70** — cd = 0.75; A1…A5 = 1.054, 0.3755, 0.2106, 0.1282, 0.08737; ψ1…ψ5 = 11.04, −38.15, −37.69, −57.52, −55.75°

Fuente PWL de la rampa y una fuente E para 2vx; .tran de 20 s (la constante de tiempo es 1/8 s) y Fourier del último período de vo. Coincide con 17.40. *Nota: Resultados en la forma de .four: An sen(nω0t + ψn), con ψn = φn + 90°; la prueba los mide con ngspice en un .tran de varios períodos, integrando v·cos y v·sen en el último período con líneas .meas. Si se usa .four, conviene .options fourgridsize=20000: con la grilla de 200 puntos por omisión, las fases atrasan unos 0.9°·n.*

??? example "Código del problema 17.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_70.cir"
        ```

    === "Python"

        ```python title="problema_17_70.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_70.py"
        ```

    === "Octave"

        ```matlab title="problema_17_70.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_70.m"
        ```

</div>

<div class="problema" id="p17-71" markdown>

**17.71** — cd = 0.08333; A1…A5 = 0.02288, 0, 0.002782, 0, 0.001009; ψ1…ψ5 = −64.9, 0, −82.3, 0, −86.79°

Fuente PULSE de 2.5 a 7.5 V; .tran largo frente a la constante de tiempo más lenta (0.67 s) y Fourier del último período de io. Coincide con 17.39. *Nota: Resultados en la forma de .four: An sen(nω0t + ψn), con ψn = φn + 90°; la prueba los mide con ngspice en un .tran de varios períodos, integrando v·cos y v·sen en el último período con líneas .meas. Si se usa .four, conviene .options fourgridsize=20000: con la grilla de 200 puntos por omisión, las fases atrasan unos 0.9°·n.*

??? example "Código del problema 17.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_71.cir"
        ```

    === "Python"

        ```python title="problema_17_71.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_71.py"
        ```

    === "Octave"

        ```matlab title="problema_17_71.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_71.m"
        ```

</div>

## Sección 17.8

<div class="problema" id="p17-72" markdown>

[![Figura 17.86 del libro](img/cap17/fig-17-86.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-86.png)

**17.72** — f(t) = $\dfrac{20}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1 - \cos(2n\pi/5)}{n}\,\text{sen}\dfrac{2n\pi t}{5}$; b1…b5 = 4.399, 5.758, 3.839, 1.1, 0

Impar (a0 = an = 0), ω0 = 2π/5; bn = (4/T)∫10 sen nω0t dt de 0 a 1 = 8(1 − cos nω0)/(nω0).

??? example "Código del problema 17.72"

    === "Python"

        ```python title="problema_17_72.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_72.py"
        ```

    === "Octave"

        ```matlab title="problema_17_72.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_72.m"
        ```

</div>

<div class="problema" id="p17-73" markdown>

**17.73** — P = 0.3 W

Las tres frecuencias son distintas (todas múltiplos de 4 kHz): P = Σ Vn²/(2R). *Nota: Se toman las lecturas como amplitudes de pico; si fueran valores eficaces, P = 0.6 W.*

??? example "Código del problema 17.73"

    === "Python"

        ```python title="problema_17_73.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_73.py"
        ```

    === "Octave"

        ```matlab title="problema_17_73.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_73.m"
        ```

</div>

<div class="problema" id="p17-74" markdown>

**17.74** — a) i(t) = 4 + 10 cos(100πt − 36.87°) + 5 cos(200πt + 143.13°) A; b) P = 157 W

An∠φn = an − j·bn: 8 − j6 = 10∠−36.87° y −4 + j3 = 5∠143.13°; P = R·Irms² con Irms² = 16 + (100 + 25)/2.

??? example "Código del problema 17.74"

    === "Python"

        ```python title="problema_17_74.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_74.py"
        ```

    === "Octave"

        ```matlab title="problema_17_74.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_74.m"
        ```

</div>

<div class="problema" id="p17-75" markdown>

**17.75** — cd = 0.1 V; A1 entrada = 0.1967 V; C = 78.27 µF

Tabla 17.3 (fila 2): cd = Aτ/T y A1 = (2A/π)sen(πτ/T); el RC no altera la cd y divide la fundamental por sqrt(1 + (ω0RC)²); se pide Aτ/T = 50·A1/sqrt(1 + (ω0RC)²), con ω0 = 2π/T. *Nota: Es el valor mínimo: cualquier C mayor da una relación mayor que 50. Hay otros diseños válidos (por ejemplo, el valor comercial de 82 µF).*

??? example "Código del problema 17.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_75.cir"
        ```

    === "Python"

        ```python title="problema_17_75.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_75.py"
        ```

    === "Octave"

        ```matlab title="problema_17_75.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_75.m"
        ```

</div>

<div class="problema" id="p17-76" markdown>

[![Figura 17.87 del libro](img/cap17/fig-17-87.png){ align=right width="160" loading="lazy" }](img/cap17/fig-17-87.png)

**17.76** — Rp = 10∥R = 3.024 Ω; R mínima = 4.336 Ω

vs = 5 + Σ 20/(nπ) sen nπt (n impar), H = Rp/(Rp + jω). Potencia de la señal, ⟨v²⟩: la de vs es 50 V²; la de vo, 25 + Σ (200/(n²π²))·Rp²/(Rp² + n²π²) = 50 − 50 tanh(Rp/2)/Rp, con Σ 1/(n²π² + a²) = tanh(a/2)/(4a) para n impar. Se pide ≥ 35 V². *Nota: La potencia de la señal se toma como el valor medio de v² (sobre 1 Ω). El enunciado llama pasaaltas al filtro, pero una bobina en serie con resistencias en paralelo es un pasabajas: deja pasar la cd entera (la mitad de la potencia de vs). Cualquier R mayor que la mínima cumple.*

??? example "Código del problema 17.76"

    === "Python"

        ```python title="problema_17_76.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_76.py"
        ```

    === "Octave"

        ```matlab title="problema_17_76.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_76.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p17-77" markdown>

**17.77** — a) T = 3.142 s; b) Vprom = −2 V; c) Vef = 11.02 V

ω0 = mcd(4, 6, 8) = 2 rad/s, T = 2π/ω0; el promedio es la cd; Vef² = a0² + Σ(an² + bn²)/2.

??? example "Código del problema 17.77"

    === "Python"

        ```python title="problema_17_77.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_77.py"
        ```

    === "Octave"

        ```matlab title="problema_17_77.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_77.m"
        ```

</div>

<div class="problema" id="p17-78" markdown>

**17.78** — a) P = 420 W; b) Vcd = 10.25 V

Con valores eficaces, P = Σ Vn²/R; la cd agrega Vcd²/R = 0.05·P.

??? example "Código del problema 17.78"

    === "Python"

        ```python title="problema_17_78.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_78.py"
        ```

    === "Octave"

        ```matlab title="problema_17_78.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_78.m"
        ```

</div>

<div class="problema" id="p17-79" markdown>

**17.79** — a0 = 0; a1…a10 = 0, 0, 0, 0, 0, 0, 0, 0, 0, 0; b1…b10 = 12.73, 0, 4.244, 0, 2.546, 0, 1.819, 0, 1.415, 0; fórmula = $b_n = \dfrac{40}{n\pi}$ para $n$ impar; $a_n = 0$

El programa integra (17.8) y (17.9) con scipy.integrate.quad, separando las integrales en el salto de t = 1; reproduce 4A/(nπ) para n impar y ceros para el resto.

??? example "Código del problema 17.79"

    === "Python"

        ```python title="problema_17_79.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_79.py"
        ```

    === "Octave"

        ```matlab title="problema_17_79.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_79.m"
        ```

</div>

<div class="problema" id="p17-80" markdown>

**17.80** — c0 = 0.3183; c1…c10 = 0.25∠−90.00°, −0.1061, 0, −0.02122, 0, −0.009095, 0, −0.005053, 0, −0.003215; fórmula = $c_n = \dfrac{1}{\pi(1 - n^2)}$ para $n$ par, $c_{\pm1} = \mp\dfrac{j}{4}$, 0 para los demás impares

El programa integra cn = (1/2π)∫sen t·e^(−jnt) dt de 0 a π con quad (parte real e imaginaria por separado); c(−n) = conj(cn).

??? example "Código del problema 17.80"

    === "Python"

        ```python title="problema_17_80.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_80.py"
        ```

    === "Octave"

        ```matlab title="problema_17_80.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_80.m"
        ```

</div>

<div class="problema" id="p17-81" markdown>

**17.81** — a) P = 0.5 W; b) c1…c4 = −0.2122, −0.04244, −0.01819, −0.01011 A; c) fracción de cd = 0.8106; d) fracción de n = 2 = 0.007205; cn = $-\dfrac{2A}{\pi(4n^2 - 1)}$, $c_0 = \dfrac{2A}{\pi}$

P = Irms²·R = (A²/2)(1 Ω); cn = an/2 con an = −4A/(π(4n² − 1)); la cd aporta c0² = 4A²/π² y la armónica n, 2∣cn∣². *Nota: La tabla no fija A: se toma A = 1 A (P y cn escalan con A² y A; las fracciones, 8/π² y 16/(225π²), no dependen de A). n = 2 es la segunda armónica de la onda rectificada, de período T.*

??? example "Código del problema 17.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_81.cir"
        ```

    === "Python"

        ```python title="problema_17_81.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_81.py"
        ```

    === "Octave"

        ```matlab title="problema_17_81.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_81.m"
        ```

</div>

<div class="problema" id="p17-82" markdown>

**17.82** — P = 72.3 W

Parseval: Vrms² = c0² + 2Σ∣cn∣² (cada armónica aparece en n y −n); P = Vrms²/R. Las fases no influyen.

??? example "Código del problema 17.82"

    === "Python"

        ```python title="problema_17_82.py"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_82.py"
        ```

    === "Octave"

        ```matlab title="problema_17_82.m"
        --8<-- "src/course/respuestas/cap17/problemas/problema_17_82.m"
        ```

</div>
