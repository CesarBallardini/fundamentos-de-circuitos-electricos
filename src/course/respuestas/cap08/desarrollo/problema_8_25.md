*Planteo.*
En la figura 8.78, la fuente de 30 V y el resistor de 2 Ω llegan a un contacto de la llave; el otro contacto va a la línea inferior; el polo común lleva al inductor de 1 H y al nodo $o$, del que bajan el resistor de 8 Ω y el capacitor de ¼ F (tensión $v_o$, $+$ arriba, y corriente $i_o$ hacia él).
La flecha va del contacto de la fuente al de la referencia: en $t = 0$ el inductor deja la fuente de 30 V y pasa a la línea inferior.
Se piden $i_o(t)$ y $v_o(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un corto y el capacitor un abierto: la corriente recorre 2 Ω y 8 Ω:

$$
i_L(0^-) = \frac{30}{2 + 8} = 3\,\text{A},
\qquad
v_o(0^-) = 8 \cdot 3 = 24\,\text{V}
$$

Para $t > 0$ el inductor va de la referencia a $o$: un *RLC* en paralelo sin fuente, con

$$
\frac{1}{4}\,\frac{dv_o}{dt} = i_L - \frac{v_o}{8},
\qquad
1 \cdot \frac{di_L}{dt} = -v_o,
\qquad
i_o = \frac{1}{4}\,\frac{dv_o}{dt}
$$

$$
\alpha = \frac{1}{2 \cdot 8 \cdot 0.25} = 0.25\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.25}} = 2\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v_o(0^+) = 24\,\text{V}$ e $i_o(0^+) = 3 - 24/8 = 0$, así que $dv_o/dt(0^+) = 0$.
Para la derivada de $i_o$: $di_L/dt(0^+) = -24\,\text{A/s}$ y

$$
\frac{di_o}{dt}(0^+) = \frac{di_L}{dt}(0^+) - \frac{1}{8}\,\frac{dv_o}{dt}(0^+) = -24\,\text{A/s}
$$

Valores finales: $v_o(\infty) = 0$ e $i_o(\infty) = 0$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{4 - 0.0625} = 1.984313\,\text{rad/s}$:

$$
v_o(t) = e^{-0.25t}\left(24\cos 1.984t + 3.024\sin 1.984t\right)\,\text{V},
\qquad
i_o(t) = -12.09e^{-0.25t}\sin 1.984t\,\text{A}
$$

con $3.023716 = 0.25 \cdot 24/1.984313$ y $-12.094863 = -24/1.984313$.

*Verificación.*
Balance de energía: en $t = 0$ el inductor guarda $\tfrac{1}{2} \cdot 1 \cdot 3^2 = 4.5\,\text{J}$ y el capacitor $\tfrac{1}{2} \cdot 0.25 \cdot 24^2 = 72\,\text{J}$; la integración numérica de $v_o^2/8$ da 76.500 J disipados en el de 8 Ω.
La simulación de la netlist de la caja da $v_o(0^+) = 24\,\text{V}$, $v_o(\infty) = 0$, $i_o(\infty) = 0$ y $\omega_d = 1.98430\,\text{rad/s}$.
