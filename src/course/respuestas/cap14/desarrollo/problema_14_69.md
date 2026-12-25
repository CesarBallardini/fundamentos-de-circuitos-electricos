*Planteo.*
En la figura 14.94, la fuente $v_s$ llega por $R$ y $C$ en serie a la entrada inversora de un amplificador con $R_f$ en la realimentación y la entrada no inversora a tierra.
Se pide elegir los elementos para que a) la señal de 2 kHz quede 3 dB por debajo de la de 10 MHz y b) una entrada $4\,\text{sen}(2\pi \times 10^8 t)\,\text{V}$ dé la salida $10\,\text{sen}(2\pi \times 10^8 t + 180^\circ)\,\text{V}$.
Son dos condiciones para tres elementos: se elige $R = 10\,\text{k}\Omega$; hay otros diseños válidos.

*Ecuaciones.*
El inversor con $\mathbf{Z}_i = R + 1/(sC)$ y $\mathbf{Z}_f = R_f$ es un pasaaltas:

$$
\mathbf{H}(s) = -\frac{R_f}{R + 1/(sC)} = -\frac{R_f}{R}\,\frac{sRC}{1 + sRC},
\qquad
\omega_c = \frac{1}{RC}
$$

*Solución.*
a) 10 MHz está 5000 veces por encima de 2 kHz, en plena banda de paso, donde $|\mathbf{H}| \approx R_f/R$; 3 dB menos en 2 kHz es la esquina, así que $\omega_c = 2\pi \cdot 2000$:

$$
C = \frac{1}{2\pi \cdot 2000 \cdot R} = \frac{1}{2\pi \cdot 2000 \cdot 10^4} = 7.95775\,\text{nF}
$$

b) En 100 MHz, muy por encima de la esquina, $\mathbf{H} \approx -R_f/R$: el signo da los 180° y el módulo tiene que ser $10/4 = 2.5$, así que

$$
R_f = 2.5R = 25\,\text{k}\Omega
$$

*Verificación.*
Con el diseño, $|\mathbf{H}(2\,\text{kHz})|/|\mathbf{H}(10\,\text{MHz})| = 0.707107$, es decir $-3.0103\,\text{dB}$.
En 100 MHz el diseño da $|\mathbf{H}| = 2.5$ y una fase de $180^\circ + 0.001^\circ$: la salida es $4 \cdot 2.5 = 10\,\text{V}$ de amplitud, desfasada 180° de la entrada.
Caso límite: en cd el capacitor es un circuito abierto y $\mathbf{H}(0) = 0$, como corresponde a un pasaaltas.
