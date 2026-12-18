# Respuestas del capítulo 18: Transformada de Fourier

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap18/soluciones_cap18.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.

## Secciones 18.2 y 18.3

<div class="problema" id="p18-1" markdown>

[![Figura 18.26 del libro](img/cap18/fig-18-26.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-26.png)

**18.1** — F(ω) = $\dfrac{2j(\cos\omega - \cos 2\omega)}{\omega}$

La señal es impar: F = −2j ∫ f(t) sen ωt dt sobre t > 0, con f = −1 entre 1 y 2.

??? example "Código del problema 18.1"

    === "Python"

        ```python title="problema_18_1.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_1.py"
        ```

    === "Octave"

        ```matlab title="problema_18_1.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_1.m"
        ```

</div>

<div class="problema" id="p18-2" markdown>

[![Figura 18.27 del libro](img/cap18/fig-18-27.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-27.png)

**18.2** — F(ω) = $\dfrac{(1 + j\omega)e^{-j\omega} - 1}{\omega^{2}}$

Integración por partes de t·e^(−jωt) entre 0 y 1.

??? example "Código del problema 18.2"

    === "Python"

        ```python title="problema_18_2.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_2.py"
        ```

    === "Octave"

        ```matlab title="problema_18_2.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_2.m"
        ```

</div>

<div class="problema" id="p18-3" markdown>

[![Figura 18.28 del libro](img/cap18/fig-18-28.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-28.png)

**18.3** — F(ω) = $\dfrac{j(2\omega\cos 2\omega - \operatorname{sen} 2\omega)}{\omega^{2}}$

Señal impar: F = −2j ∫ (t/2) sen ωt dt entre 0 y 2, por partes.

??? example "Código del problema 18.3"

    === "Python"

        ```python title="problema_18_3.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_3.py"
        ```

    === "Octave"

        ```matlab title="problema_18_3.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_3.m"
        ```

</div>

<div class="problema" id="p18-4" markdown>

[![Figura 18.29 del libro](img/cap18/fig-18-29.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-29.png)

**18.4** — G(ω) = $\dfrac{4(\cos\omega + \omega\operatorname{sen}\omega - 1)}{\omega^{2}}$

Señal par: G = 2 ∫ 2t cos ωt dt entre 0 y 1, por partes.

??? example "Código del problema 18.4"

    === "Python"

        ```python title="problema_18_4.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_4.py"
        ```

    === "Octave"

        ```matlab title="problema_18_4.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_4.m"
        ```

</div>

<div class="problema" id="p18-5" markdown>

[![Figura 18.30 del libro](img/cap18/fig-18-30.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-30.png)

**18.5** — H(ω) = $\dfrac{2j(\omega - \operatorname{sen}\omega)}{\omega^{2}}$

Señal impar: H = −2j ∫ (t − 1) sen ωt dt entre 0 y 1.

??? example "Código del problema 18.5"

    === "Python"

        ```python title="problema_18_5.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_5.py"
        ```

    === "Octave"

        ```matlab title="problema_18_5.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_5.m"
        ```

</div>

<div class="problema" id="p18-6" markdown>

[![Figura 18.31 del libro](img/cap18/fig-18-31.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-31.png)

**18.6** — a) F(ω) = $\dfrac{5 + 5e^{-j\omega} - 10e^{-j2\omega}}{j\omega}$; b) G(ω) = $\dfrac{5\left[(1 + j\omega)e^{-j\omega} - e^{-j2\omega} - j2\omega\right]}{\omega^{2}}$

Cada escalón de altura A entre a y b da A(e^(−jωa) − e^(−jωb))/jω; la rampa, por partes.

??? example "Código del problema 18.6"

    === "Python"

        ```python title="problema_18_6.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_6.py"
        ```

    === "Octave"

        ```matlab title="problema_18_6.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_6.m"
        ```

</div>

<div class="problema" id="p18-7" markdown>

[![Figura 18.32 del libro](img/cap18/fig-18-32.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-32.png)

**18.7** — a) F1(ω) = $\dfrac{2 - e^{-j\omega} - e^{-j2\omega}}{j\omega}$; b) F2(ω) = $\dfrac{5\left[(1 + j2\omega)e^{-j2\omega} - 1\right]}{\omega^{2}}$

Suma de pulsos rectangulares; la rampa 5t, por partes entre 0 y 2.

??? example "Código del problema 18.7"

    === "Python"

        ```python title="problema_18_7.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_7.py"
        ```

    === "Octave"

        ```matlab title="problema_18_7.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_7.m"
        ```

</div>

<div class="problema" id="p18-8" markdown>

[![Figura 18.33 del libro](img/cap18/fig-18-33.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-33.png)

**18.8** — a) F(ω) = $\dfrac{2(e^{-j\omega} - e^{-j2\omega} - j\omega)}{\omega^{2}}$; b) G(ω) = $\dfrac{2(2\operatorname{sen} 2\omega - \operatorname{sen}\omega)}{\omega}$

a) escalón más rampa, por partes; b) señal par: 2 ∫ g cos ωt dt entre 0 y 2.

??? example "Código del problema 18.8"

    === "Python"

        ```python title="problema_18_8.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_8.py"
        ```

    === "Octave"

        ```matlab title="problema_18_8.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_8.m"
        ```

</div>

<div class="problema" id="p18-9" markdown>

[![Figura 18.34 del libro](img/cap18/fig-18-34.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-34.png)

**18.9** — a) Y(ω) = $\dfrac{2(\operatorname{sen}\omega + \operatorname{sen} 2\omega)}{\omega}$; b) Z(ω) = $\dfrac{2\left[1 - (1 + j\omega)e^{-j\omega}\right]}{\omega^{2}}$

a) suma de dos pulsos centrados, 2 sen(ωτ/2)/ω cada uno; b) la rampa del 18.2 por −2.

??? example "Código del problema 18.9"

    === "Python"

        ```python title="problema_18_9.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_9.py"
        ```

    === "Octave"

        ```matlab title="problema_18_9.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_9.m"
        ```

</div>

<div class="problema" id="p18-10" markdown>

[![Figura 18.35 del libro](img/cap18/fig-18-35.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-35.png)

**18.10** — a) X(ω) = $\dfrac{1}{1 + j\omega}$; b) Y(ω) = $\dfrac{2\left[1 - e^{-1}(\cos\omega - \omega\operatorname{sen}\omega)\right]}{1 + \omega^{2}}$

a) ∫ e^(−(1 + jω)t) dt de 0 a ∞; b) señal par: 2 Re ∫ e^(−(1 − jω)t) dt entre 0 y 1.

??? example "Código del problema 18.10"

    === "Python"

        ```python title="problema_18_10.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_10.py"
        ```

    === "Octave"

        ```matlab title="problema_18_10.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_10.m"
        ```

</div>

<div class="problema" id="p18-11" markdown>

[![Figura 18.36 del libro](img/cap18/fig-18-36.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-36.png)

**18.11** — F(ω) = $\dfrac{\pi(1 - e^{-j2\omega})}{\pi^{2} - \omega^{2}}$

sen πt = (e^(jπt) − e^(−jπt))/2j; se integra cada exponencial entre 0 y 2. *Nota: En ω = ±π la singularidad es evitable: F(±π) = ∓j.*

??? example "Código del problema 18.11"

    === "Python"

        ```python title="problema_18_11.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_11.py"
        ```

    === "Octave"

        ```matlab title="problema_18_11.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_11.m"
        ```

</div>

<div class="problema" id="p18-12" markdown>

**18.12** — a) F1(ω) = $\dfrac{10}{(3 + j\omega)^{2} + 100}$; b) F2(ω) = $\dfrac{4 + j\omega}{(4 + j\omega)^{2} + 100}$

Corrimiento en frecuencia: sen ω0t u(t) y cos ω0t u(t) amortiguadas por e^(−at) se transforman en ω0/((a + jω)² + ω0²) y (a + jω)/((a + jω)² + ω0²).

??? example "Código del problema 18.12"

    === "Python"

        ```python title="problema_18_12.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_12.py"
        ```

    === "Octave"

        ```matlab title="problema_18_12.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_12.m"
        ```

</div>

<div class="problema" id="p18-13" markdown>

**18.13** — a) F(ω) = $\pi\left[e^{-j\pi/3}\delta(\omega - a) + e^{j\pi/3}\delta(\omega + a)\right]$; b) G(ω) = $\dfrac{\pi}{2j}\left[\delta(\omega - \pi) - \delta(\omega + \pi)\right] - \dfrac{\pi e^{j\omega}}{\pi^{2} - \omega^{2}}$; c) H(ω) = $\pi\left[\delta(\omega - b) + \delta(\omega + b)\right] + \dfrac{A\pi}{2j}\left[\delta(\omega - a - b) - \delta(\omega + a + b) + \delta(\omega - a + b) - \delta(\omega + a - b)\right]$; d) I(ω) = $\dfrac{1 - j\omega - (1 + j3\omega)e^{-j4\omega}}{\omega^{2}}$

a) y c) senoides eternas: cada e^(jω0t) da 2πδ(ω − ω0); b) sen πt u(t + 1) = −sen π(t + 1) u(t + 1), par de sen ω0t u(t) y corrimiento de −1 s; d) por partes entre 0 y 4. *Nota: a, b y c son transformadas en el sentido de límite (señales de energía infinita). En c, A sen at cos bt = (A/2)[sen(a + b)t + sen(a − b)t].*

??? example "Código del problema 18.13"

    === "Python"

        ```python title="problema_18_13.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_13.py"
        ```

    === "Octave"

        ```matlab title="problema_18_13.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_13.m"
        ```

</div>

<div class="problema" id="p18-14" markdown>

**18.14** — a) F(ω) = $-\dfrac{1 + j\omega}{(1 + j\omega)^{2} + 9}$; b) G(ω) = $\dfrac{2\pi j\operatorname{sen}\omega}{\omega^{2} - \pi^{2}}$; c) H(ω) = $-\dfrac{e^{-2}e^{-j\omega}(2 + j\omega)}{(2 + j\omega)^{2} + \pi^{2}}$; d) P(ω) = $-\dfrac{4}{(2 - j\omega)^{2} + 16}$ (con $e^{2t}$); e) Q(ω) = $3 + \dfrac{6e^{-j2\omega}}{j\omega} - 2\pi\delta(\omega)$

a) cos(3t + π) = −cos 3t; b) señal impar, −2j ∫ sen πt sen ωt dt entre 0 y 1; c) e^(−2t)cos πt = −e^(−2)e^(−2(t − 1))cos π(t − 1) y corrimiento de 1 s; d) se cambia t por −t; e) sgn ⇔ 2/jω, u ⇔ πδ(ω) + 1/jω, δ ⇔ 1 y corrimiento de 2 s. *Nota: d) La señal impresa, e^(−2t) sen 4t u(−t), crece sin límite cuando t → −∞ y no tiene transformada de Fourier; se resolvió e^(2t) sen 4t u(−t), que decae. e) Transformada en el sentido de límite; e^(−j2ω)δ(ω) = δ(ω).*

??? example "Código del problema 18.14"

    === "Python"

        ```python title="problema_18_14.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_14.py"
        ```

    === "Octave"

        ```matlab title="problema_18_14.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_14.m"
        ```

</div>

<div class="problema" id="p18-15" markdown>

**18.15** — a) F(ω) = $e^{j3\omega} - e^{-j3\omega} = 2j\operatorname{sen} 3\omega$; b) F(ω) = $4\pi\delta(\omega)$; c) F(ω) = $\dfrac{1}{3} - \dfrac{j\omega}{4}$

δ(t − t0) ⇔ e^(−jωt0); b) la integral vale 2 para todo t y 1 ⇔ 2πδ(ω); c) δ(at) = δ(t)/|a| y, derivando, δ′(2t) = δ′(t)/4, con δ′ ⇔ jω. *Nota: b) Como está impresa, la integral es definida y da la constante 2. Si se quiso escribir el límite superior t, la señal sería 2u(t − 1), con transformada 2πδ(ω) + 2e^(−jω)/jω.*

??? example "Código del problema 18.15"

    === "Python"

        ```python title="problema_18_15.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_15.py"
        ```

    === "Octave"

        ```matlab title="problema_18_15.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_15.m"
        ```

</div>

<div class="problema" id="p18-16" markdown>

**18.16** — a) F(ω) = $-4\pi\lvert\omega\rvert$; b) G(ω) = $4\pi e^{-2\lvert\omega\rvert}$

Dualidad: e^(−a|t|) ⇔ 2a/(a² + ω²) da 2a/(a² + t²) ⇔ 2πe^(−a|ω|), con a = 2; y |t| ⇔ −2/ω² da 1/t² ⇔ −π|ω| (también: 1/t² = −d(1/t)/dt y 1/t ⇔ −jπ sgn ω). *Nota: a) 4/t² no es integrable en el origen: la transformada existe sólo como función generalizada (la parte finita de Hadamard de la integral, ∫ 4(cos ωt − 1)/t² dt).*

??? example "Código del problema 18.16"

    === "Python"

        ```python title="problema_18_16.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_16.py"
        ```

    === "Octave"

        ```matlab title="problema_18_16.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_16.m"
        ```

</div>

<div class="problema" id="p18-17" markdown>

**18.17** — a) F(ω) = $\dfrac{\pi}{2}\left[\delta(\omega - 2) + \delta(\omega + 2)\right] + \dfrac{j\omega}{4 - \omega^{2}}$; b) F(ω) = $\dfrac{\pi}{2j}\left[\delta(\omega - 10) - \delta(\omega + 10)\right] + \dfrac{10}{100 - \omega^{2}}$

Modulación del escalón: cos ω0t u(t) ⇔ ½[U(ω − ω0) + U(ω + ω0)] con U = πδ(ω) + 1/jω; igual para el seno con 1/2j. *Nota: Transformadas en el sentido de límite.*

??? example "Código del problema 18.17"

    === "Python"

        ```python title="problema_18_17.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_17.py"
        ```

    === "Octave"

        ```matlab title="problema_18_17.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_17.m"
        ```

</div>

<div class="problema" id="p18-18" markdown>

**18.18** — a) F[f(t − t0)] = $e^{-j\omega t_0}F(\omega)$, con el cambio $\tau = t - t_0$ en la integral; b) F[df/dt] = $j\omega F(\omega)$, integrando por partes, con $f(\pm\infty) = 0$; c) F[f(−t)] = $F(-\omega)$, con el cambio $\tau = -t$; d) F[t f(t)] = $j\,dF/d\omega$, porque $dF/d\omega = \int(-jt)f(t)e^{-j\omega t}dt$

Cambio de variable o derivación bajo el signo integral en F(ω) = ∫ f(t)e^(−jωt) dt. *Nota: Las pruebas comprueban las cuatro con una señal de muestra, (1 + t)e^(−t²), integrando.*

??? example "Código del problema 18.18"

    === "Python"

        ```python title="problema_18_18.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_18.py"
        ```

    === "Octave"

        ```matlab title="problema_18_18.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_18.m"
        ```

</div>

<div class="problema" id="p18-19" markdown>

**18.19** — F(ω) = $\dfrac{j\omega(1 - e^{-j\omega})}{4\pi^{2} - \omega^{2}}$

cos 2πt = (e^(j2πt) + e^(−j2πt))/2; cada exponencial se integra entre 0 y 1.

??? example "Código del problema 18.19"

    === "Python"

        ```python title="problema_18_19.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_19.py"
        ```

    === "Octave"

        ```matlab title="problema_18_19.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_19.m"
        ```

</div>

<div class="problema" id="p18-20" markdown>

[![Figura 18.37 del libro](img/cap18/fig-18-37.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-37.png)

**18.20** — a) F(ω) = $2\pi\sum_{n=-\infty}^{\infty} c_n\,\delta(\omega - n\omega_0)$; b) F(ω) = $\pi\delta(\omega) - 2j\sum_{n\ \mathrm{impar}}\dfrac{\delta(\omega - n)}{n}$

a) cada término cn e^(jnω0t) se transforma en 2πcn δ(ω − nω0), como 1 ⇔ 2πδ(ω); b) ω0 = 1 rad/s, c0 = ½ y cn = 1/(jπn) para n impar (0 para n par). *Nota: a) El enunciado omite el factor 2π, que es necesario (por ejemplo, para f = 1 da 2πδ(ω)).*

??? example "Código del problema 18.20"

    === "Python"

        ```python title="problema_18_20.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_20.py"
        ```

    === "Octave"

        ```matlab title="problema_18_20.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_20.m"
        ```

</div>

<div class="problema" id="p18-21" markdown>

**18.21** — resultado = $\int_{-\infty}^{\infty}\left(\dfrac{\operatorname{sen} a\omega}{a\omega}\right)^{2}d\omega = \dfrac{\pi}{a}$

Parseval con f = u(t + a) − u(t − a): ∫ f² dt = 2a y F = 2a senc(aω); 2a = (1/2π)·4a²·∫ senc²(aω) dω.

??? example "Código del problema 18.21"

    === "Python"

        ```python title="problema_18_21.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_21.py"
        ```

    === "Octave"

        ```matlab title="problema_18_21.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_21.m"
        ```

</div>

<div class="problema" id="p18-22" markdown>

**18.22** — resultado = $\mathcal{F}[f(t)\operatorname{sen}\omega_0t] = \dfrac{j}{2}\left[F(\omega + \omega_0) - F(\omega - \omega_0)\right]$

sen ω0t = (e^(jω0t) − e^(−jω0t))/2j y corrimiento en frecuencia: (1/2j)[F(ω − ω0) − F(ω + ω0)], y 1/2j = −j/2. *Nota: Las pruebas la comprueban con e^(−t²) integrando.*

??? example "Código del problema 18.22"

    === "Python"

        ```python title="problema_18_22.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_22.py"
        ```

    === "Octave"

        ```matlab title="problema_18_22.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_22.m"
        ```

</div>

<div class="problema" id="p18-23" markdown>

**18.23** — a) f(−3t) = $\dfrac{30}{(6 - j\omega)(15 - j\omega)}$; b) f(2t − 1) = $\dfrac{20e^{-j\omega/2}}{(4 + j\omega)(10 + j\omega)}$; c) f(t) cos 2t = $\dfrac{5}{(2 + j(\omega - 2))(5 + j(\omega - 2))} + \dfrac{5}{(2 + j(\omega + 2))(5 + j(\omega + 2))}$; d) df/dt = $\dfrac{j10\omega}{(2 + j\omega)(5 + j\omega)}$; e) integral de f = $\dfrac{10}{j\omega(2 + j\omega)(5 + j\omega)} + \pi\delta(\omega)$

a) escalamiento con a = −3: (1/3)F(−ω/3); b) f(2(t − ½)): ½e^(−jω/2)F(ω/2); c) modulación; d) jωF; e) F/jω + πF(0)δ(ω), con F(0) = 1.

??? example "Código del problema 18.23"

    === "Python"

        ```python title="problema_18_23.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_23.py"
        ```

    === "Octave"

        ```matlab title="problema_18_23.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_23.m"
        ```

</div>

<div class="problema" id="p18-24" markdown>

**18.24** — a) X(ω) = $\dfrac{j}{\omega}(e^{-j\omega} - 1) + 6\pi\delta(\omega)$; b) Y(ω) = $\dfrac{j}{\omega}(e^{-j3\omega} - e^{-j2\omega})$; c) H(ω) = $1 - e^{-j\omega}$; d) G(ω) = $6F(1.5\omega) + 6F(0.6\omega) = \dfrac{4j}{\omega}(e^{-j1.5\omega} - 1) + \dfrac{10j}{\omega}(e^{-j0.6\omega} - 1)$

a) 3 ⇔ 6πδ(ω); b) corrimiento de 2 s; c) jωF; d) f(at) ⇔ F(ω/a)/|a| con a = 2/3 y 5/3. *Nota: F corresponde a f = u(t) − u(t − 1), así que c) es δ(t) − δ(t − 1).*

??? example "Código del problema 18.24"

    === "Python"

        ```python title="problema_18_24.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_24.py"
        ```

    === "Octave"

        ```matlab title="problema_18_24.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_24.m"
        ```

</div>

<div class="problema" id="p18-25" markdown>

**18.25** — a) g(t) = $-5e^{2t}u(-t)$; b) h(t) = $3e^{-2\lvert t\rvert}$; c) x(t) = $10(e^{t} - e^{2t})u(-t)$

Pares e^(−a|t|) ⇔ 2a/(a² + ω²) y e^(at)u(−t) ⇔ 1/(a − jω) (a > 0); c) fracciones parciales 10/(jω − 2) − 10/(jω − 1). *Nota: Un polo en el semiplano derecho, con jω en lugar de s, corresponde a una señal anticausal: la causal e^(2t)u(t) crece sin límite y no tiene transformada de Fourier.*

??? example "Código del problema 18.25"

    === "Python"

        ```python title="problema_18_25.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_25.py"
        ```

    === "Octave"

        ```matlab title="problema_18_25.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_25.m"
        ```

</div>

<div class="problema" id="p18-26" markdown>

**18.26** — a) f(t) = $e^{-(t - 2)}u(t - 2)$; b) h(t) = $te^{-4t}u(t)$; c) g(t) = $\dfrac{2\operatorname{sen} t}{\pi t}$

a) corrimiento de 2 s de e^(−t)u(t); b) t e^(−at)u(t) ⇔ 1/(a + jω)²; c) integral inversa (1/2π) ∫ 2e^(jωt) dω entre −1 y 1.

??? example "Código del problema 18.26"

    === "Python"

        ```python title="problema_18_26.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_26.py"
        ```

    === "Octave"

        ```matlab title="problema_18_26.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_26.m"
        ```

</div>

<div class="problema" id="p18-27" markdown>

**18.27** — a) f(t) = $5\operatorname{sgn}(t) - 10e^{-10t}u(t)$; b) g(t) = $4e^{2t}u(-t) - 6e^{-3t}u(t)$; c) h(t) = $2e^{-20t}\operatorname{sen}(30t)\,u(t)$; d) y(t) = $\dfrac{1}{4\pi}$

Fracciones parciales en jω: a) 10/jω − 10/(jω + 10), con 1/jω ⇔ ½ sgn(t); b) 4/(2 − jω) − 6/(jω + 3); c) polos −20 ± j30, 60/((jω + 20)² + 900); d) δ(ω)G(ω) = G(0)δ(ω) y δ(ω) ⇔ 1/2π. *Nota: a) Sin impulso en ω = 0, la señal tiene valor medio nulo: 5 sgn(t), no 10u(t). Si se quiere la respuesta causal de un sistema que parte del reposo, hay que sumar 10πδ(ω) y queda 10(1 − e^(−10t))u(t).*

??? example "Código del problema 18.27"

    === "Python"

        ```python title="problema_18_27.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_27.py"
        ```

    === "Octave"

        ```matlab title="problema_18_27.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_27.m"
        ```

</div>

<div class="problema" id="p18-28" markdown>

**18.28** — a) f(t) = $\dfrac{1}{20}$; b) f(t) = $\dfrac{(-2 + j)e^{-j2t}}{2\pi}$; c) f(t) = $\dfrac{(1 - j)e^{jt}}{\pi}$; d) f(t) = $(1 - e^{-5t})u(t)$

G(ω)δ(ω − ω0) = G(ω0)δ(ω − ω0) y δ(ω − ω0) ⇔ e^(jω0t)/2π; d) 5πδ(ω)/(5 + jω) = πδ(ω) y 5/(jω(5 + jω)) = 1/jω − 1/(5 + jω), así que suma U(ω) − 1/(5 + jω). *Nota: b) y c) son exponenciales complejas: la transformada no tiene la simetría de una señal real (F(−ω) igual al conjugado de F(ω)).*

??? example "Código del problema 18.28"

    === "Python"

        ```python title="problema_18_28.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_28.py"
        ```

    === "Octave"

        ```matlab title="problema_18_28.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_28.m"
        ```

</div>

<div class="problema" id="p18-29" markdown>

**18.29** — a) f(t) = $\dfrac{1}{2\pi} + \dfrac{4}{\pi}\cos 3t$; b) g(t) = $\dfrac{4\operatorname{sen} 2t}{\pi t}$; c) h(t) = $3\delta(t + 2) + 3\delta(t - 2)$

a) δ(ω ∓ ω0) ⇔ e^(±jω0t)/2π; b) integral inversa entre −2 y 2; c) 6 cos 2ω = 3e^(j2ω) + 3e^(−j2ω) y e^(−jωt0) ⇔ δ(t − t0).

??? example "Código del problema 18.29"

    === "Python"

        ```python title="problema_18_29.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_29.py"
        ```

    === "Octave"

        ```matlab title="problema_18_29.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_29.m"
        ```

</div>

<div class="problema" id="p18-30" markdown>

**18.30** — a) h(t) = $2\delta(t) + a\operatorname{sgn}(t)$; b) h(t) = $\delta(t) - e^{-2t}u(t)$; c) h(t) = $e^{-at}\operatorname{sen}(bt)\,u(t)$

H = Y/X: a) Y = 2/jω (sgn) y X = 1/(a + jω), H = 2 + 2a/jω; b) H = (1 + jω)/(2 + jω) = 1 − 1/(2 + jω); c) X = 1, h = y. *Nota: a) y(t) = u(t) − u(−t) es sgn(t). h no es causal ni estable: el sistema existe sólo en el sentido de límite.*

??? example "Código del problema 18.30"

    === "Python"

        ```python title="problema_18_30.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_30.py"
        ```

    === "Octave"

        ```matlab title="problema_18_30.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_30.m"
        ```

</div>

<div class="problema" id="p18-31" markdown>

**18.31** — a) x(t) = $e^{-at}u(t)$; b) x(t) = $u(t + 1) - u(t - 1)$; c) x(t) = $\tfrac{1}{2}\delta(t) - \tfrac{a}{2}e^{-at}u(t)$

X = Y/H: a) (1/(a + jω)²)/(1/(a + jω)); b) H = 1; c) H = 2/jω (sgn), X = jω/(2(a + jω)) = ½ − (a/2)/(a + jω).

??? example "Código del problema 18.31"

    === "Python"

        ```python title="problema_18_31.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_31.py"
        ```

    === "Octave"

        ```matlab title="problema_18_31.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_31.m"
        ```

</div>

<div class="problema" id="p18-32" markdown>

**18.32** — a) f1(t) = $e^{t + 1}u(-t - 1)$; b) f2(t) = $\dfrac{2}{\pi(1 + t^{2})}$; c) f3(t) = $\tfrac{1}{4}(1 + \lvert t\rvert)e^{-\lvert t\rvert}$; d) f4(t) = $\dfrac{1}{2\pi}$

a) e^(t)u(−t) ⇔ 1/(1 − jω) y adelanto de 1 s; b) dualidad con e^(−|t|) ⇔ 2/(1 + ω²); c) convolución de e^(−|t|)/2 consigo misma; d) δ(ω)G(ω) = G(0)δ(ω). *Nota: b) El enunciado imprime 2e^(|ω|), que crece sin límite y no tiene inversa; se resolvió el 2e^(−|ω|), que decae y es lo que se quiso escribir.*

??? example "Código del problema 18.32"

    === "Python"

        ```python title="problema_18_32.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_32.py"
        ```

    === "Octave"

        ```matlab title="problema_18_32.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_32.m"
        ```

</div>

<div class="problema" id="p18-33" markdown>

**18.33** — a) f(t) = $\dfrac{2j\operatorname{sen} t}{\pi^{2} - t^{2}}$; b) f(t) = $u(t - 1) - u(t - 2)$

a) F es impar: f = (j/π) ∫ sen πω sen ωt dω entre −1 y 1, con producto a suma de cosenos; b) se agrupa F = (j/ω)(e^(−j2ω) − e^(−jω)) = (e^(−jω) − e^(−j2ω))/jω, la de un pulso entre 1 y 2. *Nota: a) f es imaginaria pura porque F es real e impar; en t = ±π la singularidad es evitable, f(±π) = ±j/π.*

??? example "Código del problema 18.33"

    === "Python"

        ```python title="problema_18_33.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_33.py"
        ```

    === "Octave"

        ```matlab title="problema_18_33.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_33.m"
        ```

</div>

<div class="problema" id="p18-34" markdown>

[![Figura 18.38 del libro](img/cap18/fig-18-38.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-38.png)

**18.34** — f(t) = $\dfrac{10(\operatorname{sen} 2t + \operatorname{sen} t)}{\pi t}$

F = 10·[rectángulo |ω| < 2] + 10·[rectángulo |ω| < 1]; por dualidad con el pulso, un rectángulo de altura A en |ω| < W tiene inversa A sen(Wt)/(πt). *Nota: La figura rotula t el eje horizontal; por ser F(ω), es ω.*

??? example "Código del problema 18.34"

    === "Python"

        ```python title="problema_18_34.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_34.py"
        ```

    === "Octave"

        ```matlab title="problema_18_34.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_34.m"
        ```

</div>

<div class="problema" id="p18-35" markdown>

**18.35** — a) X(ω) = $\dfrac{e^{-j\omega/3}}{6 + j\omega}$; b) Y(ω) = $\dfrac{1}{2}\left[\dfrac{1}{2 + j(\omega - 5)} + \dfrac{1}{2 + j(\omega + 5)}\right]$; c) Z(ω) = $\dfrac{j\omega}{2 + j\omega}$; d) H(ω) = $\dfrac{1}{(2 + j\omega)^{2}}$; e) I(ω) = $\dfrac{1}{(2 + j\omega)^{2}}$

a) f(3(t − 1/3)): (1/3)e^(−jω/3)F(ω/3); b) modulación; c) jωF; d) convolución: F²; e) j dF/dω. *Nota: d) y e) coinciden: e^(−2t)u(t) convolucionada consigo misma es t e^(−2t)u(t).*

??? example "Código del problema 18.35"

    === "Python"

        ```python title="problema_18_35.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_35.py"
        ```

    === "Octave"

        ```matlab title="problema_18_35.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_35.m"
        ```

</div>

## Sección 18.4

<div class="problema" id="p18-36" markdown>

**18.36** — vo(t) = $(e^{-2t} - e^{-4t})u(t)$ V

Vo = H·Vs = 2/((jω + 2)(jω + 4)) = 1/(jω + 2) − 1/(jω + 4).

??? example "Código del problema 18.36"

    === "Python"

        ```python title="problema_18_36.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_36.py"
        ```

    === "Octave"

        ```matlab title="problema_18_36.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_36.m"
        ```

</div>

<div class="problema" id="p18-37" markdown>

[![Figura 18.39 del libro](img/cap18/fig-18-39.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-39.png)

**18.37** — Io/Is = $\dfrac{j\omega}{4 + j3\omega}$

Divisor de corriente: Io = Is·(1/4)/(1/2 + 1/jω + 1/4).

??? example "Código del problema 18.37"

    === "Python"

        ```python title="problema_18_37.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_37.py"
        ```

    === "Octave"

        ```matlab title="problema_18_37.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_37.m"
        ```

</div>

<div class="problema" id="p18-38" markdown>

[![Figura 18.40 del libro](img/cap18/fig-18-40.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-40.png)

**18.38** — i(t) = $(1 - e^{-t})u(t)$ A

Vs = πδ(ω) + 1/jω; I = Vs/(1 + jω) = πδ(ω) + 1/jω − 1/(1 + jω). *Nota: Se tomó vs = u(t), nula antes de t = 0, que es lo que dice el enunciado al darla para t > 0.*

??? example "Código del problema 18.38"

    === "Python"

        ```python title="problema_18_38.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_38.py"
        ```

    === "Octave"

        ```matlab title="problema_18_38.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_38.m"
        ```

</div>

<div class="problema" id="p18-39" markdown>

[![Figura 18.41 del libro](img/cap18/fig-18-41.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-41.png)

**18.39** — Vs(ω) = $\dfrac{j\omega - 1 + e^{-j\omega}}{(j\omega)^{2}}$; I(ω) = $\dfrac{10^{3}(j\omega - 1 + e^{-j\omega})}{(j\omega)^{2}(10^{6} + j\omega)}$

Vs = ∫ (1 − t)e^(−jωt) dt entre 0 y 1; I = Vs/(1000 + j0.001ω).

??? example "Código del problema 18.39"

    === "Python"

        ```python title="problema_18_39.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_39.py"
        ```

    === "Octave"

        ```matlab title="problema_18_39.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_39.m"
        ```

</div>

<div class="problema" id="p18-40" markdown>

[![Figura 18.42 del libro](img/cap18/fig-18-42.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-42.png)

**18.40** — i(t) = $g(t) - 2g(t - 1) + g(t - 2)$, con $g(t) = (1 - e^{-t/2})u(t)$ A; i(1 s) = 0.3935 A

V = (1 − e^(−jω))²/(jω)²; I = jωV/(1 + j2ω) = (1 − e^(−jω))²[1/jω − 1/(jω + ½)], y 1/jω − 1/(jω + ½) ⇔ g(t); cada e^(−jωk) retarda k segundos. *Nota: Por tramos: 1 − e^(−t/2) entre 0 y 1; −1 − e^(−t/2) + 2e^(−(t − 1)/2) entre 1 y 2; −(√e − 1)² e^(−t/2) después. El enunciado dice «atención» por tensión de la fuente.*

??? example "Código del problema 18.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_40.cir"
        ```

    === "Python"

        ```python title="problema_18_40.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_40.py"
        ```

    === "Octave"

        ```matlab title="problema_18_40.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_40.m"
        ```

</div>

<div class="problema" id="p18-41" markdown>

[![Figura 18.43 del libro](img/cap18/fig-18-43.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-43.png)

**18.41** — V(ω) = $\dfrac{j\omega(9 + j4\omega)}{(2 + j\omega)(4 - 2\omega^{2} + j\omega)}$

Nodo: (V − Vs)/2 + jωV + V/(j0.5ω) = 2, con Vs = 1/(2 + jω) y la fuente de impulso, 2.

??? example "Código del problema 18.41"

    === "Python"

        ```python title="problema_18_41.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_41.py"
        ```

    === "Octave"

        ```matlab title="problema_18_41.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_41.m"
        ```

</div>

<div class="problema" id="p18-42" markdown>

[![Figura 18.44 del libro](img/cap18/fig-18-44.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-44.png)

**18.42** — a) io(t) = $\operatorname{sgn}(t) - 2e^{-2t}u(t)$ A; b) io(t) = $4(1 - e^{-2t})u(t) - 4(1 - e^{-2(t - 1)})u(t - 1)$ A

Divisor de corriente Io = 2I/(2 + jω). a) I = 2/jω: Io = 2/jω − 2/(2 + jω); b) I = 4(1 − e^(−jω))U(ω), y 2U/(2 + jω) ⇔ (1 − e^(−2t))u(t). *Nota: a) Como sgn(t) existe desde t = −∞, el inductor ya conduce −1 A en t = 0.*

??? example "Código del problema 18.42"

    === "Python"

        ```python title="problema_18_42.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_42.py"
        ```

    === "Octave"

        ```matlab title="problema_18_42.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_42.m"
        ```

</div>

<div class="problema" id="p18-43" markdown>

[![Figura 18.45 del libro](img/cap18/fig-18-45.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-45.png)

**18.43** — vo(t) = $1000(e^{-t} - e^{-1.25t})u(t)$ V

Vo = Is/(1/40 + j0.02ω) = 250/((1 + jω)(1.25 + jω)), fracciones parciales.

??? example "Código del problema 18.43"

    === "Python"

        ```python title="problema_18_43.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_43.py"
        ```

    === "Octave"

        ```matlab title="problema_18_43.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_43.m"
        ```

</div>

<div class="problema" id="p18-44" markdown>

[![Figura 18.46 del libro](img/cap18/fig-18-46.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-46.png)

**18.44** — vo(1 s) = 1.839 V; vo(t) = $5e^{-t}u(t) - 5e^{-(t - 2)}u(t - 2)$ V

Thévenin: Vth = Vs/2, Rth = 1 Ω; Vo = Vth·jω/(1 + jω) con Vs = 10(1 − e^(−j2ω))/jω, así que Vo = 5(1 − e^(−j2ω))/(1 + jω).

??? example "Código del problema 18.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_44.cir"
        ```

    === "Python"

        ```python title="problema_18_44.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_44.py"
        ```

    === "Octave"

        ```matlab title="problema_18_44.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_44.m"
        ```

</div>

<div class="problema" id="p18-45" markdown>

[![Figura 18.47 del libro](img/cap18/fig-18-47.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-47.png)

**18.45** — i(t) = $5(e^{-t} - e^{-2t})u(t)$ A

Thévenin de la fuente con los dos resistores: Vth = Vs/2, Rth = 1 Ω; I = 5/((2 + jω)(1 + jω)).

??? example "Código del problema 18.45"

    === "Python"

        ```python title="problema_18_45.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_45.py"
        ```

    === "Octave"

        ```matlab title="problema_18_45.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_45.m"
        ```

</div>

<div class="problema" id="p18-46" markdown>

[![Figura 18.48 del libro](img/cap18/fig-18-48.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-48.png)

**18.46** — Io(ω) = $\dfrac{1 - 1.5\omega^{2} + j1.5\omega}{(1 + j\omega)(2 - \omega^{2} + j2\omega)}$

Nodo: (V − 1/(1 + jω))/2 + (jω/4)(V − 3) + V/(j2ω) = 0; Io = V/(j2ω).

??? example "Código del problema 18.46"

    === "Python"

        ```python title="problema_18_46.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_46.py"
        ```

    === "Octave"

        ```matlab title="problema_18_46.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_46.m"
        ```

</div>

<div class="problema" id="p18-47" markdown>

[![Figura 18.49 del libro](img/cap18/fig-18-49.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-49.png)

**18.47** — vo(t) = $16(e^{-t} - e^{-2t})u(t)$ V

El resistor en serie con la fuente de corriente no cambia la corriente; Vo = Is/(1 + jω/2) = 16/((1 + jω)(2 + jω)).

??? example "Código del problema 18.47"

    === "Python"

        ```python title="problema_18_47.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_47.py"
        ```

    === "Octave"

        ```matlab title="problema_18_47.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_47.m"
        ```

</div>

<div class="problema" id="p18-48" markdown>

[![Figura 18.50 del libro](img/cap18/fig-18-50.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-50.png)

**18.48** — io(t) = $-0.25(1 - e^{-t})u(t)$ mA

Vo = −Vs/(jωRC) + πδ(ω)·(−Vs(0)/RC) (integración), con RC = 0.4 s: vo = −5(1 − e^(−t))u(t) V; io = vo/20 kΩ. *Nota: Se supone el capacitor descargado en t = 0. Sin el término de πδ(ω), 1/jω daría ½ sgn(t) y una salida desplazada 2.5 V, que no corresponde a un integrador que parte del reposo.*

??? example "Código del problema 18.48"

    === "Python"

        ```python title="problema_18_48.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_48.py"
        ```

    === "Octave"

        ```matlab title="problema_18_48.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_48.m"
        ```

</div>

<div class="problema" id="p18-49" markdown>

[![Figura 18.51 del libro](img/cap18/fig-18-51.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-51.png)

**18.49** — Vo = 0.5423∠−49.40° V; vo(t) = $0.5423\cos(t - 49.40^\circ)$ V

Mallas a ω = 1: (2 + j2)I1 − (2 + j)I2 = 1 y −(2 + j)I1 + (3 + j)I2 = 0 (la corriente de malla 2 sale por el punto del segundo inductor, así que el término mutuo resta); vo = I2·1 Ω. *Nota: Régimen permanente senoidal: con una entrada cos t para todo t, la transformada de Fourier da el mismo resultado que el fasor.*

??? example "Código del problema 18.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_49.cir"
        ```

    === "Python"

        ```python title="problema_18_49.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_49.py"
        ```

    === "Octave"

        ```matlab title="problema_18_49.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_49.m"
        ```

</div>

<div class="problema" id="p18-50" markdown>

[![Figura 18.52 del libro](img/cap18/fig-18-52.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-52.png)

**18.50** — vo(t) = $\left(\tfrac{2}{3}e^{-2t/3} - 2e^{-2t}\right)u(t)$ V

Mallas: 2 = (1 + jω)I1 + j0.5ωI2 y 0 = (1 + jω)I2 + j0.5ωI1 (ambas corrientes entran por el punto); Vo = I2 = −jω/(0.75(jω)² + 2jω + 1), polos −2/3 y −2. *Nota: vo salta a −4/3 V en t = 0+ por el impulso de la fuente.*

??? example "Código del problema 18.50"

    === "Python"

        ```python title="problema_18_50.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_50.py"
        ```

    === "Octave"

        ```matlab title="problema_18_50.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_50.m"
        ```

</div>

<div class="problema" id="p18-51" markdown>

[![Figura 18.53 del libro](img/cap18/fig-18-53.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-53.png)

**18.51** — W = 16.67 J

I = 10/((1 + jω)(2 + jω)), i = 10(e^(−t) − e^(−2t))u(t); W = 2 ∫ i² dt = 200(½ − ⅔ + ¼) = 50/3.

??? example "Código del problema 18.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_51.cir"
        ```

    === "Python"

        ```python title="problema_18_51.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_51.py"
        ```

    === "Octave"

        ```matlab title="problema_18_51.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_51.m"
        ```

</div>

## Sección 18.5

<div class="problema" id="p18-52" markdown>

**18.52** — J = 0.1667

Parseval: J = (1/2π) ∫ dω/(9 + ω²) = (1/2π)(π/3) = 1/6 (o f = e^(−3t)u(t), ∫ e^(−6t) dt).

??? example "Código del problema 18.52"

    === "Python"

        ```python title="problema_18_52.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_52.py"
        ```

    === "Octave"

        ```matlab title="problema_18_52.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_52.m"
        ```

</div>

<div class="problema" id="p18-53" markdown>

**18.53** — J = 3.142

Parseval: J = 2π ∫ f² dt = 2π·2 ∫ e^(−4t) dt de 0 a ∞ = π (F = 4/(4 + ω²)).

??? example "Código del problema 18.53"

    === "Python"

        ```python title="problema_18_53.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_53.py"
        ```

    === "Octave"

        ```matlab title="problema_18_53.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_53.m"
        ```

</div>

<div class="problema" id="p18-54" markdown>

**18.54** — W = 8 J

W = ∫ 16e^(−2t) dt = 8 = (1/π) ∫ 16/(1 + ω²) dω de 0 a ∞.

??? example "Código del problema 18.54"

    === "Python"

        ```python title="problema_18_54.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_54.py"
        ```

    === "Octave"

        ```matlab title="problema_18_54.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_54.m"
        ```

</div>

<div class="problema" id="p18-55" markdown>

**18.55** — F(ω) = $\dfrac{5e^{2}}{1 + j\omega}$; W = 682.5 J

La señal es 5e² e^(−t)u(t), una exponencial que empieza en t = 0 (el escalón no está corrido); |F|² = 25e⁴/(1 + ω²) y W = (1/π) ∫ 25e⁴/(1 + ω²) dω de 0 a ∞ = 25e⁴/2. *Nota: El escalón es u(t): la exponencial ya vale 5e² en el origen. Con u(t − 2) la energía sería 12.5 J.*

??? example "Código del problema 18.55"

    === "Python"

        ```python title="problema_18_55.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_55.py"
        ```

    === "Octave"

        ```matlab title="problema_18_55.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_55.m"
        ```

</div>

<div class="problema" id="p18-56" markdown>

**18.56** — W = 0.03125 J; fracción en |ω| ≤ 2 = 0.8183

W = ∫ t²e^(−4t) dt = 2/4³; |V|² = 1/(4 + ω²)², y (1/π) ∫ dω/(4 + ω²)² de 0 a 2 = (1/16π)(π/4 + ½), así que la fracción es ½ + 1/π.

??? example "Código del problema 18.56"

    === "Python"

        ```python title="problema_18_56.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_56.py"
        ```

    === "Octave"

        ```matlab title="problema_18_56.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_56.m"
        ```

</div>

<div class="problema" id="p18-57" markdown>

**18.57** — W = 2 J; porcentaje en |ω| < 5 = 87.43 %

W = ∫ 4e^(2t) dt de −∞ a 0 = 2; |I|² = 4/(1 + ω²), (1/π) ∫ 4/(1 + ω²) dω de 0 a 5 = (4/π) arctan 5, que es el (2/π) arctan 5 de W.

??? example "Código del problema 18.57"

    === "Python"

        ```python title="problema_18_57.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_57.py"
        ```

    === "Octave"

        ```matlab title="problema_18_57.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_57.m"
        ```

</div>

## Sección 18.7

<div class="problema" id="p18-58" markdown>

**18.58** — portadora = 5000 Hz; banda lateral inferior = 4900 Hz; banda lateral superior = 5100 Hz

ωc = π×10⁴ rad/s (fc = 5 kHz) y ωm = 200π rad/s (fm = 100 Hz); las laterales están en fc ∓ fm. *Nota: En rad/s: 31 416, 30 788 y 32 044. El índice de modulación es 4 (sobremodulación), pero eso no cambia las frecuencias.*

??? example "Código del problema 18.58"

    === "Python"

        ```python title="problema_18_58.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_58.py"
        ```

    === "Octave"

        ```matlab title="problema_18_58.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_58.m"
        ```

</div>

<div class="problema" id="p18-59" markdown>

[![Figura 18.54 del libro](img/cap18/fig-18-54.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-54.png)

**18.59** — vo(t) = $(16e^{-t} - 20e^{-2t} + 4e^{-4t})u(t)$ V

H = Vo/Vi = 5/(2 + jω) − 3/(4 + jω); con Vi = 4/(1 + jω), fracciones parciales de H·Vi. *Nota: Se supone que la respuesta dada es causal, es decir, multiplicada por u(t).*

??? example "Código del problema 18.59"

    === "Python"

        ```python title="problema_18_59.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_59.py"
        ```

    === "Octave"

        ```matlab title="problema_18_59.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_59.m"
        ```

</div>

<div class="problema" id="p18-60" markdown>

[![Figura 18.55 del libro](img/cap18/fig-18-55.png){ align=right width="160" loading="lazy" }](img/cap18/fig-18-55.png)

**18.60** — V(2π) = 1.242∠−41.91° mV; V(4π) = 0.3954∠129.10° mV; v(t) = $1.242\cos(2\pi t - 41.91^\circ) + 0.3954\cos(4\pi t + 129.10^\circ)$ mV

Divisor de corriente: IL = Is/(1 + jω)² y V = jωIL; cada armónica con su ω (fasores de pico); la cd da V = 0 porque el inductor es un cortocircuito.

??? example "Código del problema 18.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_60.cir"
        ```

    === "Python"

        ```python title="problema_18_60.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_60.py"
        ```

    === "Octave"

        ```matlab title="problema_18_60.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_60.m"
        ```

</div>

<div class="problema" id="p18-61" markdown>

**18.61** — Y(ω) = $2X(\omega) + \tfrac{1}{2}\left[X(\omega - \omega_0) + X(\omega + \omega_0)\right]$

Linealidad y propiedad de modulación: cos ω0t·x(t) ⇔ ½[X(ω − ω0) + X(ω + ω0)].

??? example "Código del problema 18.61"

    === "Python"

        ```python title="problema_18_61.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_61.py"
        ```

    === "Octave"

        ```matlab title="problema_18_61.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_61.m"
        ```

</div>

<div class="problema" id="p18-62" markdown>

**18.62** — lateral superior = 10 000.4 a 10 003.5 kHz; lateral inferior = 9996.5 a 9999.6 kHz

Cada componente f de la voz aparece en fc ± f: superior de fc + 0.4 kHz a fc + 3.5 kHz e inferior de fc − 3.5 kHz a fc − 0.4 kHz.

??? example "Código del problema 18.62"

    === "Python"

        ```python title="problema_18_62.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_62.py"
        ```

    === "Octave"

        ```matlab title="problema_18_62.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_62.m"
        ```

</div>

<div class="problema" id="p18-63" markdown>

**18.63** — estaciones = 106

Cada estación ocupa 10 kHz (dos laterales de 5 kHz, la separación de portadoras de la sección 18.7.1): (1600 − 540)/10 = 106. *Nota: Se supone un ancho de 10 kHz por estación, el del texto del capítulo.*

??? example "Código del problema 18.63"

    === "Python"

        ```python title="problema_18_63.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_63.py"
        ```

    === "Octave"

        ```matlab title="problema_18_63.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_63.m"
        ```

</div>

<div class="problema" id="p18-64" markdown>

**18.64** — estaciones = 100

(108 − 88) MHz / 200 kHz = 100.

??? example "Código del problema 18.64"

    === "Python"

        ```python title="problema_18_64.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_64.py"
        ```

    === "Octave"

        ```matlab title="problema_18_64.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_64.m"
        ```

</div>

<div class="problema" id="p18-65" markdown>

**18.65** — tasa de Nyquist = 6800 Hz

fs mínima = 2W = 2·3.4 kHz.

??? example "Código del problema 18.65"

    === "Python"

        ```python title="problema_18_65.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_65.py"
        ```

    === "Octave"

        ```matlab title="problema_18_65.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_65.m"
        ```

</div>

<div class="problema" id="p18-66" markdown>

**18.66** — período máximo de muestreo = $1.111\times 10^{-7}$ s

fs ≥ 2W = 9 MHz, así que Ts ≤ 1/(9 MHz) = 111.1 ns.

??? example "Código del problema 18.66"

    === "Python"

        ```python title="problema_18_66.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_66.py"
        ```

    === "Octave"

        ```matlab title="problema_18_66.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_66.m"
        ```

</div>

<div class="problema" id="p18-67" markdown>

**18.67** — tasa de Nyquist = 200 Hz; período de Nyquist = 0.005 s

senc(Wt) ⇔ (π/W)·[rectángulo |ω| < W]: con W = 200π rad/s la señal llega hasta 100 Hz; fs = 2·100 Hz y Ts = 1/fs. *Nota: Con la convención del libro, senc x = (sen x)/x.*

??? example "Código del problema 18.67"

    === "Python"

        ```python title="problema_18_67.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_67.py"
        ```

    === "Octave"

        ```matlab title="problema_18_67.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_67.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p18-68" markdown>

**18.68** — W = 1250 J; porcentaje = 42.75 %

V = 200/(4 + ω²); W = 2500 ∫ e^(−4|t|) dt = 1250 J; la banda, (1/π) ∫ 40 000/(4 + ω²)² dω entre 1 y 5, da la fracción (2/π)[arctan 2.5 − arctan 0.5 + 10/29 − 2/5]. *Nota: La banda incluye las frecuencias negativas simétricas (1 < |ω| < 5), como es habitual con la energía de una señal real.*

??? example "Código del problema 18.68"

    === "Python"

        ```python title="problema_18_68.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_68.py"
        ```

    === "Octave"

        ```matlab title="problema_18_68.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_68.m"
        ```

</div>

<div class="problema" id="p18-69" markdown>

**18.69** — fracción = 0.2952

|F|² = 400/(16 + ω²); la fracción es ∫ de 0 a 2 sobre ∫ de 0 a ∞ = (¼ arctan ½)/(π/8). *Nota: El filtro ideal deja pasar 0 < |ω| < 2 rad/s.*

??? example "Código del problema 18.69"

    === "Python"

        ```python title="problema_18_69.py"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_69.py"
        ```

    === "Octave"

        ```matlab title="problema_18_69.m"
        --8<-- "src/course/respuestas/cap18/problemas/problema_18_69.m"
        ```

</div>
