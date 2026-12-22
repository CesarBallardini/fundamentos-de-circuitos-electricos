*Planteo.*
El generador es $V_g$ con $R_g = 100\,\Omega$ en serie; el atenuador tiene $R_s$ en serie y $R_p$ en derivación, y sobre $R_p$ está la salida $V_o$, a la que se conecta la carga $R_L$.
Se pide, sin carga, $V_o/V_g = 0.125$, y que la resistencia vista desde la salida hacia el generador sea $R_{eq} = R_g = 100\,\Omega$.

*Ecuaciones.*
Sin carga, la salida es un divisor de tensión, y con $V_g$ en cortocircuito, $R_p$ queda en paralelo con $R_g + R_s$:

$$
\frac{V_o}{V_g} = \frac{R_p}{R_g + R_s + R_p} = 0.125,
\qquad
R_{eq} = \frac{R_p\,(R_g + R_s)}{R_p + R_g + R_s} = 100\,\Omega
$$

*Solución.*
a) La primera da $R_g + R_s = 7R_p$; en la segunda, $7R_p^2/(8R_p) = 7R_p/8 = 100$:

$$
R_p = \frac{800}{7} = 114.286\,\Omega,
\qquad
R_s = 7R_p - R_g = 800 - 100 = 700\,\Omega
$$

b) Con $V_g = 12\,\text{V}$, el equivalente de Thevenin en la salida es $0.125 \cdot 12 = 1.5\,\text{V}$ en serie con 100 Ω:

$$
i = \frac{1.5}{100 + 50} = 10\,\text{mA}
$$

*Verificación.*
Sin el equivalente: $R_p \parallel R_L = 114.286 \parallel 50 = 34.7826\,\Omega$, la fuente ve $100 + 700 + 34.7826 = 834.783\,\Omega$ y entrega $12/834.783 = 14.375\,\text{mA}$.
La tensión de salida es $14.375 \cdot 34.7826 = 500\,\text{mV}$ y por la carga pasan $0.5/50 = 10\,\text{mA}$.
La netlist de la caja da la misma corriente, y sus copias sin carga confirman $V_o/V_g = 0.125$ y $R_{eq} = 100\,\Omega$.
