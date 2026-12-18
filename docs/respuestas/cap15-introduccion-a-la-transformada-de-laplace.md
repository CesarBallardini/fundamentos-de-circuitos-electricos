# Respuestas del capítulo 15: Introducción a la transformada de Laplace

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap15/soluciones_cap15.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.

## Secciones 15.2 y 15.3

<div class="problema" id="p15-1" markdown>

**15.1** — a) F(s) = $\frac{s}{s^{2} - a^{2}}$; b) F(s) = $\frac{a}{s^{2} - a^{2}}$

cosh at = (e^(at) + e^(−at))/2 y senh at = (e^(at) − e^(−at))/2; linealidad con e^(±at) ⇔ 1/(s ∓ a). *Nota: Valen para Re s > ∣a∣.*

??? example "Código del problema 15.1"

    === "Python"

        ```python title="problema_15_1.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_1.py"
        ```

    === "Octave"

        ```matlab title="problema_15_1.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_1.m"
        ```

</div>

<div class="problema" id="p15-2" markdown>

**15.2** — a) F(s) = $\frac{s\cos\theta - \omega\sin\theta}{s^{2} + \omega^{2}}$; b) F(s) = $\frac{s\sin\theta + \omega\cos\theta}{s^{2} + \omega^{2}}$

Se desarrolla el coseno o el seno de la suma y se usan cos ωt ⇔ s/(s² + ω²) y sen ωt ⇔ ω/(s² + ω²).

??? example "Código del problema 15.2"

    === "Python"

        ```python title="problema_15_2.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_2.py"
        ```

    === "Octave"

        ```matlab title="problema_15_2.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_2.m"
        ```

</div>

<div class="problema" id="p15-3" markdown>

**15.3** — a) F(s) = $\frac{s + 2}{s^{2} + 4s + 13}$; b) F(s) = $\frac{4}{s^{2} + 4s + 20}$; c) F(s) = $\frac{s + 3}{(s + 1)(s + 5)}$; d) F(s) = $\frac{1}{(s + 3)(s + 5)}$; e) F(s) = $\frac{4s + 4}{(s^{2} + 2s + 5)^{2}}$

Desplazamiento en frecuencia, e^(−at)f(t) ⇔ F(s + a); en e), además, t·f(t) ⇔ −dF/ds.

??? example "Código del problema 15.3"

    === "Python"

        ```python title="problema_15_3.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_3.py"
        ```

    === "Octave"

        ```matlab title="problema_15_3.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_3.m"
        ```

</div>

<div class="problema" id="p15-4" markdown>

**15.4** — a) F(s) = $\frac{3.242s + 20.2}{s^{2} + 16}$; b) F(s) = $\frac{2}{s} + \frac{5}{s + 3}e^{-2s}$

a) cos(4t − 1) = cos 4t·cos 1 + sen 4t·sen 1; b) desplazamiento en el tiempo, f(t − 2)u(t − 2) ⇔ e^(−2s)F(s). *Nota: En a), el ángulo de 1 está en radianes: 6cos 1 = 3.242 y 24 sen 1 = 20.2.*

??? example "Código del problema 15.4"

    === "Python"

        ```python title="problema_15_4.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_4.py"
        ```

    === "Octave"

        ```matlab title="problema_15_4.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_4.m"
        ```

</div>

<div class="problema" id="p15-5" markdown>

**15.5** — a) F(s) = $\frac{1.732s^{3} - 6s^{2} - 20.78s + 8}{(s^{2} + 4)^{3}}$; b) F(s) = $\frac{72}{(s + 2)^{5}}$; c) F(s) = $\frac{2}{s^{2}} - 4s$; d) F(s) = $\frac{5.437}{s + 1}$; e) F(s) = $\frac{5}{s}$; f) F(s) = $\frac{18}{3s + 1}$; g) F(s) = $s^{n}$

a) cos(2t + 30°) ⇔ (s cos 30° − 2 sen 30°)/(s² + 4) y t²f ⇔ d²F/ds²; b) tⁿ ⇔ n!/s^(n+1) con desplazamiento en frecuencia; c) y g) derivación en el tiempo de δ(t) ⇔ 1; d) 2e^(−(t−1)) = 2e·e^(−t); e) u(t/2) = u(t); f) e^(−t/3) ⇔ 1/(s + 1/3). *Nota: En a), √3 = 1.732; en d), 2e = 5.437. El inciso d) no está retardado: el escalón es u(t).*

??? example "Código del problema 15.5"

    === "Python"

        ```python title="problema_15_5.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_5.py"
        ```

    === "Octave"

        ```matlab title="problema_15_5.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_5.m"
        ```

</div>

<div class="problema" id="p15-6" markdown>

**15.6** — F(s) = $\frac{2 - (s + 1)e^{-s} - (2s + 1)e^{-2s}}{s^{2}}$

f = 2t·u(t) − t·u(t − 1) − t·u(t − 2), con t·u(t − a) = (t − a)u(t − a) + a·u(t − a) y desplazamiento en el tiempo.

??? example "Código del problema 15.6"

    === "Python"

        ```python title="problema_15_6.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_6.py"
        ```

    === "Octave"

        ```matlab title="problema_15_6.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_6.m"
        ```

</div>

<div class="problema" id="p15-7" markdown>

**15.7** — a) F(s) = $\frac{4s + 2}{s^{2}}$; b) F(s) = $\frac{7s + 8}{s(s + 2)}$; c) F(s) = $\frac{8s + 18}{s^{2} + 9}$; d) F(s) = $\frac{s + 2}{(s - 2)(s + 6)}$

Linealidad con t ⇔ 1/s², 1 ⇔ 1/s, e^(−at) ⇔ 1/(s + a), sen y cos; en d), cosh 4t ⇔ s/(s² − 16) desplazada a s + 2. *Nota: En d), la transformada vale para Re s > 2 (polo en s = 2).*

??? example "Código del problema 15.7"

    === "Python"

        ```python title="problema_15_7.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_7.py"
        ```

    === "Octave"

        ```matlab title="problema_15_7.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_7.m"
        ```

</div>

<div class="problema" id="p15-8" markdown>

**15.8** — a) F(s) = $\frac{8s + 2}{s^{2}}e^{-4s}$; b) F(s) = $5\cos 2\,e^{-2s} = -2.081e^{-2s}$; c) F(s) = $\frac{e^{-\tau}e^{-\tau s}}{s + 1}$; d) F(s) = $\frac{2\cos 2\tau + s\sin 2\tau}{s^{2} + 4}e^{-\tau s}$

Se escribe cada función como g(t − a)u(t − a) y se aplica el desplazamiento en el tiempo; en b), la propiedad de selección del impulso: cos t·δ(t − 2) = cos 2·δ(t − 2). *Nota: El inciso c) está impreso «e^(−t)u(t − t)», lo que daría u(0); se toma u(t − τ), como en d) (errata probable). En a), 2t·u(t − 4) = 2(t − 4)u(t − 4) + 8u(t − 4).*

??? example "Código del problema 15.8"

    === "Python"

        ```python title="problema_15_8.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_8.py"
        ```

    === "Octave"

        ```matlab title="problema_15_8.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_8.m"
        ```

</div>

<div class="problema" id="p15-9" markdown>

**15.9** — a) F(s) = $\frac{-2s + 1}{s^{2}}e^{-2s}$; b) F(s) = $\frac{0.03663}{s + 4}e^{-s}$; c) F(s) = $\frac{2.702s + 8.415}{s^{2} + 4}$; d) F(s) = $\frac{6}{s}e^{-2s} - \frac{6}{s}e^{-4s}$

Desplazamiento en el tiempo: (t − 4)u(t − 2) = (t − 2)u(t − 2) − 2u(t − 2) y 2e^(−4t)u(t − 1) = 2e^(−4)·e^(−4(t−1))u(t − 1); en c), cos(2t − 1) = cos 2t·cos 1 + sen 2t·sen 1. *Nota: En b), 2e^(−4) = 0.03663; en c), el ángulo de 1 está en radianes.*

??? example "Código del problema 15.9"

    === "Python"

        ```python title="problema_15_9.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_9.py"
        ```

    === "Octave"

        ```matlab title="problema_15_9.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_9.m"
        ```

</div>

<div class="problema" id="p15-10" markdown>

**15.10** — G(s) = $\frac{s^{3} + 2s^{2}}{(s^{2} + 2s + 2)^{2}}$

1) L[t·e^(−t)cos t] = (s² + 2s)/(s² + 2s + 2)², que vale 0 en t = 0, y derivación: G = s·F; 2) se deriva primero y se transforman los tres términos; los dos caminos dan el mismo resultado.

??? example "Código del problema 15.10"

    === "Python"

        ```python title="problema_15_10.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_10.py"
        ```

    === "Octave"

        ```matlab title="problema_15_10.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_10.m"
        ```

</div>

<div class="problema" id="p15-11" markdown>

**15.11** — a) F(s) = $\frac{6s + 6}{(s - 1)(s + 3)}$; b) F(s) = $\frac{24s + 48}{(s - 2)^{2}(s + 6)^{2}}$; c) F(s) = $\frac{0.07326}{s + 2}e^{-2s} + \frac{0.001342}{s + 4}e^{-2s}$

cosh y senh como suma de exponenciales, desplazamiento en frecuencia y t·f ⇔ −dF/ds; en c), 8e^(−3t)cosh t = 4e^(−2t) + 4e^(−4t), escrita como función de t − 2. *Nota: En c), 4e^(−4) = 0.07326 y 4e^(−8) = 0.001342. Las de a) y b) valen para Re s > 1 y Re s > 2.*

??? example "Código del problema 15.11"

    === "Python"

        ```python title="problema_15_11.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_11.py"
        ```

    === "Octave"

        ```matlab title="problema_15_11.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_11.m"
        ```

</div>

<div class="problema" id="p15-12" markdown>

**15.12** — G(s) = $\frac{s + 2}{s^{2} + 4s + 20}$

cos 4t ⇔ s/(s² + 16), desplazado a s + 2.

??? example "Código del problema 15.12"

    === "Python"

        ```python title="problema_15_12.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_12.py"
        ```

    === "Octave"

        ```matlab title="problema_15_12.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_12.m"
        ```

</div>

<div class="problema" id="p15-13" markdown>

**15.13** — a) F(s) = $\frac{s^{2} - 1}{(s^{2} + 1)^{2}}$; b) F(s) = $\frac{2s + 2}{(s^{2} + 2s + 2)^{2}}$; c) F(s) = $\arctan\frac{\beta}{s} = \frac{\pi}{2} - \arctan\frac{s}{\beta}$

a) y b) t·f(t) ⇔ −dF/ds (y en b) desplazamiento en frecuencia); c) división por t: f(t)/t ⇔ ∫ F(u) du de s a ∞, con sen βt ⇔ β/(u² + β²).

??? example "Código del problema 15.13"

    === "Python"

        ```python title="problema_15_13.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_13.py"
        ```

    === "Octave"

        ```matlab title="problema_15_13.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_13.m"
        ```

</div>

<div class="problema" id="p15-14" markdown>

[![Figura 15.26 del libro](img/cap15/fig-15-26.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-26.png)

**15.14** — F(s) = $\frac{5 - 7.5e^{-2s} + 2.5e^{-6s}}{s^{2}}$

Suma de rampas: f = 5t·u(t) − 7.5(t − 2)u(t − 2) + 2.5(t − 6)u(t − 6) (cambios de pendiente).

??? example "Código del problema 15.14"

    === "Python"

        ```python title="problema_15_14.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_14.py"
        ```

    === "Octave"

        ```matlab title="problema_15_14.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_14.m"
        ```

</div>

<div class="problema" id="p15-15" markdown>

[![Figura 15.27 del libro](img/cap15/fig-15-27.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-27.png)

**15.15** — F(s) = $\frac{5 - 5(s + 1)e^{-s}}{s^{2}(1 - e^{-3s})}$

Primer periodo f1 = 5t·u(t) − 5(t − 1)u(t − 1) − 5u(t − 1), F1 = [5 − 5(s + 1)e^(−s)]/s², y función periódica: F = F1/(1 − e^(−3s)). *Nota: La figura dibuja tres pulsos sin puntos suspensivos; se toma que la señal sigue repitiéndose con periodo 3 s.*

??? example "Código del problema 15.15"

    === "Python"

        ```python title="problema_15_15.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_15.py"
        ```

    === "Octave"

        ```matlab title="problema_15_15.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_15.m"
        ```

</div>

<div class="problema" id="p15-16" markdown>

[![Figura 15.28 del libro](img/cap15/fig-15-28.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-28.png)

**15.16** — F(s) = $\frac{5 - 3e^{-s} + 3e^{-3s} - 5e^{-4s}}{s}$

Suma de escalones: f = 5u(t) − 3u(t − 1) + 3u(t − 3) − 5u(t − 4).

??? example "Código del problema 15.16"

    === "Python"

        ```python title="problema_15_16.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_16.py"
        ```

    === "Octave"

        ```matlab title="problema_15_16.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_16.m"
        ```

</div>

<div class="problema" id="p15-17" markdown>

[![Figura 15.29 del libro](img/cap15/fig-15-29.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-29.png)

**15.17** — F(s) = $\frac{2 - e^{-s} - e^{-2s}}{s}$

Suma de escalones: f = 2u(t) − u(t − 1) − u(t − 2).

??? example "Código del problema 15.17"

    === "Python"

        ```python title="problema_15_17.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_17.py"
        ```

    === "Octave"

        ```matlab title="problema_15_17.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_17.m"
        ```

</div>

<div class="problema" id="p15-18" markdown>

[![Figura 15.30 del libro](img/cap15/fig-15-30.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-30.png)

**15.18** — a) F(s) = $\frac{1 + e^{-s} + e^{-2s} - 3e^{-3s}}{s}$; b) F(s) = $\frac{2(1 - e^{-s} - e^{-3s} + e^{-4s})}{s^{2}}$

a) suma de escalones u(t) + u(t − 1) + u(t − 2) − 3u(t − 3); b) suma de rampas: 2t·u(t) − 2(t − 1)u(t − 1) − 2(t − 3)u(t − 3) + 2(t − 4)u(t − 4).

??? example "Código del problema 15.18"

    === "Python"

        ```python title="problema_15_18.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_18.py"
        ```

    === "Octave"

        ```matlab title="problema_15_18.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_18.m"
        ```

</div>

<div class="problema" id="p15-19" markdown>

[![Figura 15.31 del libro](img/cap15/fig-15-31.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-31.png)

**15.19** — F(s) = $\frac{1}{1 - e^{-2s}}$

Σ δ(t − 2n) ⇔ Σ e^(−2ns), serie geométrica de razón e^(−2s). *Nota: Se toma el tren infinito (la figura dibuja cinco impulsos); si fueran sólo los cinco, F(s) = 1 + e^(−2s) + e^(−4s) + e^(−6s) + e^(−8s).*

??? example "Código del problema 15.19"

    === "Python"

        ```python title="problema_15_19.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_19.py"
        ```

    === "Octave"

        ```matlab title="problema_15_19.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_19.m"
        ```

</div>

<div class="problema" id="p15-20" markdown>

[![Figura 15.32 del libro](img/cap15/fig-15-32.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-32.png)

**15.20** — G(s) = $\frac{\pi}{(s^{2} + \pi^{2})(1 - e^{-s})}$

Primer periodo g1 = sen πt·u(t) + sen π(t − 1)u(t − 1), G1 = π(1 + e^(−s))/(s² + π²); G = G1/(1 − e^(−2s)) y 1 − e^(−2s) = (1 − e^(−s))(1 + e^(−s)).

??? example "Código del problema 15.20"

    === "Python"

        ```python title="problema_15_20.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_20.py"
        ```

    === "Octave"

        ```matlab title="problema_15_20.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_20.m"
        ```

</div>

<div class="problema" id="p15-21" markdown>

[![Figura 15.33 del libro](img/cap15/fig-15-33.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-33.png)

**15.21** — F(s) = $\frac{1}{s(1 - e^{-2\pi s})} - \frac{1}{2\pi s^{2}}$

Primer periodo f1 = u(t) − t·u(t)/(2π) + (t − 2π)u(t − 2π)/(2π), F1 = 1/s − (1 − e^(−2πs))/(2πs²); al dividir por 1 − e^(−2πs) en el segundo término se cancela el factor.

??? example "Código del problema 15.21"

    === "Python"

        ```python title="problema_15_21.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_21.py"
        ```

    === "Octave"

        ```matlab title="problema_15_21.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_21.m"
        ```

</div>

<div class="problema" id="p15-22" markdown>

[![Figura 15.34 del libro](img/cap15/fig-15-34.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-34.png)

**15.22** — a) F(s) = $\frac{2}{s^{2}} - \frac{2e^{-s}}{s(1 - e^{-s})}$; b) F(s) = $\frac{1}{s} + \frac{2(1 - e^{-s})}{s^{2}(1 + e^{-s})}$

Primer periodo como suma de rampas y escalones, y F = F1/(1 − e^(−Ts)); a) G1 = [2 − 2(1 + s)e^(−s)]/s²; b) h1 = (1 + 2t)u(t) − 4(t − 1)u(t − 1) + 2(t − 2)u(t − 2) − u(t − 2), H1 = (1 − e^(−2s))/s + 2(1 − e^(−s))²/s². *Nota: La figura no dice que sean periódicas, pero las dibuja repitiéndose; se toman periódicas, de periodos 1 y 2.*

??? example "Código del problema 15.22"

    === "Python"

        ```python title="problema_15_22.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_22.py"
        ```

    === "Octave"

        ```matlab title="problema_15_22.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_22.m"
        ```

</div>

<div class="problema" id="p15-23" markdown>

[![Figura 15.35 del libro](img/cap15/fig-15-35.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-35.png)

**15.23** — a) F(s) = $\frac{1 - e^{-s}}{s(1 + e^{-s})}$; b) F(s) = $\frac{2 - (4s^{2} + 4s + 2)e^{-2s}}{s^{3}(1 - e^{-2s})}$

Función periódica: F = F1/(1 − e^(−2s)); a) f1 = u(t) − 2u(t − 1) + u(t − 2), F1 = (1 − e^(−s))²/s; b) t² = (t − 2)² + 4(t − 2) + 4 para el término que lo anula en t = 2.

??? example "Código del problema 15.23"

    === "Python"

        ```python title="problema_15_23.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_23.py"
        ```

    === "Octave"

        ```matlab title="problema_15_23.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_23.m"
        ```

</div>

<div class="problema" id="p15-24" markdown>

**15.24** — f(0+) = 0; f(∞) = 3; polos = −2, −1 (doble), 0

Teoremas del valor inicial, lim s·F(s) con s → ∞, y del valor final, lim s·F(s) con s → 0, después de comprobar que s·F(s) no tiene polos en el semiplano derecho ni en el eje jω.

??? example "Código del problema 15.24"

    === "Python"

        ```python title="problema_15_24.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_24.py"
        ```

    === "Octave"

        ```matlab title="problema_15_24.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_24.m"
        ```

</div>

<div class="problema" id="p15-25" markdown>

**15.25** — a) f(0+) = 5; a) f(∞) = 0; b) f(t) = $-5e^{-2t} + 10e^{-3t}$; b) f(0+) y f(∞) de f(t) = 5, 0

a) lim s·F(s) en ∞ y en 0 (polos en −2 y −3); b) residuos 5(s + 1)/(s + 3) en −2 y 5(s + 1)/(s + 2) en −3.

??? example "Código del problema 15.25"

    === "Python"

        ```python title="problema_15_25.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_25.py"
        ```

    === "Octave"

        ```matlab title="problema_15_25.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_25.m"
        ```

</div>

<div class="problema" id="p15-26" markdown>

**15.26** — a) f(0+) = 1; a) f(∞) = no existe: polo(s) en 0.1607 ± j1.167; a) polos = −4.321, 0.1607 ± j1.167; b) f(0+) = 1; b) f(∞) = no existe: polo(s) en 2; b) polos = −1 ± j1.732, 2

Valor inicial: lim s·F(s) con s → ∞ (F estrictamente propia, existe). Valor final: antes de aplicar el teorema se buscan los polos; los de a) se obtienen con numpy.roots. *Nota: En los dos incisos f(t) crece sin límite (polos con parte real positiva), así que no hay valor final: el teorema daría 0 en los dos, un resultado sin validez.*

??? example "Código del problema 15.26"

    === "Python"

        ```python title="problema_15_26.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_26.py"
        ```

    === "Octave"

        ```matlab title="problema_15_26.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_26.m"
        ```

</div>

## Sección 15.4

<div class="problema" id="p15-27" markdown>

**15.27** — a) f(t) = $1 + 2e^{-t}$; a) f(1) = 1.736; b) f(t) = $3\delta(t) - 11e^{-4t}$; b) f(1) = −0.2015; c) f(t) = $2e^{-t} - 2e^{-3t}$; c) f(1) = 0.6362; d) f(t) = $-3e^{-2t} + 6te^{-2t} + 3e^{-4t}$; d) f(1) = 0.461

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos); en b), la división da 3 − 11/(s + 4) y la constante es un impulso.

??? example "Código del problema 15.27"

    === "Python"

        ```python title="problema_15_27.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_27.py"
        ```

    === "Octave"

        ```matlab title="problema_15_27.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_27.m"
        ```

</div>

<div class="problema" id="p15-28" markdown>

**15.28** — a) f(t) = $1.6 - e^{-3t}(1.6\cos(4t) - 3.8\sin(4t))$; a) f(1) = 1.509; b) f(t) = $-5e^{-t} + 28e^{-2t} - 17e^{-3t}$; b) f(1) = 1.104

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos); en a), s² + 6s + 25 = (s + 3)² + 4² da e^(−3t)(A cos 4t + B sen 4t).

??? example "Código del problema 15.28"

    === "Python"

        ```python title="problema_15_28.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_28.py"
        ```

    === "Octave"

        ```matlab title="problema_15_28.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_28.m"
        ```

</div>

<div class="problema" id="p15-29" markdown>

**15.29** — v(t) = $2 - e^{-2t}(2\cos(3t) + 0.6667\sin(3t))$; v(1) = 2.255

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos): V = 2/s − (2s + 2)/((s + 2)² + 9).

??? example "Código del problema 15.29"

    === "Python"

        ```python title="problema_15_29.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_29.py"
        ```

    === "Octave"

        ```matlab title="problema_15_29.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_29.m"
        ```

</div>

<div class="problema" id="p15-30" markdown>

**15.30** — a) f(t) = $0.6 + e^{-t}(5.4\cos(2t) + 0.7\sin(2t))$; a) f(1) = 0.007462; b) f(t) = $0.7778e^{-t} + 0.6667te^{-t} + 0.2222e^{-4t}$; b) f(1) = 0.5355; c) f(t) = $2e^{-t} - e^{-2t}(2\cos(2t) + \sin(2t))$; c) f(1) = 0.7253

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos); los pares complejos se escriben e^(−αt)(A cos βt + B sen βt).

??? example "Código del problema 15.30"

    === "Python"

        ```python title="problema_15_30.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_30.py"
        ```

    === "Octave"

        ```matlab title="problema_15_30.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_30.m"
        ```

</div>

<div class="problema" id="p15-31" markdown>

**15.31** — a) f(t) = $-5e^{-t} + 20e^{-2t} - 15e^{-3t}$; a) f(1) = 0.1205; b) f(t) = $-e^{-t} + e^{-2t} + 3te^{-2t} - 0.5t^{2}e^{-2t}$; b) f(1) = 0.1058; c) f(t) = $-0.2e^{-2t} + e^{-t}(0.2\cos(2t) + 0.4\sin(2t))$; c) f(1) = 0.07612

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos); en b), el polo triple en −2 da términos en e^(−2t), t·e^(−2t) y t²e^(−2t).

??? example "Código del problema 15.31"

    === "Python"

        ```python title="problema_15_31.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_31.py"
        ```

    === "Octave"

        ```matlab title="problema_15_31.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_31.m"
        ```

</div>

<div class="problema" id="p15-32" markdown>

**15.32** — a) f(t) = $3 + 2e^{-2t} + 3e^{-4t}$; a) f(1) = 3.326; b) f(t) = $7e^{-t} - 6e^{-2t} - 12te^{-2t}$; b) f(1) = 0.1391; c) f(t) = $5e^{-3t} - 4e^{-2t}\cos(t)$; c) f(1) = −0.04355

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos).

??? example "Código del problema 15.32"

    === "Python"

        ```python title="problema_15_32.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_32.py"
        ```

    === "Octave"

        ```matlab title="problema_15_32.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_32.m"
        ```

</div>

<div class="problema" id="p15-33" markdown>

**15.33** — a) f(t) = $3e^{-t} - 3\cos(t) + 3\sin(t)$; a) f(4) = −0.2545; b) f(t) = $\cos(t - \pi)\,u(t - \pi)$; b) f(4) = 0.6536; c) f(t) = $8 - 8e^{-t} - 8te^{-t} - 4t^{2}e^{-t}$; c) f(4) = 6.095

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos); a) s⁴ − 1 = (s − 1)(s + 1)(s² + 1) y el factor s − 1 se cancela; b) s/(s² + 1) ⇔ cos t, retardada π. *Nota: En b), cos(t − π) = −cos t: f(t) = −cos t·u(t − π).*

??? example "Código del problema 15.33"

    === "Python"

        ```python title="problema_15_33.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_33.py"
        ```

    === "Octave"

        ```matlab title="problema_15_33.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_33.m"
        ```

</div>

<div class="problema" id="p15-34" markdown>

**15.34** — a) f(t) = $11\delta(t) - 1.5\sin(2t)$; a) f(3) = 0.4191; b) f(t) = $[0.5e^{-2(t - 1)} - 0.5e^{-4(t - 1)}]\,u(t - 1) + [2e^{-2(t - 2)} - 2e^{-4(t - 2)}]\,u(t - 2)$; b) f(3) = 0.243; c) f(t) = $[0.08333 + 0.6667e^{-3(t - 2)} - 0.75e^{-4(t - 2)}]\,u(t - 2)$; c) f(3) = 0.1028

a) (s² + 1)/(s² + 4) = 1 − 3/(s² + 4): impulsos y un seno; b) y c) fracciones parciales de la parte racional y desplazamiento en el tiempo de cada término con e^(−as).

??? example "Código del problema 15.34"

    === "Python"

        ```python title="problema_15_34.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_34.py"
        ```

    === "Octave"

        ```matlab title="problema_15_34.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_34.m"
        ```

</div>

<div class="problema" id="p15-35" markdown>

**15.35** — a) f(t) = $[2e^{-(t - 6)} - e^{-2(t - 6)}]\,u(t - 6)$; a) f(7) = 0.6004; b) f(t) = $[1.333e^{-t} - 1.333e^{-4t}]\,u(t) + [-0.3333e^{-(t - 2)} + 0.3333e^{-4(t - 2)}]\,u(t - 2)$; b) f(7) = −0.00103; c) f(t) = $[-0.2308e^{-3(t - 1)} + 0.2308\cos(2(t - 1)) + 0.1538\sin(2(t - 1))]\,u(t - 1)$; c) f(7) = 0.1122

Fracciones parciales de la parte racional; cada e^(−as) retarda su término a segundos.

??? example "Código del problema 15.35"

    === "Python"

        ```python title="problema_15_35.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_35.py"
        ```

    === "Octave"

        ```matlab title="problema_15_35.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_35.m"
        ```

</div>

<div class="problema" id="p15-36" markdown>

**15.36** — a) x(t) = $-0.1389 + 0.1667t + 0.25e^{-2t} - 0.1111e^{-3t}$; a) x(1) = 0.05608; b) y(t) = $1 - e^{-t} - te^{-t}$; b) y(1) = 0.2642; c) z(t) = $0.1 - 0.2e^{-t} + e^{-3t}(0.1\cos(t) + 0.1\sin(t))$; c) z(1) = 0.0333

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos).

??? example "Código del problema 15.36"

    === "Python"

        ```python title="problema_15_36.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_36.py"
        ```

    === "Octave"

        ```matlab title="problema_15_36.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_36.m"
        ```

</div>

<div class="problema" id="p15-37" markdown>

**15.37** — a) h(t) = $2 - e^{-2t}$; a) h(5) = 2; b) g(t) = $0.4e^{-3t} + e^{-t}(0.6\cos(t) + 0.8\sin(t))$; b) g(5) = −0.004022; c) f(t) = $e^{-2(t - 4)}\,u(t - 4)$; c) f(5) = 0.1353; d) d(t) = $3.333\cos(t) - 3.333\cos(2t)$; d) d(5) = 3.742

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos); en c), 1/(s + 2) ⇔ e^(−2t) retardada 4 s.

??? example "Código del problema 15.37"

    === "Python"

        ```python title="problema_15_37.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_37.py"
        ```

    === "Octave"

        ```matlab title="problema_15_37.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_37.m"
        ```

</div>

<div class="problema" id="p15-38" markdown>

**15.38** — a) f(t) = $\delta(t) - e^{-5t}(6\cos(t) - 4\sin(t))$; a) f(1) = 0.000836; b) f(t) = $1 + e^{-2t}(4\cos(5t) - \sin(5t))$; b) f(1) = 1.283

a) la división da 1 − (6s + 26)/((s + 5)² + 1): un impulso y e^(−5t)(A cos t + B sen t); b) fracciones parciales con (s + 2)² + 5².

??? example "Código del problema 15.38"

    === "Python"

        ```python title="problema_15_38.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_38.py"
        ```

    === "Octave"

        ```matlab title="problema_15_38.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_38.m"
        ```

</div>

<div class="problema" id="p15-39" markdown>

**15.39** — a) f(t) = $-e^{-t}(1.6\cos(4t) + 4.05\sin(4t)) + e^{-2t}(3.6\cos(4t) + 3.45\sin(4t))$; a) f(1) = 0.8405; b) f(t) = $0.09442e^{-0.5505t} - 0.1777e^{-5.449t} + 0.08333\cos(3t) + 0.02778\sin(3t)$; b) f(1) = −0.0249

Fracciones parciales: residuos en cada polo (y sus derivadas en los polos repetidos); en b), s² + 6s + 3 tiene raíces reales −3 ± √6 = −0.5505 y −5.449.

??? example "Código del problema 15.39"

    === "Python"

        ```python title="problema_15_39.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_39.py"
        ```

    === "Octave"

        ```matlab title="problema_15_39.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_39.m"
        ```

</div>

<div class="problema" id="p15-40" markdown>

**15.40** — f(t) = $3e^{-2t} + 1.414e^{-t}\cos(2t + 45^\circ)$; f(t) con seno y coseno = $3e^{-2t} + e^{-t}(\cos(2t) - \sin(2t))$; amplitud del par complejo = 1.414; fase del par complejo = 45°; f(1) = −0.0816

Residuo en −2: 15/5 = 3; el resto es (s − 1)/((s + 1)² + 4) ⇔ e^(−t)(cos 2t − sen 2t) = √2·e^(−t)cos(2t + 45°), como se pedía demostrar.

??? example "Código del problema 15.40"

    === "Python"

        ```python title="problema_15_40.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_40.py"
        ```

    === "Octave"

        ```matlab title="problema_15_40.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_40.m"
        ```

</div>

## Sección 15.5

<div class="problema" id="p15-41" markdown>

[![Figura 15.36 del libro](img/cap15/fig-15-36.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-36.png)

**15.41** — z(t) = $8t\,u(t) - 16(t - 2)\,u(t - 2) + 8(t - 6)\,u(t - 6) + 8(t - 8)\,u(t - 8) - 16(t - 12)\,u(t - 12) + 8(t - 14)\,u(t - 14)$; z(t) en t = 2, 4, 6, 8, 10, 12, 14 s = 16, 0, −16, −16, 0, 16, 0

Z = X·Y = 8(1 − e^(−6s))(1 − 2e^(−2s) + 2e^(−6s) − e^(−8s))/s²: suma de rampas retardadas. *Nota: z(t) es lineal por tramos entre 0, 2, 6, 8, 12 y 14 s, y nula desde t = 14 s.*

??? example "Código del problema 15.41"

    === "Python"

        ```python title="problema_15_41.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_41.py"
        ```

    === "Octave"

        ```matlab title="problema_15_41.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_41.m"
        ```

</div>

<div class="problema" id="p15-42" markdown>

**15.42** — f(t) ∗ f(t) = $t\,u(t) - 2(t - 2)\,u(t - 2) + (t - 4)\,u(t - 4)$; f ∗ f en t = 1, 2, 3 s = 1, 2, 1

Transformada: (1 − e^(−2s))²/s² = (1 − 2e^(−2s) + e^(−4s))/s², tres rampas. *Nota: Es un triángulo de base 0 a 4 y altura 2 en t = 2.*

??? example "Código del problema 15.42"

    === "Python"

        ```python title="problema_15_42.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_42.py"
        ```

    === "Octave"

        ```matlab title="problema_15_42.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_42.m"
        ```

</div>

<div class="problema" id="p15-43" markdown>

[![Figura 15.37 del libro](img/cap15/fig-15-37.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-37.png)

**15.43** — a) y(t) = $0.5t^{2}\,u(t) - (t - 1)^{2}\,u(t - 1) + 0.5(t - 2)^{2}\,u(t - 2)$; a) y en t = 0.5, 1.5, 2.5 s = 0.125, 0.875, 1; b) y(t) = $2 - 2e^{-t}$; b) y en t = 0.5, 1.5, 2.5 s = 0.7869, 1.554, 1.836; c) y(t) = $0.5(t + 1)^{2}\,u(t + 1) - t^{2}\,u(t) + (t - 2)^{2}\,u(t - 2) - 0.5(t - 3)^{2}\,u(t - 3)$; c) y en t = 0.5, 1.5, 2.5 s = 0.875, 0.875, 0.125

Producto de transformadas y suma de términos retardados: a) (1 − e^(−s))²/s³; b) 2/(s(s + 1)); c) (e^(s) − e^(−s))(1 − e^(−s))²/s³. *Nota: En c), x(t) empieza en t = −1: su transformada (bilateral) lleva e^(s), un adelanto de 1 s, y y(t) va de −1 a 3. Las curvas son parábolas por tramos.*

??? example "Código del problema 15.43"

    === "Python"

        ```python title="problema_15_43.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_43.py"
        ```

    === "Octave"

        ```matlab title="problema_15_43.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_43.m"
        ```

</div>

<div class="problema" id="p15-44" markdown>

[![Figura 15.38 del libro](img/cap15/fig-15-38.png){ align=right width="160" loading="lazy" }](img/cap15/fig-15-38.png)

**15.44** — a) y(t) = $t\,u(t) - 3(t - 1)\,u(t - 1) + 3(t - 2)\,u(t - 2) - (t - 3)\,u(t - 3)$; a) y en t = 0.5, 1.5, 2.5 s = 0.5, 0, −0.5; b) y(t) = $0.5(t - 2)^{2}\,u(t - 2) + [-(t - 3) - 0.5(t - 3)^{2}]\,u(t - 3) - 0.5(t - 5)^{2}\,u(t - 5) + [(t - 6) + 0.5(t - 6)^{2}]\,u(t - 6)$; b) y en t = 2.5, 4, 5.5 s = 0.125, 0.5, 0.375

Producto de transformadas: a) (1 − e^(−s))³/s²; b) [1 − (1 + s)e^(−s)]·(e^(−2s) − e^(−5s))/s³. *Nota: a) va de 0 a 3 s (triángulos de signo alterno); b) va de 2 a 6 s.*

??? example "Código del problema 15.44"

    === "Python"

        ```python title="problema_15_44.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_44.py"
        ```

    === "Octave"

        ```matlab title="problema_15_44.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_44.m"
        ```

</div>

<div class="problema" id="p15-45" markdown>

**15.45** — y(t) = $4e^{-2t} - 8te^{-2t}$; y(1) = −0.5413

Y = (1 − 2/(s + 2))·4/(s + 2) = 4s/(s + 2)²; residuos del polo doble en −2.

??? example "Código del problema 15.45"

    === "Python"

        ```python title="problema_15_45.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_45.py"
        ```

    === "Octave"

        ```matlab title="problema_15_45.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_45.m"
        ```

</div>

<div class="problema" id="p15-46" markdown>

**15.46** — a) x ∗ y = $8$; a) en t = 1 s = 8; b) x ∗ z = $2e^{-2t}$; b) en t = 1 s = 0.2707; c) y ∗ z = $2 - 2e^{-2t}$; c) en t = 1 s = 1.729; d) y ∗ (y + z) = $2 + 16t - 2e^{-2t}$; d) en t = 1 s = 17.73

Producto de transformadas: 2·4/s, 2/(s + 2), 4/(s(s + 2)) y (4/s)(4/s + 1/(s + 2)); la convolución con 2δ(t) sólo multiplica por 2.

??? example "Código del problema 15.46"

    === "Python"

        ```python title="problema_15_46.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_46.py"
        ```

    === "Octave"

        ```matlab title="problema_15_46.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_46.m"
        ```

</div>

<div class="problema" id="p15-47" markdown>

**15.47** — a) h(t) = $-e^{-t} + 2e^{-2t}$; a) h(1) = −0.09721; b) y(t) = $e^{-t} - e^{-2t}$; b) y(1) = 0.2325

a) h(t) es la inversa de H(s); b) Y = H(s)·(1/s) = 1/((s + 1)(s + 2)), que equivale a h(t) ∗ u(t).

??? example "Código del problema 15.47"

    === "Python"

        ```python title="problema_15_47.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_47.py"
        ```

    === "Octave"

        ```matlab title="problema_15_47.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_47.m"
        ```

</div>

<div class="problema" id="p15-48" markdown>

**15.48** — a) f(t) = $0.25e^{-t}\sin(2t) - 0.5te^{-t}\cos(2t)$; a) f(1) = 0.1602; b) f(t) = $-0.4e^{-t} + 0.4\cos(2t) + 0.8\sin(2t)$; b) f(1) = 0.4138

a) f = (e^(−t)sen 2t) ∗ (e^(−t)sen 2t) = e^(−t)(sen 2t − 2t·cos 2t)/4; b) f = e^(−t) ∗ 2cos 2t; las integrales de convolución coinciden con la inversa por fracciones parciales.

??? example "Código del problema 15.48"

    === "Python"

        ```python title="problema_15_48.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_48.py"
        ```

    === "Octave"

        ```matlab title="problema_15_48.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_48.m"
        ```

</div>

<div class="problema" id="p15-49" markdown>

**15.49** — a) t ∗ e^(at)u(t) = $\frac{e^{at} - 1 - at}{a^{2}}$; b) cos t ∗ cos t = $0.5\sin(t) + 0.5t\cos(t)$; b) en t = 1 s = 0.6909

a) ∫ λ·e^(a(t−λ)) dλ de 0 a t, por partes (o 1/(s²(s − a))); b) ∫ cos λ·cos(t − λ) dλ = ½∫[cos t + cos(2λ − t)] dλ = ½(t·cos t + sen t). *Nota: a) vale para a ≠ 0; con a = 0 da t²/2. b) se toman las dos funciones causales (con cos t para todo t la integral no converge).*

??? example "Código del problema 15.49"

    === "Python"

        ```python title="problema_15_49.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_49.py"
        ```

    === "Octave"

        ```matlab title="problema_15_49.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_49.m"
        ```

</div>

## Sección 15.6

<div class="problema" id="p15-50" markdown>

**15.50** — v(t) = $0.3462\cos(2t) + 0.2308\sin(2t) + e^{-t}(0.6538\cos(3t) - 0.6026\sin(3t))$; v(1) = −0.2036

(s² + 2s + 10)V − s = 3s/(s² + 4), V = s(s² + 7)/((s² + 4)(s² + 2s + 10)); fracciones parciales con los pares ±j2 (régimen permanente) y −1 ± j3 (transitorio).

??? example "Código del problema 15.50"

    === "Python"

        ```python title="problema_15_50.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_50.py"
        ```

    === "Octave"

        ```matlab title="problema_15_50.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_50.m"
        ```

</div>

<div class="problema" id="p15-51" markdown>

**15.51** — v(t) = $5e^{-t} - 3e^{-3t}$; v(1) = 1.69

(s² + 5s + 6)V − 2s − 14 = 10/(s + 1); V = 2(s + 2)(s + 6)/((s + 1)(s + 2)(s + 3)), el factor s + 2 se cancela.

??? example "Código del problema 15.51"

    === "Python"

        ```python title="problema_15_51.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_51.py"
        ```

    === "Octave"

        ```matlab title="problema_15_51.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_51.m"
        ```

</div>

<div class="problema" id="p15-52" markdown>

**15.52** — i(t) = $2e^{-t} - 2e^{-2t}$; i(1) = 0.4651; i'(0+) = 2

(s² + 3s + 2)I − 3 + 1 = 0, I = 2/((s + 1)(s + 2)). *Nota: Las condiciones iniciales se toman en 0−, como en la definición de la transformada: el impulso cambia la derivada de 3 a i'(0+) = 2, mientras i(0+) = 0.*

??? example "Código del problema 15.52"

    === "Python"

        ```python title="problema_15_52.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_52.py"
        ```

    === "Octave"

        ```matlab title="problema_15_52.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_52.m"
        ```

</div>

<div class="problema" id="p15-53" markdown>

**15.53** — x(t) = $\cos(t) + \sin(t)$; x(t) como amplitud y fase = $1.414\cos(t - 45^\circ)$; x(1) = 1.382

La integral es x(t) ∗ e^(−t)u(t): X = s/(s² + 1) + X/(s + 1), de donde X·s/(s + 1) = s/(s² + 1) y X = (s + 1)/(s² + 1).

??? example "Código del problema 15.53"

    === "Python"

        ```python title="problema_15_53.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_53.py"
        ```

    === "Octave"

        ```matlab title="problema_15_53.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_53.m"
        ```

</div>

<div class="problema" id="p15-54" markdown>

**15.54** — i(t) = $2e^{-2t} - e^{-2t}(2\cos(t) - 2\sin(t))$; i(1) = 0.3522

(s² + 4s + 5)I − 2 = 2/(s + 2), I = (2s + 6)/((s + 2)(s² + 4s + 5)); residuo 2 en −2 y −2(s + 1)/((s + 2)² + 1) del par complejo.

??? example "Código del problema 15.54"

    === "Python"

        ```python title="problema_15_54.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_54.py"
        ```

    === "Octave"

        ```matlab title="problema_15_54.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_54.m"
        ```

</div>

<div class="problema" id="p15-55" markdown>

**15.55** — y(t) = $0.025 + 0.05e^{-2t} - 0.02885e^{-4t} - e^{-t}(0.04615\cos(2t) + 0.03077\sin(2t))$; y(1) = 0.02801

s(s² + 6s + 8)Y = (s + 1)/((s + 1)² + 4), Y = (s + 1)/(s(s + 2)(s + 4)(s² + 2s + 5)); fracciones parciales.

??? example "Código del problema 15.55"

    === "Python"

        ```python title="problema_15_55.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_55.py"
        ```

    === "Octave"

        ```matlab title="problema_15_55.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_55.m"
        ```

</div>

<div class="problema" id="p15-56" markdown>

**15.56** — v(t) = $2\cos(1.732t)$; v(1) = −0.3211

4(sV − 2) + 12V/s = 0, V = 2s/(s² + 3): un coseno de pulsación √3 = 1.732 rad/s. *Nota: La integral va desde −∞; se supone que su valor en 0 (la «carga» inicial) es cero.*

??? example "Código del problema 15.56"

    === "Python"

        ```python title="problema_15_56.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_56.py"
        ```

    === "Octave"

        ```matlab title="problema_15_56.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_56.m"
        ```

</div>

<div class="problema" id="p15-57" markdown>

**15.57** — y(t) = $-0.4\sin(2t) + \cos(3t) + 0.6\sin(3t)$; y(1) = −1.269

sY − 1 + 9Y/s = s/(s² + 4), Y = (s³ + s² + 4s)/((s² + 4)(s² + 9)); pares en ±j2 y ±j3.

??? example "Código del problema 15.57"

    === "Python"

        ```python title="problema_15_57.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_57.py"
        ```

    === "Octave"

        ```matlab title="problema_15_57.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_57.m"
        ```

</div>

<div class="problema" id="p15-58" markdown>

**15.58** — v(t) = $-e^{-t}(\cos(2t) - 2.5\sin(2t))$; v(1) = 0.9894

sV + 1 + 2V + 5V/s = 4/s, V = (4 − s)/((s + 1)² + 4).

??? example "Código del problema 15.58"

    === "Python"

        ```python title="problema_15_58.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_58.py"
        ```

    === "Octave"

        ```matlab title="problema_15_58.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_58.m"
        ```

</div>

<div class="problema" id="p15-59" markdown>

**15.59** — y(t) = $-2.5e^{-t} + 12e^{-2t} - 10.5e^{-3t}$; y(1) = 0.1816

sY + 1 + 4Y + 3Y/s = 6/(s + 2), Y = (4s − s²)/((s + 1)(s + 2)(s + 3)).

??? example "Código del problema 15.59"

    === "Python"

        ```python title="problema_15_59.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_59.py"
        ```

    === "Octave"

        ```matlab title="problema_15_59.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_59.m"
        ```

</div>

<div class="problema" id="p15-60" markdown>

**15.60** — x(t) = $-6.235e^{-t} + 7.329e^{-1.5t} - 0.09347\cos(4t) + 0.06446\sin(4t)$; x(1) = −0.6463

2(sX − 1) + 5X + 3X/s = 4/(s² + 16) − 4/s, X = (2s³ − 4s² + 36s − 64)/((s² + 16)(2s + 3)(s + 1)). *Nota: La constante 4 se toma como 4u(t), presente desde t = 0.*

??? example "Código del problema 15.60"

    === "Python"

        ```python title="problema_15_60.py"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_60.py"
        ```

    === "Octave"

        ```matlab title="problema_15_60.m"
        --8<-- "src/course/respuestas/cap15/problemas/problema_15_60.m"
        ```

</div>
