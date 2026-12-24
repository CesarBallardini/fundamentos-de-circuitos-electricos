*Planteo.*
En la figura 8.105, la fuente de 40 V y el resistor de 4 Ω llegan al contacto 1; del contacto 2 baja el capacitor de 1/16 F (tensión $v$, $+$ arriba); del polo común, el inductor de 4 H y el resistor de 16 Ω vuelven a la línea inferior.
La llave, mucho tiempo en 1, pasa a 2 en $t = 0$; se pide $v(t)$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un corto y la fuente alimenta el lazo de 4 Ω y 16 Ω:

$$
i_L(0^-) = \frac{40}{4 + 16} = 2\,\text{A}
$$

El capacitor estaba desconectado y se toma descargado, $v(0) = 0$.
Para $t > 0$ el capacitor, el inductor y el de 16 Ω forman un *RLC* en serie; los 2 A del inductor salen por el borne $+$ del capacitor:

$$
\frac{1}{16}\,\frac{dv}{dt} = -i_L,
\qquad
4\,\frac{di_L}{dt} = v - 16i_L
$$

$$
\alpha = \frac{16}{2 \cdot 4} = 2\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{4/16}} = 2\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = -16 \cdot 2 = -32\,\text{V/s}$; valor final $v(\infty) = 0$.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $v = (A + Bt)e^{-2t}$, con $A = 0$ y $B = -32$:

$$
v(t) = -32te^{-2t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La corriente es $i_L = -\tfrac{1}{16}\,dv/dt = 2(1 - 2t)e^{-2t}\,\text{A}$, que vale 2 A en $0^+$.
Balance de energía: el inductor guarda al principio $\tfrac{1}{2} \cdot 4 \cdot 2^2 = 8\,\text{J}$, y el de 16 Ω disipa $16\int_0^\infty 4(1 - 2t)^2e^{-4t}\,dt = 64\left(\tfrac{1}{4} - \tfrac{4}{16} + \tfrac{8}{64}\right) = 8\,\text{J}$.
La simulación de la netlist de la caja da $v(\infty) = 0$.
El apéndice G del libro imprime $-32te^{-t}\,\text{V}$: el exponente es $-\alpha t$ con $\alpha = R/(2L) = 2\,\text{s}^{-1}$.
