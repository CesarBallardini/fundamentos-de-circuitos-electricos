*Planteo.*
En el esquema, el diferenciador tiene $C = 10\,\mu\text{F}$ en la entrada y $R = 50\,\text{k}\Omega$ de realimentación.
La entrada sube con pendiente $+20\,\text{V/s}$ durante 5 ms y luego baja con pendiente $-10\,\text{V/s}$ durante 10 ms.
Se pide la forma de onda de $v_o$.

*Ecuaciones.*

$$
v_o = -RC\,\frac{dv_i}{dt},
\qquad
RC = 50 \times 10^{3} \cdot 10 \times 10^{-6} = 0.5\,\text{s}
$$

*Solución.*

$$
v_o = -0.5 \cdot 20 = -10\,\text{V} \quad (0 < t < 5\,\text{ms}),
\qquad
v_o = -0.5 \cdot (-10) = 5\,\text{V} \quad (5 < t < 15\,\text{ms})
$$

La salida son dos escalones: $-10\,\text{V}$ durante 5 ms y 5 V durante los 10 ms siguientes.

*Verificación.*
La entrada llega a $20 \cdot 0.005 = 0.1\,\text{V}$ en 5 ms y vuelve a $0.1 - 10 \cdot 0.010 = 0$ en 15 ms.
Al revés, $-\frac{1}{RC}\int_0^{15\,\text{ms}} v_o\,dt = -2\,(-10 \cdot 0.005 + 5 \cdot 0.010) = 0$, la entrada final; y en 5 ms, $-2 \cdot (-0.05) = 0.1\,\text{V}$.
