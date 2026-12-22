*Planteo.*
La bobina se modela como su resistencia de 8 Ω en serie con su inductancia de 160 mH; en el esquema, la llave le aplica en $t = 0$ una tensión constante $V$, que el enunciado no da.
Se pide el tiempo que tarda la corriente $i$ en llegar al 60 % de su valor final.

*Ecuaciones.*
Con la bobina sin corriente inicial, la respuesta de escalón del RL serie es

$$
i(t) = \frac{V}{R}\left(1 - e^{-t/\tau}\right),
\qquad
\tau = \frac{L}{R}
$$

El 60 % del valor final $V/R$ se alcanza cuando $1 - e^{-t/\tau} = 0.6$:

$$
e^{-t/\tau} = 0.4
\quad\Rightarrow\quad
t = \tau\ln 2.5
$$

que no depende de $V$.

*Solución.*

$$
\tau = \frac{0.16}{8} = 20\,\text{ms},
\qquad
t = 20 \ln 2.5 = 20 \cdot 0.916291 = 18.326\,\text{ms}
$$

*Verificación.*
Sustitución: $1 - e^{-\ln 2.5} = 1 - 0.4 = 0.6$.
La simulación de la netlist de la caja, con 8 V (datos supuestos: la corriente final es 1 A), da $i = 0.6\,\text{A}$ en $t = 18.3258\,\text{ms}$ y una constante de tiempo de 20.0 ms.
