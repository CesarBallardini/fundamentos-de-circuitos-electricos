*Planteo.*
Un voltímetro de 20 kΩ/V tiene un fondo de escala de 10 V.
La sensibilidad en Ω/V es la inversa de la corriente de fondo de escala, $I_{fe}$, y la resistencia del medidor, $R_m$, es la sensibilidad por el fondo de escala.
Se pide a) el resistor $R_n$ que, en serie con el medidor, lleva el fondo de escala a 50 V, y b) la potencia que disipa $R_n$ con 50 V entre el terminal $t$ y la línea inferior.

*Ecuaciones.*

$$
I_{fe} = \frac{1}{20\,\text{k}\Omega/\text{V}},
\qquad
R_m = 10\,\text{V} \cdot 20\,\text{k}\Omega/\text{V},
\qquad
R_n = \frac{50}{I_{fe}} - R_m,
\qquad
p = I_{fe}^2 R_n
$$

*Solución.*
$I_{fe} = 50\,\mu\text{A}$ y $R_m = 200\,\text{k}\Omega$:

$$
R_n = \frac{50}{50 \times 10^{-6}} - 200\,\text{k}\Omega = 1\,\text{M}\Omega - 200\,\text{k}\Omega = 800\,\text{k}\Omega
$$

$$
p = (50 \times 10^{-6})^2 \cdot 800 \times 10^3 = 2 \times 10^{-3}\,\text{W} = 2\,\text{mW}
$$

*Verificación.*
Con la sensibilidad, un voltímetro de 50 V y 20 kΩ/V tiene $50 \cdot 20 = 1000\,\text{k}\Omega$ en total, que son $R_m + R_n = 200 + 800\,\text{k}\Omega$.
$R_n$ tiene $50 - 10 = 40\,\text{V}$ y lleva $50\,\mu\text{A}$: $p = 40 \cdot 50 \times 10^{-6} = 2\,\text{mW}$, también $40^2/800\,\text{k}\Omega = 2\,\text{mW}$.
La simulación SPICE de la caja de código da la misma potencia.
