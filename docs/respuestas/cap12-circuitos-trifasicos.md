# Respuestas del capítulo 12: Circuitos trifásicos

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap12/soluciones_cap12.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 12.2

<div class="problema" id="p12-1" markdown>

**12.1** — a) Van = 230.9∠−30.00° V; a) Vbn = 230.9∠−150.00° V; a) Vcn = 230.9∠90.00° V; b) Van = 230.9∠30.00° V; b) Vbn = 230.9∠150.00° V; b) Vcn = 230.9∠−90.00° V

Valores rms. |Vp| = 400/√3; en abc Vab adelanta 30° a Van, en acb la atrasa 30°. *Nota: Se toma Vab = 400∠0° V como referencia.*

??? note "Desarrollo del problema 12.1"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_1.md"

??? example "Código del problema 12.1"

    === "Python"

        ```python title="problema_12_1.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_1.py"
        ```

    === "Octave"

        ```matlab title="problema_12_1.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_1.m"
        ```

</div>

<div class="problema" id="p12-2" markdown>

**12.2** — secuencia = acb; Vbn = 160∠150.00° V

Vcn atrasa 120° a Van, así que después de a pasa por su máximo c: secuencia acb; Vbn = Van∠+120°.

??? note "Desarrollo del problema 12.2"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_2.md"

??? example "Código del problema 12.2"

    === "Python"

        ```python title="problema_12_2.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_2.py"
        ```

    === "Octave"

        ```matlab title="problema_12_2.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_2.m"
        ```

</div>

<div class="problema" id="p12-3" markdown>

**12.3** — secuencia = abc; Van = 208∠−110.00° V

Vcn atrasa 120° a Vbn: secuencia abc; Van adelanta 120° a Vbn.

??? note "Desarrollo del problema 12.3"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_3.md"

??? example "Código del problema 12.3"

    === "Python"

        ```python title="problema_12_3.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_3.py"
        ```

    === "Octave"

        ```matlab title="problema_12_3.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_3.m"
        ```

</div>

<div class="problema" id="p12-4" markdown>

[![Esquema del problema 12.4](img/cap12/esquema-problema-12-4.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-4.png)

**12.4** — Ia = 2.887∠−30.00° A; Ib = 2.887∠−150.00° A; Ic = 2.887∠90.00° A

Valores rms. Equivalente por fase: Ia = (200/√3)/(40∠30°). *Nota: Se toma Van como referencia (Van = 115.5∠0° V); con otra referencia todos los ángulos se desplazan lo mismo.*

??? note "Desarrollo del problema 12.4"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_4.md"

??? example "Código del problema 12.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_4.cir"
        ```

    === "Python"

        ```python title="problema_12_4.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_4.py"
        ```

    === "Octave"

        ```matlab title="problema_12_4.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_4.m"
        ```

</div>

<div class="problema" id="p12-5" markdown>

**12.5** — vAB(t) = $259.8\cos(\omega t + 62^\circ)$ V; vBC(t) = $259.8\cos(\omega t - 58^\circ)$ V; vCA(t) = $259.8\cos(\omega t - 178^\circ)$ V

Fasores de pico: VAB = VAN − VBN = 150√3∠62°; amplitudes de pico de 259.8 V.

??? note "Desarrollo del problema 12.5"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_5.md"

??? example "Código del problema 12.5"

    === "Python"

        ```python title="problema_12_5.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_5.py"
        ```

    === "Octave"

        ```matlab title="problema_12_5.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_5.m"
        ```

</div>

## Sección 12.3

<div class="problema" id="p12-6" markdown>

[![Figura 12.41 del libro](img/cap12/fig-12-41.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-41.png)

**12.6** — Ia = 19.68∠−26.57° A; Ib = 19.68∠−146.57° A; Ic = 19.68∠93.43° A; Vab = 381.1∠30.00° V; Vbc = 381.1∠−90.00° V; Vca = 381.1∠150.00° V; VAN = 220 V; VBN = 220∠−120.00° V; VCN = 220∠120.00° V

Valores rms. Equivalente por fase: Ia = 220/(10 + j5); Vab = √3·220∠30°; VAN = Ia·Z.

??? note "Desarrollo del problema 12.6"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_6.md"

??? example "Código del problema 12.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_6.cir"
        ```

    === "Python"

        ```python title="problema_12_6.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_6.py"
        ```

    === "Octave"

        ```matlab title="problema_12_6.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_6.m"
        ```

</div>

<div class="problema" id="p12-7" markdown>

[![Figura 12.42 del libro](img/cap12/fig-12-42.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-42.png)

**12.7** — Ia = 44∠53.13° A; Ib = 44∠−66.87° A; Ic = 44∠173.13° A

Valores rms. Equivalente por fase: Ia = 440/(6 − j8) = 44∠53.13° A.

??? note "Desarrollo del problema 12.7"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_7.md"

??? example "Código del problema 12.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_7.cir"
        ```

    === "Python"

        ```python title="problema_12_7.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_7.py"
        ```

    === "Octave"

        ```matlab title="problema_12_7.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_7.m"
        ```

</div>

<div class="problema" id="p12-8" markdown>

[![Esquema del problema 12.8](img/cap12/esquema-problema-12-8.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-8.png)

**12.8** — Ia = 5.396∠−35.11° A; Ib = 5.396∠−155.11° A; Ic = 5.396∠84.89° A; VAN = 92.84∠19.35° V; VBN = 92.84∠−100.65° V; VCN = 92.84∠139.35° V

Valores rms. Equivalente por fase con la línea en serie: Ia = 100∠20°/(10.6 + j15.2).

??? note "Desarrollo del problema 12.8"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_8.md"

??? example "Código del problema 12.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_8.cir"
        ```

    === "Python"

        ```python title="problema_12_8.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_8.py"
        ```

    === "Octave"

        ```matlab title="problema_12_8.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_8.m"
        ```

</div>

<div class="problema" id="p12-9" markdown>

[![Esquema del problema 12.9](img/cap12/esquema-problema-12-9.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-9.png)

**12.9** — Ia = 4.8∠−36.87° A; Ib = 4.8∠−156.87° A; Ic = 4.8∠83.13° A; In = 0 A

Valores rms. Equivalente por fase: Ia = 120/(20 + j15) = 4.8∠−36.87° A; In = Ia + Ib + Ic = 0.

??? note "Desarrollo del problema 12.9"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_9.md"

??? example "Código del problema 12.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_9.cir"
        ```

    === "Python"

        ```python title="problema_12_9.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_9.py"
        ```

    === "Octave"

        ```matlab title="problema_12_9.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_9.m"
        ```

</div>

<div class="problema" id="p12-10" markdown>

[![Figura 12.43 del libro](img/cap12/fig-12-43.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-43.png)

**12.10** — Ia = 7.641∠20.32° A; Ib = 10∠−120.00° A; Ic = 16.92∠97.38° A; In = 10.78∠90.05° A

Valores rms. Con neutro ideal cada fase es independiente: Ia = 220/(27 − j10), Ib = 220∠−120°/22, Ic = 220∠120°/(12 + j5); In = Ia + Ib + Ic, de N a n por el neutro.

??? note "Desarrollo del problema 12.10"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_10.md"

??? example "Código del problema 12.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_10.cir"
        ```

    === "Python"

        ```python title="problema_12_10.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_10.py"
        ```

    === "Octave"

        ```matlab title="problema_12_10.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_10.m"
        ```

</div>

## Sección 12.4

<div class="problema" id="p12-11" markdown>

[![Figura 12.44 del libro](img/cap12/fig-12-44.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-44.png)

**12.11** — VL = 207.8 V; IL = 99.85 A; Vab = 207.8∠30.00° V; IAB = 57.65∠86.31° A; Ia = 99.85∠56.31° A

Valores rms. Vab = √3·120∠30°, IAB = Vab/Zp, Ia = √3·IAB∠−30°.

??? note "Desarrollo del problema 12.11"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_11.md"

??? example "Código del problema 12.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_11.cir"
        ```

    === "Python"

        ```python title="problema_12_11.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_11.py"
        ```

    === "Octave"

        ```matlab title="problema_12_11.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_11.m"
        ```

</div>

<div class="problema" id="p12-12" markdown>

[![Figura 12.45 del libro](img/cap12/fig-12-45.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-45.png)

**12.12** — Ia = 5.5∠−45.00° A; Ib = 5.5∠−165.00° A; Ic = 5.5∠75.00° A

Valores rms. Delta a estrella: ZΔ/3 = 20∠45° Ω; Ia = 110/(20∠45°) = 5.5∠−45° A.

??? note "Desarrollo del problema 12.12"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_12.md"

??? example "Código del problema 12.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_12.cir"
        ```

    === "Python"

        ```python title="problema_12_12.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_12.py"
        ```

    === "Octave"

        ```matlab title="problema_12_12.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_12.m"
        ```

</div>

<div class="problema" id="p12-13" markdown>

[![Figura 12.46 del libro](img/cap12/fig-12-46.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-46.png)

**12.13** — IL = 20.43 A; Ia = 20.43∠21.80° A; P = 3755 W

Valores rms. Equivalente por fase: Ia = 110/(5 − j2); P = 3·|Ia|²·Re(ZΔ/3).

??? note "Desarrollo del problema 12.13"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_13.md"

??? example "Código del problema 12.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_13.cir"
        ```

    === "Python"

        ```python title="problema_12_13.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_13.py"
        ```

    === "Octave"

        ```matlab title="problema_12_13.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_13.m"
        ```

</div>

<div class="problema" id="p12-14" markdown>

[![Figura 12.47 del libro](img/cap12/fig-12-47.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-47.png)

**12.14** — Ia = 17.65∠−28.07° A; Ib = 17.65∠−148.07° A; Ic = 17.65∠91.93° A; literal: Ia = 12.45∠−84.85° A; literal: Ib = 33.44∠−55.62° A; literal: Ic = 44.72∠116.57° A

Valores rms. Equivalente por fase: Ia = 100/(5 + j2.667); la lectura literal, por nodos. *Nota: La figura tiene dos defectos de dibujo: la fuente de 100∠−120° V tiene el + hacia n (literalmente Vbn = 100∠60°) y la línea b cruza sin puente el conductor que sube de la línea c al vértice C, lo que por la convención del libro sería una unión (b quedaría unida a C y su 1 + j2 Ω entre C y B). Se informan las corrientes del circuito Y-Δ balanceado que pide la sección y, como literal, las de la figura tal como está impresa.*

??? note "Desarrollo del problema 12.14"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_14.md"

??? example "Código del problema 12.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_14.cir"
        ```

    === "Python"

        ```python title="problema_12_14.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_14.py"
        ```

    === "Octave"

        ```matlab title="problema_12_14.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_14.m"
        ```

</div>

<div class="problema" id="p12-15" markdown>

[![Figura 12.48 del libro](img/cap12/fig-12-48.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-48.png)

**12.15** — IL = 13.66 A; Ia = 13.66∠6.78° A

Valores rms. Equivalente por fase: (8 − j10) ∥ (12 + j5) en serie con 1 + j1 Ω. *Nota: Ia toma Van como referencia (0°).*

??? note "Desarrollo del problema 12.15"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_15.md"

??? example "Código del problema 12.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_15.cir"
        ```

    === "Python"

        ```python title="problema_12_15.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_15.py"
        ```

    === "Octave"

        ```matlab title="problema_12_15.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_15.m"
        ```

</div>

<div class="problema" id="p12-16" markdown>

**12.16** — a) Ia = 17.32 A; a) Ib = 17.32∠−120.00° A; a) Ic = 17.32∠120.00° A; b) Z = 11∠−30.00° Ω

Valores rms. ICA = −IAC = 10∠150°, IAB = 10∠30°; cada corriente de línea es √3 veces la de fase, atrasada 30°.

??? note "Desarrollo del problema 12.16"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_16.md"

??? example "Código del problema 12.16"

    === "Python"

        ```python title="problema_12_16.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_16.py"
        ```

    === "Octave"

        ```matlab title="problema_12_16.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_16.m"
        ```

</div>

<div class="problema" id="p12-17" markdown>

**12.17** — IAB = 5.774∠5.00° A; IBC = 5.774∠−115.00° A; ICA = 5.774∠125.00° A

Valores rms. IAB = Ia∠30°/√3 = 5.774∠5° A, en secuencia abc.

??? note "Desarrollo del problema 12.17"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_17.md"

??? example "Código del problema 12.17"

    === "Python"

        ```python title="problema_12_17.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_17.py"
        ```

    === "Octave"

        ```matlab title="problema_12_17.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_17.m"
        ```

</div>

<div class="problema" id="p12-18" markdown>

[![Figura 12.49 del libro](img/cap12/fig-12-49.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-49.png)

**12.18** — IAB = 46.19∠53.13° A; IBC = 46.19∠−66.87° A; ICA = 46.19∠173.13° A

Valores rms. VAB = 692.8∠90° V sobre 15∠36.87° Ω.

??? note "Desarrollo del problema 12.18"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_18.md"

??? example "Código del problema 12.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_18.cir"
        ```

    === "Python"

        ```python title="problema_12_18.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_18.py"
        ```

    === "Octave"

        ```matlab title="problema_12_18.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_18.m"
        ```

</div>

## Sección 12.5

<div class="problema" id="p12-19" markdown>

[![Figura 12.50 del libro](img/cap12/fig-12-50.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-50.png)

**12.19** — IAB = 5.471∠−18.43° A; IBC = 5.471∠−138.43° A; ICA = 5.471∠101.57° A; Ia = 9.476∠−48.43° A; Ib = 9.476∠−168.43° A; Ic = 9.476∠71.57° A

Valores rms. IAB = 173/(30 + j10); Ia = √3·IAB∠−30°.

??? note "Desarrollo del problema 12.19"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_19.md"

??? example "Código del problema 12.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_19.cir"
        ```

    === "Python"

        ```python title="problema_12_19.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_19.py"
        ```

    === "Octave"

        ```matlab title="problema_12_19.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_19.m"
        ```

</div>

<div class="problema" id="p12-20" markdown>

[![Figura 12.51 del libro](img/cap12/fig-12-51.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-51.png)

**12.20** — IAB = 14∠−36.87° A; IBC = 14∠−156.87° A; ICA = 14∠83.13° A; Ia = 24.25∠−66.87° A; Ib = 24.25∠173.13° A; Ic = 24.25∠53.13° A

Valores rms. IAB = 210/(12 + j9); Ia = IAB − ICA = √3·IAB∠−30°.

??? note "Desarrollo del problema 12.20"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_20.md"

??? example "Código del problema 12.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_20.cir"
        ```

    === "Python"

        ```python title="problema_12_20.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_20.py"
        ```

    === "Octave"

        ```matlab title="problema_12_20.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_20.m"
        ```

</div>

<div class="problema" id="p12-21" markdown>

[![Figura 12.52 del libro](img/cap12/fig-12-52.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-52.png)

**12.21** — a) IAC = 17.96∠−98.66° A; b) Ib = 31.11∠171.34° A

Valores rms. VAC = 230∠−60° V; IAC = VAC/(10 + j8); Ib = √3·IBC∠−30°.

??? note "Desarrollo del problema 12.21"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_21.md"

??? example "Código del problema 12.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_21.cir"
        ```

    === "Python"

        ```python title="problema_12_21.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_21.py"
        ```

    === "Octave"

        ```matlab title="problema_12_21.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_21.m"
        ```

</div>

<div class="problema" id="p12-22" markdown>

[![Figura 12.53 del libro](img/cap12/fig-12-53.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-53.png)

**12.22** — Ia = 15.54∠−28.40° A; Ib = 15.54∠−148.40° A; Ic = 15.54∠91.60° A

Valores rms. Equivalente por fase: Van = 208∠−30°/√3; Z = 2 + (4 − j5) ∥ (4 + j6) Ω. *Nota: El enunciado no da ZY y llama ZL = 2 Ω a la impedancia que la figura rotula Zl, la de línea. Se toma ZY = 4 + j6 Ω, el dato del mismo problema en la edición en inglés; sin la estrella (sólo la delta) Ia valdría 15.38 A.*

??? note "Desarrollo del problema 12.22"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_22.md"

??? example "Código del problema 12.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_22.cir"
        ```

    === "Python"

        ```python title="problema_12_22.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_22.py"
        ```

    === "Octave"

        ```matlab title="problema_12_22.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_22.m"
        ```

</div>

<div class="problema" id="p12-23" markdown>

[![Esquema del problema 12.23](img/cap12/esquema-problema-12-23.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-23.png)

**12.23** — a) IL = 13.99 A; b) W1 (línea A) = 0 W; b) W2 (línea C) = 2448 W; b) P = 2448 W

Valores rms. W1 = VL·IL·cos(θ + 30°) = 0 porque θ = 60°; W2 = VL·IL·cos(θ − 30°).

??? note "Desarrollo del problema 12.23"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_23.md"

??? example "Código del problema 12.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_23.cir"
        ```

    === "Python"

        ```python title="problema_12_23.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_23.py"
        ```

    === "Octave"

        ```matlab title="problema_12_23.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_23.m"
        ```

</div>

<div class="problema" id="p12-24" markdown>

[![Esquema del problema 12.24](img/cap12/esquema-problema-12-24.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-24.png)

**12.24** — Ia = 11.24∠−30.98° A; Ib = 11.24∠−150.98° A; Ic = 11.24∠89.02° A; IAB = 6.489∠−0.98° A; IBC = 6.489∠−120.98° A; ICA = 6.489∠119.02° A

Valores rms. Equivalente por fase: Ia = 240.2/(1 + j1 + 20∠30°); IAB = Ia∠30°/√3. *Nota: Las corrientes de fase de la fuente en delta son iguales a las de la carga, por simetría.*

??? note "Desarrollo del problema 12.24"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_24.md"

??? example "Código del problema 12.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_24.cir"
        ```

    === "Python"

        ```python title="problema_12_24.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_24.py"
        ```

    === "Octave"

        ```matlab title="problema_12_24.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_24.m"
        ```

</div>

## Sección 12.6

<div class="problema" id="p12-25" markdown>

[![Figura 12.54 del libro](img/cap12/fig-12-54.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-54.png)

**12.25** — Ia = 17.74∠4.78° A; Ib = 17.74∠−115.22° A; Ic = 17.74∠124.78° A

Valores rms. Estrella equivalente de la fuente y equivalente por fase con Z = 13 − j6 Ω.

??? note "Desarrollo del problema 12.25"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_25.md"

??? example "Código del problema 12.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_25.cir"
        ```

    === "Python"

        ```python title="problema_12_25.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_25.py"
        ```

    === "Octave"

        ```matlab title="problema_12_25.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_25.m"
        ```

</div>

<div class="problema" id="p12-26" markdown>

[![Figura 12.55 del libro](img/cap12/fig-12-55.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-55.png)

**12.26** — IaA = 2.55∠2.01° A; IbB = 2.55∠−117.99° A; IcC = 2.55∠122.01° A

Valores rms. Van = 72.17∠−30° V sobre 28.30∠−32.01° Ω.

??? note "Desarrollo del problema 12.26"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_26.md"

??? example "Código del problema 12.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_26.cir"
        ```

    === "Python"

        ```python title="problema_12_26.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_26.py"
        ```

    === "Octave"

        ```matlab title="problema_12_26.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_26.m"
        ```

</div>

<div class="problema" id="p12-27" markdown>

[![Esquema del problema 12.27](img/cap12/esquema-problema-12-27.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-27.png)

**12.27** — VL carga = 159 V; VAB = 159∠1.68° V

Valores rms. Divisor de tensión por fase: |VAN| = 120.1·|6 + j4|/|8 + j5|; VL = √3·|VAN|.

??? note "Desarrollo del problema 12.27"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_27.md"

??? example "Código del problema 12.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_27.cir"
        ```

    === "Python"

        ```python title="problema_12_27.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_27.py"
        ```

    === "Octave"

        ```matlab title="problema_12_27.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_27.m"
        ```

</div>

<div class="problema" id="p12-28" markdown>

[![Esquema del problema 12.28](img/cap12/esquema-problema-12-28.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-28.png)

**12.28** — Ia = 10.16∠−60.00° A; Ib = −10.16 A; Ic = 10.16∠60.00° A; VAN = 254∠−30.00° V; VBN = 254∠−150.00° V; VCN = 254∠90.00° V

Valores rms. VAN = 254∠−30° V; Ia = VAN/(25∠30°) = 10.16∠−60° A. *Nota: Se toma VAB = 440∠0° V como referencia.*

??? note "Desarrollo del problema 12.28"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_28.md"

??? example "Código del problema 12.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_28.cir"
        ```

    === "Python"

        ```python title="problema_12_28.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_28.py"
        ```

    === "Octave"

        ```matlab title="problema_12_28.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_28.m"
        ```

</div>

## Sección 12.7

<div class="problema" id="p12-29" markdown>

[![Esquema del problema 12.29](img/cap12/esquema-problema-12-29.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-29.png)

**12.29** — S carga = 1733∠41.42° VA

Valores rms. Equivalente por fase; la potencia de la carga excluye la de la línea.

??? note "Desarrollo del problema 12.29"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_29.md"

??? example "Código del problema 12.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_29.cir"
        ```

    === "Python"

        ```python title="problema_12_29.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_29.py"
        ```

    === "Octave"

        ```matlab title="problema_12_29.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_29.m"
        ```

</div>

<div class="problema" id="p12-30" markdown>

[![Figura 12.56 del libro](img/cap12/fig-12-56.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-56.png)

**12.30** — P = 1020 W

Valores rms. P = 3·(208/√3)²·cos 45°/30; el neutro no lleva corriente.

??? note "Desarrollo del problema 12.30"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_30.md"

??? example "Código del problema 12.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_30.cir"
        ```

    === "Python"

        ```python title="problema_12_30.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_30.py"
        ```

    === "Octave"

        ```matlab title="problema_12_30.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_30.m"
        ```

</div>

<div class="problema" id="p12-31" markdown>

[![Esquema del problema 12.31](img/cap12/esquema-problema-12-31.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-31.png)

**12.31** — a) Zp = 7.68∠36.87° Ω; b) IL = 54.13 A; c) C = 0.0002072 F

Valores rms. Zp = VL²/conj(S) por fase; la corriente mínima se logra con fp unitario. *Nota: El capacitor va en paralelo con cada rama de la delta, a la tensión de línea.*

??? note "Desarrollo del problema 12.31"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_31.md"

??? example "Código del problema 12.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_31.cir"
        ```

    === "Python"

        ```python title="problema_12_31.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_31.py"
        ```

    === "Octave"

        ```matlab title="problema_12_31.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_31.m"
        ```

</div>

<div class="problema" id="p12-32" markdown>

[![Esquema del problema 12.32](img/cap12/esquema-problema-12-32.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-32.png)

**12.32** — a) ZY = 1.92∠60.00° Ω; b) Ia = 72.17∠−90.00° A; b) Ib = 72.17∠150.00° A; b) Ic = 72.17∠30.00° A

Valores rms. ZY = Vp²/conj(Sfase) = 1.92∠60° Ω; Ia = 138.6∠−30°/ZY.

??? note "Desarrollo del problema 12.32"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_32.md"

??? example "Código del problema 12.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_32.cir"
        ```

    === "Python"

        ```python title="problema_12_32.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_32.py"
        ```

    === "Octave"

        ```matlab title="problema_12_32.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_32.m"
        ```

</div>

<div class="problema" id="p12-33" markdown>

[![Esquema del problema 12.33](img/cap12/esquema-problema-12-33.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-33.png)

**12.33** — IL = 7.692 A; VL = 360.3 V

Valores rms. En estrella la corriente de línea es la de fase: IL = |S|/(3·Vp).

??? note "Desarrollo del problema 12.33"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_33.md"

??? example "Código del problema 12.33"

    === "Python"

        ```python title="problema_12_33.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_33.py"
        ```

    === "Octave"

        ```matlab title="problema_12_33.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_33.m"
        ```

</div>

<div class="problema" id="p12-34" markdown>

[![Esquema del problema 12.34](img/cap12/esquema-problema-12-34.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-34.png)

**12.34** — IL = 6.732 A; S = 2565∠−57.99° VA

Valores rms. S = 3·|Ia|²·Z: la carga es capacitiva (Q < 0).

??? note "Desarrollo del problema 12.34"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_34.md"

??? example "Código del problema 12.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_34.cir"
        ```

    === "Python"

        ```python title="problema_12_34.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_34.py"
        ```

    === "Octave"

        ```matlab title="problema_12_34.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_34.m"
        ```

</div>

<div class="problema" id="p12-35" markdown>

[![Esquema del problema 12.35](img/cap12/esquema-problema-12-35.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-35.png)

**12.35** — a) IL = 9.109 A; b) S = 3629∠22.17° VA; c) fp = 0.9261

Valores rms. Equivalente por fase con las dos cargas en paralelo; fp = P/|S| (en atraso).

??? note "Desarrollo del problema 12.35"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_35.md"

??? example "Código del problema 12.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_35.cir"
        ```

    === "Python"

        ```python title="problema_12_35.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_35.py"
        ```

    === "Octave"

        ```matlab title="problema_12_35.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_35.m"
        ```

</div>

<div class="problema" id="p12-36" markdown>

[![Esquema del problema 12.36](img/cap12/esquema-problema-12-36.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-36.png)

**12.36** — a) S carga = $1\times 10^{6}$∠41.41° VA; a) S fuente = $1.212\times 10^{6}$∠36.32° VA; b) P línea = $2.268\times 10^{5}$ W; c) VL fuente = 5092 V

Valores rms. Equivalente por fase con Van de la carga como referencia. *Nota: Se toma 4200 V como la tensión de línea en la carga.*

??? note "Desarrollo del problema 12.36"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_36.md"

??? example "Código del problema 12.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_36.cir"
        ```

    === "Python"

        ```python title="problema_12_36.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_36.py"
        ```

    === "Octave"

        ```matlab title="problema_12_36.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_36.m"
        ```

</div>

<div class="problema" id="p12-37" markdown>

[![Esquema del problema 12.37](img/cap12/esquema-problema-12-37.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-37.png)

**12.37** — IL = 55.51 A; ZL = 2.163∠−53.13° Ω

Valores rms. Fp en adelanto: el ángulo de la impedancia es negativo (carga capacitiva).

??? note "Desarrollo del problema 12.37"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_37.md"

??? example "Código del problema 12.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_37.cir"
        ```

    === "Python"

        ```python title="problema_12_37.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_37.py"
        ```

    === "Octave"

        ```matlab title="problema_12_37.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_37.m"
        ```

</div>

<div class="problema" id="p12-38" markdown>

[![Figura 12.57 del libro](img/cap12/fig-12-57.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-57.png)

**12.38** — S carga = 1840∠53.13° VA

Valores rms. Equivalente por fase: la impedancia del neutro no interviene porque In = 0. *Nota: La fuente de 110∠240° V es la de −120°: la terna es abc.*

??? note "Desarrollo del problema 12.38"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_38.md"

??? example "Código del problema 12.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_38.cir"
        ```

    === "Python"

        ```python title="problema_12_38.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_38.py"
        ```

    === "Octave"

        ```matlab title="problema_12_38.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_38.m"
        ```

</div>

<div class="problema" id="p12-39" markdown>

[![Figura 12.58 del libro](img/cap12/fig-12-58.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-58.png)

**12.39** — P carga = 431.1 W

Valores rms. Análisis nodal con la estrella equivalente de la fuente; P = Σ|Ifase|²·Rfase.

??? note "Desarrollo del problema 12.39"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_39.md"

??? example "Código del problema 12.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_39.cir"
        ```

    === "Python"

        ```python title="problema_12_39.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_39.py"
        ```

    === "Octave"

        ```matlab title="problema_12_39.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_39.m"
        ```

</div>

<div class="problema" id="p12-40" markdown>

[![Figura 12.59 del libro](img/cap12/fig-12-59.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-59.png)

**12.40** — P = 1541 W

Valores rms. Equivalente por fase con la delta pasada a estrella.

??? note "Desarrollo del problema 12.40"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_40.md"

??? example "Código del problema 12.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_40.cir"
        ```

    === "Python"

        ```python title="problema_12_40.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_40.py"
        ```

    === "Octave"

        ```matlab title="problema_12_40.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_40.m"
        ```

</div>

<div class="problema" id="p12-41" markdown>

[![Esquema del problema 12.41](img/cap12/esquema-problema-12-41.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-41.png)

**12.41** — IL = 9.021 A

Valores rms. IL = P/(√3·VL·fp).

??? note "Desarrollo del problema 12.41"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_41.md"

??? example "Código del problema 12.41"

    === "Python"

        ```python title="problema_12_41.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_41.py"
        ```

    === "Octave"

        ```matlab title="problema_12_41.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_41.m"
        ```

</div>

<div class="problema" id="p12-42" markdown>

[![Esquema del problema 12.42](img/cap12/esquema-problema-12-42.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-42.png)

**12.42** — IL = 8.944 A; VL = 774.6 V

Valores rms. Sólo la parte resistiva absorbe potencia: P = 3·IL²·R.

??? note "Desarrollo del problema 12.42"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_42.md"

??? example "Código del problema 12.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_42.cir"
        ```

    === "Python"

        ```python title="problema_12_42.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_42.py"
        ```

    === "Octave"

        ```matlab title="problema_12_42.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_42.m"
        ```

</div>

<div class="problema" id="p12-43" markdown>

[![Figura 12.48 del libro](img/cap12/fig-12-48.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-48.png)

**12.43** — S cargas = 4523∠−14.68° VA

Valores rms. Equivalente por fase de 12.15; S = 3·|Ia|²·Zcargas.

??? note "Desarrollo del problema 12.43"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_43.md"

??? example "Código del problema 12.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_43.cir"
        ```

    === "Python"

        ```python title="problema_12_43.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_43.py"
        ```

    === "Octave"

        ```matlab title="problema_12_43.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_43.m"
        ```

</div>

<div class="problema" id="p12-44" markdown>

[![Esquema del problema 12.44](img/cap12/esquema-problema-12-44.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-44.png)

**12.44** — VL fuente = 375.4 V; fp fuente = 0.7344

Valores rms. Equivalente por fase; fp en atraso (la fuente entrega Q > 0).

??? note "Desarrollo del problema 12.44"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_44.md"

??? example "Código del problema 12.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_44.cir"
        ```

    === "Python"

        ```python title="problema_12_44.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_44.py"
        ```

    === "Octave"

        ```matlab title="problema_12_44.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_44.m"
        ```

</div>

<div class="problema" id="p12-45" markdown>

[![Esquema del problema 12.45](img/cap12/esquema-problema-12-45.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-45.png)

**12.45** — IL = 834 A; VL generador = 3363 V

Valores rms. Equivalente por fase con VAN de la carga como referencia. *Nota: Con 834 A la caída en la línea es mayor que la tensión de la carga; el resultado es correcto para los datos, aunque no sería un sistema realista.*

??? note "Desarrollo del problema 12.45"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_45.md"

??? example "Código del problema 12.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_45.cir"
        ```

    === "Python"

        ```python title="problema_12_45.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_45.py"
        ```

    === "Octave"

        ```matlab title="problema_12_45.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_45.m"
        ```

</div>

<div class="problema" id="p12-46" markdown>

[![Esquema del problema 12.46](img/cap12/esquema-problema-12-46a.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-46a.png) [![Esquema del problema 12.46](img/cap12/esquema-problema-12-46b.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-46b.png)

**12.46** — P estrella = 121 W; P delta = 363 W; mayor = delta (3 veces la de la estrella)

Valores rms. P = 3·V²/R con la tensión aplicada a cada resistencia.

??? note "Desarrollo del problema 12.46"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_46.md"

??? example "Código del problema 12.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_46.cir"
        ```

    === "Python"

        ```python title="problema_12_46.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_46.py"
        ```

    === "Octave"

        ```matlab title="problema_12_46.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_46.m"
        ```

</div>

<div class="problema" id="p12-47" markdown>

[![Esquema del problema 12.47](img/cap12/esquema-problema-12-47.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-47.png)

**12.47** — S = $9.367\times 10^{5}$∠3.45° VA; IL = 39.19 A; fp = 0.9982

Valores rms. Suma de potencias complejas; el fp resulta en atraso (Q > 0).

??? note "Desarrollo del problema 12.47"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_47.md"

??? example "Código del problema 12.47"

    === "Python"

        ```python title="problema_12_47.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_47.py"
        ```

    === "Octave"

        ```matlab title="problema_12_47.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_47.m"
        ```

</div>

<div class="problema" id="p12-48" markdown>

[![Esquema del problema 12.48](img/cap12/esquema-problema-12-48.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-48.png)

**12.48** — a) IaA = 24.34∠−12.65° A; a) IbB = 10.81∠−142.62° A; a) IcC = 19.27∠141.90° A; b) S fuente = $1.24\times 10^{4}$∠2.55° VA

Valores rms. Análisis nodal (las impedancias de línea en serie con la delta desbalanceada).

??? note "Desarrollo del problema 12.48"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_48.md"

??? example "Código del problema 12.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_48.cir"
        ```

    === "Python"

        ```python title="problema_12_48.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_48.py"
        ```

    === "Octave"

        ```matlab title="problema_12_48.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_48.m"
        ```

</div>

<div class="problema" id="p12-49" markdown>

[![Esquema del problema 12.49](img/cap12/esquema-problema-12-49a.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-49a.png) [![Esquema del problema 12.49](img/cap12/esquema-problema-12-49b.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-49b.png)

**12.49** — a) P delta = 5808 W; b) P estrella = 1936 W

Valores rms. Potencia de cada rama |V/Z|²·R; la delta absorbe el triple.

??? note "Desarrollo del problema 12.49"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_49.md"

??? example "Código del problema 12.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_49.cir"
        ```

    === "Python"

        ```python title="problema_12_49.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_49.py"
        ```

    === "Octave"

        ```matlab title="problema_12_49.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_49.m"
        ```

</div>

<div class="problema" id="p12-50" markdown>

[![Esquema del problema 12.50](img/cap12/esquema-problema-12-50.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-50.png)

**12.50** — S2 = 6648∠74.29° VA; Z2 = 8.664∠74.29° Ω

Valores rms. Diferencia de potencias complejas; Z = Vp²/conj(S) por fase.

??? note "Desarrollo del problema 12.50"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_50.md"

??? example "Código del problema 12.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_50.cir"
        ```

    === "Python"

        ```python title="problema_12_50.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_50.py"
        ```

    === "Octave"

        ```matlab title="problema_12_50.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_50.m"
        ```

</div>

## Sección 12.8

<div class="problema" id="p12-51" markdown>

[![Figura 12.60 del libro](img/cap12/fig-12-60.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-60.png)

**12.51** — a) IAB = 24∠−36.87° A; a) IBC = 50.62∠147.65° A; a) ICA = 24∠−120.00° A; b) IaA = 31.85∠11.57° A; b) IbB = 74.57∠146.19° A; b) IcC = 56.9∠−57.28° A

Valores rms. Ley de Ohm en cada rama de la delta y LCK en A, B y C. *Nota: Por las polaridades de la figura, Vbc = 240∠120° V y Vca = 240∠−120° V: la fuente está en secuencia acb.*

??? note "Desarrollo del problema 12.51"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_51.md"

??? example "Código del problema 12.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_51.cir"
        ```

    === "Python"

        ```python title="problema_12_51.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_51.py"
        ```

    === "Octave"

        ```matlab title="problema_12_51.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_51.m"
        ```

</div>

<div class="problema" id="p12-52" markdown>

[![Esquema del problema 12.52](img/cap12/esquema-problema-12-52.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-52.png)

**12.52** — Ia = 6∠60.00° A; Ib = 4 A; Ic = 3∠−150.00° A; In = 5.748∠40.02° A

Valores rms. Ia = Van/ZAN, etc.; In = Ia + Ib + Ic, de N a n por el neutro.

??? note "Desarrollo del problema 12.52"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_52.md"

??? example "Código del problema 12.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_52.cir"
        ```

    === "Python"

        ```python title="problema_12_52.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_52.py"
        ```

    === "Octave"

        ```matlab title="problema_12_52.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_52.m"
        ```

</div>

<div class="problema" id="p12-53" markdown>

[![Figura 12.61 del libro](img/cap12/fig-12-61.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-61.png)

**12.53** — a) Ia = 3.417∠−66.36° A; a) Ib = 1.417∠−123.55° A; a) Ic = 4.351∠97.76° A; b) P = 1635 W; b) S = 2009∠35.54° VA; VNn = 155.3∠−118.06° V; con 100 Ω resistivo: a) Ia = 2.69∠4.72° A; con 100 Ω resistivo: a) Ib = 3.454∠−116.33° A; con 100 Ω resistivo: a) Ic = 3.096∠111.79° A; con 100 Ω resistivo: b) P = 2206 W

Valores rms. Millman para el neutro flotante de la carga; S = Σ|I|²·Z. *Nota: La rama de la fase a está dibujada como una bobina pero rotulada 100 Ω, sin j, así que admite dos lecturas. La respuesta principal sigue el símbolo y la toma como una reactancia inductiva j100 Ω; los valores marcados «con 100 Ω resistivo» siguen el rótulo y la toman como un resistor de 100 Ω.*

??? note "Desarrollo del problema 12.53"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_53.md"

??? example "Código del problema 12.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_53.cir"
        ```

    === "Python"

        ```python title="problema_12_53.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_53.py"
        ```

    === "Octave"

        ```matlab title="problema_12_53.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_53.m"
        ```

</div>

<div class="problema" id="p12-54" markdown>

[![Esquema del problema 12.54](img/cap12/esquema-problema-12-54.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-54.png)

**12.54** — Ia = 2.625 A; Ib = 1.941∠−176.31° A; Ic = 2.625∠30.00° A; S = 1182∠48.88° VA

Valores rms. Cada fase con su tensión de fase; S = Σ Vfase·conj(I).

??? note "Desarrollo del problema 12.54"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_54.md"

??? example "Código del problema 12.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_54.cir"
        ```

    === "Python"

        ```python title="problema_12_54.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_54.py"
        ```

    === "Octave"

        ```matlab title="problema_12_54.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_54.m"
        ```

</div>

<div class="problema" id="p12-55" markdown>

[![Figura 12.62 del libro](img/cap12/fig-12-62.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-62.png)

**12.55** — IAB = 9.6∠−90.00° A; IBC = 8∠−150.00° A; ICA = 6∠120.00° A; S = 4503∠46.45° VA

Valores rms. Ley de Ohm en cada rama de la delta. *Nota: Se toma VAB = 240∠0° V como referencia; S no depende de esa elección.*

??? note "Desarrollo del problema 12.55"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_55.md"

??? example "Código del problema 12.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_55.cir"
        ```

    === "Python"

        ```python title="problema_12_55.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_55.py"
        ```

    === "Octave"

        ```matlab title="problema_12_55.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_55.m"
        ```

</div>

<div class="problema" id="p12-56" markdown>

[![Figura 12.63 del libro](img/cap12/fig-12-63.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-63.png)

**12.56** — a) Ia = 132∠30.00° A; a) Ib = 47.22∠143.79° A; a) Ic = 120.9∠−129.06° A; b) P = $2.904\times 10^{4}$ W; c) S fuente = $6.494\times 10^{4}$∠−63.43° VA

Valores rms. Vab = 762.1∠30° V; corrientes de fase por ley de Ohm y de línea por LCK.

??? note "Desarrollo del problema 12.56"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_56.md"

??? example "Código del problema 12.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_56.cir"
        ```

    === "Python"

        ```python title="problema_12_56.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_56.py"
        ```

    === "Octave"

        ```matlab title="problema_12_56.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_56.m"
        ```

</div>

<div class="problema" id="p12-57" markdown>

[![Figura 12.64 del libro](img/cap12/fig-12-64.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-64.png)

**12.57** — Ia = 1.959∠−18.10° A; Ib = 1.466∠−130.55° A; Ic = 1.947∠117.82° A; VNn = 82.35∠−147.37° V

Valores rms. Millman para el neutro flotante; las tres corrientes suman cero.

??? note "Desarrollo del problema 12.57"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_57.md"

??? example "Código del problema 12.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_57.cir"
        ```

    === "Python"

        ```python title="problema_12_57.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_57.py"
        ```

    === "Octave"

        ```matlab title="problema_12_57.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_57.m"
        ```

</div>

## Sección 12.9

<div class="problema" id="p12-58" markdown>

[![Figura 12.43 del libro](img/cap12/fig-12-43.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-43.png)

**12.58** — Ia = 7.641∠20.32° A; Ib = 10∠−120.00° A; Ic = 16.92∠97.38° A; In = 10.78∠90.05° A

Valores rms. Red completa por análisis nodal y simulación .ac de ngspice (en las pruebas); coincide con la solución por fases de 12.10.

??? note "Desarrollo del problema 12.58"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_58.md"

??? example "Código del problema 12.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_58.cir"
        ```

    === "Python"

        ```python title="problema_12_58.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_58.py"
        ```

    === "Octave"

        ```matlab title="problema_12_58.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_58.m"
        ```

</div>

<div class="problema" id="p12-59" markdown>

[![Figura 12.65 del libro](img/cap12/fig-12-65.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-65.png)

**12.59** — VAN = 220.6∠−34.56° V; VBN = 214.1∠−81.49° V; VCN = 49.91∠−50.59° V

Valores rms. ZA = −j13.26 Ω, ZB = 40 Ω, ZC = j3.770 Ω; Millman y simulación .ac a 60 Hz. *Nota: La rama C está dibujada como bobina pero rotulada 10 mF; se toma 10 mH. Si fuera un capacitor de 10 mF, |VAN|, |VBN| y |VCN| valdrían 170.8, 171.5 y 2.486 V.*

??? note "Desarrollo del problema 12.59"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_59.md"

??? example "Código del problema 12.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_59.cir"
        ```

    === "Python"

        ```python title="problema_12_59.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_59.py"
        ```

    === "Octave"

        ```matlab title="problema_12_59.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_59.m"
        ```

</div>

<div class="problema" id="p12-60" markdown>

[![Figura 12.66 del libro](img/cap12/fig-12-66.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-66.png)

**12.60** — Io = 19.53∠−15.17° A

Valores rms. Análisis nodal y simulación .ac de ngspice (en las pruebas).

??? note "Desarrollo del problema 12.60"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_60.md"

??? example "Código del problema 12.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_60.cir"
        ```

    === "Python"

        ```python title="problema_12_60.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_60.py"
        ```

    === "Octave"

        ```matlab title="problema_12_60.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_60.m"
        ```

</div>

<div class="problema" id="p12-61" markdown>

[![Figura 12.67 del libro](img/cap12/fig-12-67.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-67.png)

**12.61** — IaA = 11.14∠36.99° A; VBN = 230.8∠−133.40° V

Valores rms. Equivalente por fase: −j12 ∥ (10 + j15) en serie con 4 + j3 Ω.

??? note "Desarrollo del problema 12.61"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_61.md"

??? example "Código del problema 12.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_61.cir"
        ```

    === "Python"

        ```python title="problema_12_61.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_61.py"
        ```

    === "Octave"

        ```matlab title="problema_12_61.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_61.m"
        ```

</div>

<div class="problema" id="p12-62" markdown>

[![Figura 12.68 del libro](img/cap12/fig-12-68.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-68.png)

**12.62** — Iab = 3.432∠−46.31° A; IbB = 10.39∠−78.40° A

Valores rms. Análisis nodal con la estrella equivalente y simulación .ac de la delta a 60 Hz. *Nota: Iab es la corriente que recorre la fuente Vab de a hacia b; con fuentes ideales sólo queda fijada si las tres fuentes tienen la misma impedancia interna (en la simulación, 1 mΩ cada una).*

??? note "Desarrollo del problema 12.62"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_62.md"

??? example "Código del problema 12.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_62.cir"
        ```

    === "Python"

        ```python title="problema_12_62.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_62.py"
        ```

    === "Octave"

        ```matlab title="problema_12_62.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_62.m"
        ```

</div>

<div class="problema" id="p12-63" markdown>

[![Figura 12.69 del libro](img/cap12/fig-12-69.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-69.png)

**12.63** — IaA = 18.67∠−21.10° A; IAC = 12.38∠−35.95° A

Valores rms. Análisis nodal y simulación .ac de ngspice (en las pruebas). *Nota: La figura rotula Z1 a las impedancias de línea; se leen como Zl = 2 + j1 Ω, el dato del enunciado, y Z1 = 40 + j20 Ω es sólo la rama AB.*

??? note "Desarrollo del problema 12.63"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_63.md"

??? example "Código del problema 12.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_63.cir"
        ```

    === "Python"

        ```python title="problema_12_63.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_63.py"
        ```

    === "Octave"

        ```matlab title="problema_12_63.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_63.m"
        ```

</div>

<div class="problema" id="p12-64" markdown>

[![Figura 12.58 del libro](img/cap12/fig-12-58.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-58.png)

**12.64** — IaA = 6.682∠−38.33° A; IbB = 7.296∠−141.22° A; IcC = 8.725∠87.07° A; IAB = 4.54∠34.18° A; IBC = 2.795∠−133.75° A; ICA = 6.857∠102.51° A

Valores rms. Análisis nodal con la estrella equivalente; la simulación usa la delta de fuentes.

??? note "Desarrollo del problema 12.64"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_64.md"

??? example "Código del problema 12.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_64.cir"
        ```

    === "Python"

        ```python title="problema_12_64.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_64.py"
        ```

    === "Octave"

        ```matlab title="problema_12_64.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_64.m"
        ```

</div>

<div class="problema" id="p12-65" markdown>

[![Figura 12.70 del libro](img/cap12/fig-12-70.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-70.png)

**12.65** — IaA = 11.4∠8.67° A; IbB = 11.4∠−111.33° A; IcC = 11.4∠128.67° A

Valores rms. Equivalente por fase con la fuente y la carga en estrella.

??? note "Desarrollo del problema 12.65"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_65.md"

??? example "Código del problema 12.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_65.cir"
        ```

    === "Python"

        ```python title="problema_12_65.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_65.py"
        ```

    === "Octave"

        ```matlab title="problema_12_65.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_65.m"
        ```

</div>

## Sección 12.10

<div class="problema" id="p12-66" markdown>

[![Figura 12.71 del libro](img/cap12/fig-12-71.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-71.png)

**12.66** — a) Vp = 120.1 V; b) I1 = 2.502 A; b) I2 = 3.002∠−120.00° A; b) I3 = 2.001∠120.00° A; b) In = 0.8667∠90.00° A; c) W1 = 300.4 W; c) W2 = 360.5 W; c) W3 = 240.4 W; d) P = 901.3 W

Valores rms. Ley de Ohm por fase con V1n = 120.1∠0° V (abc); cada lectura es Vp²/R. *Nota: In se cuenta en el sentido de su flecha, hacia la carga: In = −(I1 + I2 + I3).*

??? note "Desarrollo del problema 12.66"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_66.md"

??? example "Código del problema 12.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_66.cir"
        ```

    === "Python"

        ```python title="problema_12_66.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_66.py"
        ```

    === "Octave"

        ```matlab title="problema_12_66.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_66.m"
        ```

</div>

<div class="problema" id="p12-67" markdown>

[![Figura 12.72 del libro](img/cap12/fig-12-72.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-72.png)

**12.67** — a) Wa = $9.767\times 10^{4}$ W; a) Wb = $8.867\times 10^{4}$ W; a) Wc = $8.267\times 10^{4}$ W; b) In = 109∠−23.41° A

Valores rms. Motor: 221 kW repartidos en tres; In = Σ P/Vfase de los focos (fp 1), de la carga a la fuente.

??? note "Desarrollo del problema 12.67"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_67.md"

??? example "Código del problema 12.67"

    === "Python"

        ```python title="problema_12_67.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_67.py"
        ```

    === "Octave"

        ```matlab title="problema_12_67.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_67.m"
        ```

</div>

<div class="problema" id="p12-68" markdown>

[![Esquema del problema 12.68](img/cap12/esquema-problema-12-68.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-68.png)

**12.68** — a) |S| = 4801 VA; b) fp = 0.9373; c) Ip = 8.4 A; d) Vp = 190.5 V

Valores rms. Relaciones de la conexión en estrella.

??? note "Desarrollo del problema 12.68"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_68.md"

??? example "Código del problema 12.68"

    === "Python"

        ```python title="problema_12_68.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_68.py"
        ```

    === "Octave"

        ```matlab title="problema_12_68.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_68.m"
        ```

</div>

<div class="problema" id="p12-69" markdown>

[![Esquema del problema 12.69](img/cap12/esquema-problema-12-69.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-69.png)

**12.69** — IL = 94.31 A; S cargas = $3.398\times 10^{4}$∠32.05° VA; S fuente = $3.961\times 10^{4}$∠−4.81° VA

Valores rms. Suma de potencias complejas; la de la fuente incluye la línea.

??? note "Desarrollo del problema 12.69"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_69.md"

??? example "Código del problema 12.69"

    === "Python"

        ```python title="problema_12_69.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_69.py"
        ```

    === "Octave"

        ```matlab title="problema_12_69.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_69.m"
        ```

</div>

<div class="problema" id="p12-70" markdown>

[![Esquema del problema 12.70](img/cap12/esquema-problema-12-70.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-70.png)

**12.70** — P = 800 W; Q = −2771 var; fp = 0.2774; Zp = 23.09∠−73.90° Ω

Valores rms. Método de los dos wattímetros: P = P1 + P2, Q = √3(P2 − P1); Zp = (240/√3)/6∠θ. *Nota: El enunciado da P1 = 1200 Ω; un wattímetro mide potencia, así que se lee 1200 W. Con P1 > P2 la fórmula da θ = −73.90°, una carga capacitiva (fp en adelanto); un motor es inductivo, así que probablemente las lecturas están intercambiadas y la impedancia sería 23.09∠73.90° Ω con fp 0.2774 en atraso. Los datos no son del todo coherentes: P/(√3·VL·IL) = 0.3208, no 0.2774.*

??? note "Desarrollo del problema 12.70"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_70.md"

??? example "Código del problema 12.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_70.cir"
        ```

    === "Python"

        ```python title="problema_12_70.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_70.py"
        ```

    === "Octave"

        ```matlab title="problema_12_70.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_70.m"
        ```

</div>

<div class="problema" id="p12-71" markdown>

[![Figura 12.73 del libro](img/cap12/fig-12-73.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-73.png)

**12.71** — a) W1 = 2591 W; a) W2 = 4808 W; b) |S| = 7451 VA; S = 7451∠−6.81° VA

Valores rms. Ley de Ohm en la delta, LCK en los vértices; W1 + W2 = P total aunque la carga esté desbalanceada.

??? note "Desarrollo del problema 12.71"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_71.md"

??? example "Código del problema 12.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_71.cir"
        ```

    === "Python"

        ```python title="problema_12_71.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_71.py"
        ```

    === "Octave"

        ```matlab title="problema_12_71.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_71.m"
        ```

</div>

<div class="problema" id="p12-72" markdown>

[![Figura 12.44 del libro](img/cap12/fig-12-44.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-44.png)

**12.72** — W1 = $1.86\times 10^{4}$ W; W2 = 1336 W; P = $1.994\times 10^{4}$ W

Valores rms. θ = −56.31° (capacitiva): W1 = VL·IL·cos(θ + 30°), W2 = VL·IL·cos(θ − 30°). *Nota: W1 tiene la bobina de corriente en la línea a y la de tensión entre a y b; W2, la de corriente en c y la de tensión entre c y b.*

??? note "Desarrollo del problema 12.72"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_72.md"

??? example "Código del problema 12.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_72.cir"
        ```

    === "Python"

        ```python title="problema_12_72.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_72.py"
        ```

    === "Octave"

        ```matlab title="problema_12_72.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_72.m"
        ```

</div>

<div class="problema" id="p12-73" markdown>

[![Figura 12.74 del libro](img/cap12/fig-12-74.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-74.png)

**12.73** — W1 = 2360 W; W2 = −632.5 W; P = 1728 W

Valores rms. Las tres tensiones de línea valen 240 V (la delta está balanceada); corrientes de línea por LCK. *Nota: El conductor de las bobinas de tensión cruza sin puente la línea común: por la convención del libro es una unión, y cada bobina queda entre su línea y la común.*

??? note "Desarrollo del problema 12.73"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_73.md"

??? example "Código del problema 12.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_73.cir"
        ```

    === "Python"

        ```python title="problema_12_73.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_73.py"
        ```

    === "Octave"

        ```matlab title="problema_12_73.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_73.m"
        ```

</div>

<div class="problema" id="p12-74" markdown>

[![Figura 12.75 del libro](img/cap12/fig-12-75.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-75.png)

**12.74** — W1 = 205.2 W; W2 = 371.7 W; P = 576.9 W

Valores rms. Millman para el centro de la estrella; las lecturas suman 3·Vp²·R/|Z|². *Nota: Como en 12.73, el cruce sin puente une las bobinas de tensión a la línea común.*

??? note "Desarrollo del problema 12.74"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_74.md"

??? example "Código del problema 12.74"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_74.cir"
        ```

    === "Python"

        ```python title="problema_12_74.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_74.py"
        ```

    === "Octave"

        ```matlab title="problema_12_74.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_74.m"
        ```

</div>

<div class="problema" id="p12-75" markdown>

**12.75** — a) I = 0.02 A; b) I = 0.2 A

I = V/R; la de b) es un valor rms.

??? note "Desarrollo del problema 12.75"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_75.md"

??? example "Código del problema 12.75"

    === "Python"

        ```python title="problema_12_75.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_75.py"
        ```

    === "Octave"

        ```matlab title="problema_12_75.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_75.m"
        ```

</div>

<div class="problema" id="p12-76" markdown>

**12.76** — pérdidas (120 V)/(240 V) = 4

I = P/V, así que I²R = P²R/V²: a la mitad de tensión, el doble de corriente y cuatro veces las pérdidas. *Nota: Se supone la misma resistencia R del cableado y del aparato en los dos casos.*

??? note "Desarrollo del problema 12.76"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_76.md"

??? example "Código del problema 12.76"

    === "Python"

        ```python title="problema_12_76.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_76.py"
        ```

    === "Octave"

        ```matlab title="problema_12_76.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_76.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p12-77" markdown>

[![Esquema del problema 12.77](img/cap12/esquema-problema-12-77.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-77.png)

**12.77** — P generador = 3060 W; pérdidas generador = 320 W

Balance de potencia activa: 3060 W = 2500 W + 240 W + pérdidas.

??? note "Desarrollo del problema 12.77"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_77.md"

??? example "Código del problema 12.77"

    === "Python"

        ```python title="problema_12_77.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_77.py"
        ```

    === "Octave"

        ```matlab title="problema_12_77.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_77.m"
        ```

</div>

<div class="problema" id="p12-78" markdown>

[![Esquema del problema 12.78](img/cap12/esquema-problema-12-78.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-78.png)

**12.78** — Qc por fase = 4948 var; C = 0.0002034 F

Valores rms. Corrección del fp por fase, con el capacitor a Vp = 254 V.

??? note "Desarrollo del problema 12.78"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_78.md"

??? example "Código del problema 12.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_78.cir"
        ```

    === "Python"

        ```python title="problema_12_78.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_78.py"
        ```

    === "Octave"

        ```matlab title="problema_12_78.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_78.m"
        ```

</div>

<div class="problema" id="p12-79" markdown>

[![Esquema del problema 12.79](img/cap12/esquema-problema-12-79.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-79.png)

**12.79** — Ia = 17.15∠−19.65° A; Ib = 17.15∠−139.65° A; Ic = 17.15∠100.35° A; VAN = 223∠2.97° V; VBN = 223∠−117.03° V; VCN = 223∠122.97° V

Valores rms. Equivalente por fase.

??? note "Desarrollo del problema 12.79"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_79.md"

??? example "Código del problema 12.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_79.cir"
        ```

    === "Python"

        ```python title="problema_12_79.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_79.py"
        ```

    === "Octave"

        ```matlab title="problema_12_79.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_79.m"
        ```

</div>

<div class="problema" id="p12-80" markdown>

[![Esquema del problema 12.80](img/cap12/esquema-problema-12-80.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-80.png)

**12.80** — S2 = $2.562\times 10^{4}$∠63.57° VA; |S2| = $2.562\times 10^{4}$ VA; fp2 = 0.4451

Valores rms. Diferencia de potencias complejas; fp2 en atraso (Q2 > 0).

??? note "Desarrollo del problema 12.80"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_80.md"

??? example "Código del problema 12.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_80.cir"
        ```

    === "Python"

        ```python title="problema_12_80.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_80.py"
        ```

    === "Octave"

        ```matlab title="problema_12_80.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_80.m"
        ```

</div>

<div class="problema" id="p12-81" markdown>

[![Esquema del problema 12.81](img/cap12/esquema-problema-12-81.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-81.png)

**12.81** — S cargas = $4.512\times 10^{5}$∠21.45° VA; VL fuente = 516 V

Valores rms. Equivalente por fase con VAN de las cargas como referencia.

??? note "Desarrollo del problema 12.81"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_81.md"

??? example "Código del problema 12.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_81.cir"
        ```

    === "Python"

        ```python title="problema_12_81.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_81.py"
        ```

    === "Octave"

        ```matlab title="problema_12_81.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_81.m"
        ```

</div>

<div class="problema" id="p12-82" markdown>

[![Esquema del problema 12.82](img/cap12/esquema-problema-12-82.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-82.png)

**12.82** — VL fuente = 6745 V; S cargas = $1.749\times 10^{6}$∠38.25° VA

Valores rms. Suma de las potencias de las dos cargas y equivalente por fase de la línea.

??? note "Desarrollo del problema 12.82"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_82.md"

??? example "Código del problema 12.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_82.cir"
        ```

    === "Python"

        ```python title="problema_12_82.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_82.py"
        ```

    === "Octave"

        ```matlab title="problema_12_82.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_82.m"
        ```

</div>

<div class="problema" id="p12-83" markdown>

[![Esquema del problema 12.83](img/cap12/esquema-problema-12-83.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-83.png)

**12.83** — S = $1.981\times 10^{5}$∠28.41° VA; IL = 238.3 A

Valores rms. La potencia de entrada del motor es la de salida sobre el rendimiento.

??? note "Desarrollo del problema 12.83"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_83.md"

??? example "Código del problema 12.83"

    === "Python"

        ```python title="problema_12_83.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_83.py"
        ```

    === "Octave"

        ```matlab title="problema_12_83.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_83.m"
        ```

</div>

<div class="problema" id="p12-84" markdown>

[![Figura 12.76 del libro](img/cap12/fig-12-76.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-76.png)

**12.84** — Ia = 1.736∠−3.29° A; Ib = 5.825∠−120.98° A; Ic = 7.827∠92.27° A; In = 3.149∠−60.00° A

Valores rms. Superposición de las corrientes de cada carga a partir de su potencia compleja. *Nota: In se cuenta en el sentido de su flecha, hacia las cargas: es la corriente de los focos cambiada de signo.*

??? note "Desarrollo del problema 12.84"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_84.md"

??? example "Código del problema 12.84"

    === "Python"

        ```python title="problema_12_84.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_84.py"
        ```

    === "Octave"

        ```matlab title="problema_12_84.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_84.m"
        ```

</div>

<div class="problema" id="p12-85" markdown>

[![Esquema del problema 12.85](img/cap12/esquema-problema-12-85.png){ align=right width="160" loading="lazy" }](img/cap12/esquema-problema-12-85.png)

**12.85** — R por fase = 2.133 Ω; IL = 64.95 A

Valores rms. Tres resistencias iguales en estrella, 9 kW cada una. *Nota: Es un diseño posible: también sirven varios elementos por fase siempre que cada fase sume la misma resistencia.*

??? note "Desarrollo del problema 12.85"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_85.md"

??? example "Código del problema 12.85"

    === "Python"

        ```python title="problema_12_85.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_85.py"
        ```

    === "Octave"

        ```matlab title="problema_12_85.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_85.m"
        ```

</div>

<div class="problema" id="p12-86" markdown>

[![Figura 12.77 del libro](img/cap12/fig-12-77.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-77.png)

**12.86** — IaA = 4.869∠3.67° A; IbB = 7.149∠166.90° A; InN = 2.856∠−42.55° A

Valores rms. Análisis nodal; las tres corrientes suman cero.

??? note "Desarrollo del problema 12.86"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_86.md"

??? example "Código del problema 12.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_86.cir"
        ```

    === "Python"

        ```python title="problema_12_86.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_86.py"
        ```

    === "Octave"

        ```matlab title="problema_12_86.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_86.m"
        ```

</div>

<div class="problema" id="p12-87" markdown>

[![Figura 12.78 del libro](img/cap12/fig-12-78.png){ align=right width="160" loading="lazy" }](img/cap12/fig-12-78.png)

**12.87** — In = 1.449∠−176.60° A; S1 = 1440∠29.62° VA; S2 = 1303∠33.61° VA

Valores rms. Análisis nodal y simulación .ac de ngspice (en las pruebas). *Nota: In va del punto medio de las fuentes hacia las cargas por el neutro.*

??? note "Desarrollo del problema 12.87"

    --8<-- "src/course/respuestas/cap12/desarrollo/problema_12_87.md"

??? example "Código del problema 12.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_87.cir"
        ```

    === "Python"

        ```python title="problema_12_87.py"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_87.py"
        ```

    === "Octave"

        ```matlab title="problema_12_87.m"
        --8<-- "src/course/respuestas/cap12/problemas/problema_12_87.m"
        ```

</div>
