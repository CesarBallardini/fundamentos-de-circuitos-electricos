*Planteo.*
El circuito es el del problema 8.25 (figura 8.78): la fuente de 30 V y el resistor de 2 Ω llegan a un contacto de la llave, el otro contacto va a la línea inferior, y el polo común lleva por el inductor de 1 H al nodo $o$, del que bajan el resistor de 8 Ω y el capacitor de ¼ F (tensión $v_o$, $+$ arriba).
En $t = 0$ el inductor deja la rama de la fuente y pasa a la línea inferior; se pide graficar $v_o(t)$ para $0 < t < 4\,\text{s}$; el libro pide *PSpice*, aquí se usa ngspice.

*Ecuaciones.*
Como en el problema 8.25: en $t = 0^-$, $i_L = 30/(2 + 8) = 3\,\text{A}$ y $v_o = 8 \cdot 3 = 24\,\text{V}$; para $t > 0$ queda un *RLC* en paralelo sin fuente,

$$
\frac{1}{4}\,\frac{dv_o}{dt} = i_L - \frac{v_o}{8},
\qquad
1 \cdot \frac{di_L}{dt} = -v_o,
\qquad
\alpha = 0.25\,\text{s}^{-1},
\qquad
\omega_0 = 2\,\text{rad/s}
$$

*Solución.*
Con $v_o(0^+) = 24\,\text{V}$, $dv_o/dt(0^+) = 4(3 - 24/8) = 0$ y $v_o(\infty) = 0$, la respuesta es subamortiguada, con $\omega_d = 1.984313\,\text{rad/s}$, $A = 24$ y $B = 0.25 \cdot 24/1.984313 = 3.023716$:

$$
v_o(t) = e^{-0.25t}\left(24\cos 1.984t + 3.024\sin 1.984t\right)\,\text{V}, \quad t > 0
$$

En el intervalo pedido, $v_o$ oscila con período $2\pi/\omega_d = 3.166\,\text{s}$ y amplitud decreciente; en $t = 1$, 2, 3 y 4 s vale $-5.354352$, $-11.205474$, $10.261028$ y $0.374138\,\text{V}$.

*Verificación.*
La prueba de la solución simula el circuito con la llave de dos vías (netlist `problema-8-73.cir`) y obtiene $v_o = 13.8170$, $-5.35433$, $-11.2055$ y $10.2610\,\text{V}$ en $t = 0.5$, 1, 2 y 3 s, y $0.551879\,\text{V}$ en $t = 3.99\,\text{s}$, donde la expresión da $13.817015$, $-5.354352$, $-11.205474$, $10.261028$ y $0.551856\,\text{V}$.
La netlist de la caja del problema 8.25 simula el mismo circuito y da $v_o(0^+) = 24\,\text{V}$ y $\omega_d = 1.98430\,\text{rad/s}$.
