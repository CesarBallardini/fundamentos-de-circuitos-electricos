*Planteo.*
En la figura 7.95 *a*), los resistores de 10 Ω y 40 Ω unen los mismos dos nodos superiores, así que están en paralelo; ese paralelo, el resistor de 12 Ω y el inductor de 5 H forman un solo lazo.
En la figura 7.95 *b*), la rama central, de 8 Ω en serie con el inductor de 20 mH, está entre las líneas superior e inferior, igual que el resistor de 40 Ω y el de 160 Ω.
Se pide la constante de tiempo de cada circuito.

*Ecuaciones.*
En los dos, $\tau = L/R_{Th}$, con la resistencia vista desde los terminales del inductor:

$$
R_a = 12 + \frac{10 \cdot 40}{10 + 40},
\qquad
R_b = 8 + \frac{40 \cdot 160}{40 + 160}
$$

*Solución.*
a) $R_a = 12 + 8 = 20\,\Omega$ y

$$
\tau_a = \frac{5}{20} = 0.25\,\text{s}
$$

b) $R_b = 8 + 32 = 40\,\Omega$ y

$$
\tau_b = \frac{20 \times 10^{-3}}{40} = 0.5\,\text{ms}
$$

*Verificación.*
Con una corriente de prueba de 1 A por el lugar del inductor: en a), el paralelo reparte 0.8 A por el de 10 Ω y 0.2 A por el de 40 Ω, con 8 V, y el de 12 Ω suma 12 V, en total 20 V.
En b), los 32 V del paralelo dan 0.8 A por el de 40 Ω y 0.2 A por el de 160 Ω, y el de 8 Ω suma 8 V, en total 40 V.
