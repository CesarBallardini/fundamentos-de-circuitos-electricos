*Planteo.*
Se conoce la carga $q(t)$ que atraviesa un elemento en cinco casos y se pide la corriente.
La corriente es la rapidez con que pasa la carga, así que cada caso es una derivada respecto del tiempo; la unidad de $q$ dividida por segundo da la unidad de $i$ (mC/s = mA, nC/s = nA, μC/s = μA).
No hay circuito: sólo la relación entre carga y corriente.

*Ecuaciones.*

$$
i(t) = \frac{dq}{dt}
$$

con $q$ en a) $3t + 8$ mC, b) $8t^2 + 4t - 2$ C, c) $3e^{-t} - 5e^{-2t}$ nC, d) $10 \sin 120\pi t$ pC y e) $20 e^{-4t} \cos 50t$ μC.

*Solución.*
a) La constante 8 no aporta: $i = 3\,\text{mA}$.

b) $i = 16t + 4\,\text{A}$.

c) $i = -3e^{-t} + 10e^{-2t}\,\text{nA}$.

d) $i = 10 \cdot 120\pi \cos 120\pi t = 1200\pi \cos 120\pi t\,\text{pA}$, es decir $i = 1.2\pi \cos 120\pi t\,\text{nA}$.

e) Por la regla del producto:

$$
i = 20\left[-4 e^{-4t} \cos 50t - 50 e^{-4t} \sin 50t\right] = -e^{-4t}\,(80 \cos 50t + 1000 \sin 50t)\,\text{μA}
$$

*Verificación.*
En b) la corriente es lineal, así que su promedio entre 0 y 1 s es $(4 + 20)/2 = 12\,\text{A}$; el cociente de la carga, $[q(1) - q(0)]/1\,\text{s} = [10 - (-2)]/1 = 12\,\text{A}$, coincide.
En c) y e) se compara con el cociente de diferencias centrado $[q(t + h) - q(t - h)]/2h$ con $t = 0.1\,\text{s}$ y $h = 1\,\text{μs}$: da $5.4728\,\text{nA}$ y $627.57\,\text{μA}$, los mismos valores que las fórmulas en ese instante.
En d) la amplitud de la corriente es la de la carga por la pulsación, $10\,\text{pC} \cdot 120\pi\,\text{rad/s} = 3.770\,\text{nA} = 1.2\pi\,\text{nA}$.
