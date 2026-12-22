*Planteo.*
En la figura 7.138, la fuente $4u(t)$ ($+$ arriba) llega a la entrada inversora del amplificador operacional por el resistor $R_1$ en serie con el capacitor $C$, cuya tensión $v$ tiene el $+$ del lado de $R_1$; $R_f$ une esa entrada con la salida $v_o$, y la entrada no inversora va a tierra.
Se pide $v_o$ con $R_1 = 10\,\text{k}\Omega$, $R_f = 20\,\text{k}\Omega$, $C = 20\,\mu\text{F}$ y $v(0) = 1\,\text{V}$.

*Ecuaciones.*
La entrada inversora es una tierra virtual, así que $R_1$ y $C$ forman un RC serie entre la fuente y tierra:

$$
v(0) = 1\,\text{V},
\qquad
v(\infty) = 4\,\text{V},
\qquad
\tau = R_1C = 10 \times 10^3 \cdot 20 \times 10^{-6}
$$

La corriente de la rama, $i = (4 - v)/R_1$, no entra al amplificador: pasa por $R_f$ hacia la salida, y

$$
v_o = 0 - R_f\,i
$$

*Solución.*

$$
\tau = 0.2\,\text{s},
\qquad
v(t) = 4 - 3e^{-5t}\,\text{V},
\qquad
i(t) = \frac{3e^{-5t}}{10^4} = 0.3e^{-5t}\,\text{mA}
$$

$$
v_o(t) = -20 \times 10^3 \cdot 0.3 \times 10^{-3}e^{-5t} = -6e^{-5t}\,\text{V}, \quad t > 0
$$

con $v_o(0^+) = -6\,\text{V}$ y $v_o(\infty) = 0$.

*Verificación.*
La corriente del capacitor, $C\,dv/dt = 20 \times 10^{-6} \cdot 15e^{-5t} = 0.3e^{-5t}\,\text{mA}$, es la misma $i$ que pasa por $R_1$.
En $t = 0^+$, el capacitor con 1 V deja $4 - 1 = 3\,\text{V}$ sobre $R_1$: $i = 0.3\,\text{mA}$ y $v_o = -20\,\text{k}\Omega \cdot 0.3\,\text{mA} = -6\,\text{V}$.
