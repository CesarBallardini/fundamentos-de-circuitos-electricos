*Planteo.*
En el esquema, el integrador inversor tiene $R = 4\,\text{M}\Omega$ y $C = 1\,\mu\text{F}$; su entrada es la de la figura 6.88, una sucesión de escalones de 1 ms: 20 mV, 10 mV, $-20\,\text{mV}$ durante 2 ms, $-10\,\text{mV}$, 20 mV y 0 desde 6 ms.
El capacitor parte descargado, $v_o(0) = 0$.
Se pide la forma de onda de $v_o$.

*Ecuaciones.*
Con la entrada inversora como tierra virtual,

$$
v_o(t) = v_o(t_0) - \frac{1}{RC}\int_{t_0}^{t} v_i\,d\tau,
\qquad
RC = 4 \times 10^{6} \cdot 10^{-6} = 4\,\text{s}
$$

Con la entrada constante en cada tramo, la salida es una recta de pendiente $-v_i/RC$; con $v_i$ en mV y $t$ en ms, la pendiente en µV/ms es $-v_i/4$.

*Solución.*

| Tramo (ms) | $v_i$ (mV) | pendiente (µV/ms) | $v_o$ al final (µV) |
|:--|--:|--:|--:|
| 0 a 1 | 20 | −5 | −5 |
| 1 a 2 | 10 | −2.5 | −7.5 |
| 2 a 4 | −20 | 5 | 2.5 |
| 4 a 5 | −10 | 2.5 | 5 |
| 5 a 6 | 20 | −5 | 0 |

La salida está formada por rectas que unen 0 en 0 ms, $-5\,\mu\text{V}$ en 1 ms, $-7.5$ en 2 ms, 2.5 en 4 ms, 5 en 5 ms y 0 en 6 ms; después, con $v_i = 0$, se queda en 0.

*Verificación.*
El área de la entrada entre 0 y 6 ms es $20 + 10 - 40 - 10 + 20 = 0\,\text{mV·ms}$, así que la salida vuelve a 0 en 6 ms.
Las magnitudes son pequeñas porque $RC = 4\,\text{s}$ es mucho mayor que la duración de la entrada: un escalón de 20 mV durante 1 ms da $20 \times 10^{-3} \cdot 10^{-3}/4 = 5\,\mu\text{V}$.
