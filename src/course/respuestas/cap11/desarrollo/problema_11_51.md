*Planteo.*
En la figura 11.70, la fuente $16\angle 45^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 2 Ω, dos ramas en paralelo: el capacitor de $-j5\,\Omega$ en serie con 10 Ω, y el inductor de $j6\,\Omega$ en serie con 8 Ω.
Se piden el factor de potencia, $P$, $Q$, $|\mathbf{S}|$ y $\mathbf{S}$ que entrega la fuente.
El enunciado no dice si el fasor es de pico o eficaz: como hace el libro desde la sección 11.4, se toma eficaz ($\mathbf{S} = \mathbf{V}\mathbf{I}^*$); con el fasor de pico las potencias son la mitad.

*Ecuaciones.*
La impedancia que ve la fuente es

$$
\mathbf{Z} = 2 + \frac{(10 - j5)(8 + j6)}{(10 - j5) + (8 + j6)},
\qquad
\mathbf{S} = \frac{V_{rms}^2}{\mathbf{Z}^*},
\qquad
\text{fp} = \cos\theta_Z
$$

*Solución.*
El paralelo vale $(10 - j5) \parallel (8 + j6) = 6.15385 + j0.769231\,\Omega$, así que

$$
\mathbf{Z} = 8.15385 + j0.769231 = 8.19005\angle 5.38931^\circ\,\Omega
$$

a) $\text{fp} = \cos 5.38931^\circ = 0.99558$, atrasado (la impedancia es inductiva).

$$
\mathbf{S} = \frac{16^2}{8.19005\angle -5.38931^\circ} = 31.2574\angle 5.38931^\circ = 31.1193 + j2.93578\,\text{VA}
$$

b) $P = 31.1193\,\text{W}$; c) $Q = 2.93578\,\text{VAR}$; d) $|\mathbf{S}| = 31.2574\,\text{VA}$; e) $\mathbf{S} = 31.1193 + j2.93578\,\text{VA}$.
Con el fasor de pico: $P = 15.5596\,\text{W}$, $Q = 1.46789\,\text{VAR}$, $|\mathbf{S}| = 15.6287\,\text{VA}$; el fp no cambia.

*Verificación.*
Conservación de la potencia compleja, con $\mathbf{I} = \mathbf{V}_s/\mathbf{Z} = 1.95359\angle 39.6107^\circ\,\text{A}$, la tensión de las ramas $\mathbf{I}(6.15385 + j0.769231) = 12.1157\angle 46.7357^\circ\,\text{V}$ y las corrientes de rama $1.08366\angle 73.3008^\circ\,\text{A}$ (capacitiva) y $1.21157\angle 9.86581^\circ\,\text{A}$ (inductiva).
Los resistores absorben $1.95359^2 \cdot 2 + 1.08366^2 \cdot 10 + 1.21157^2 \cdot 8 = 7.63303 + 11.7431 + 11.7431 = 31.1193\,\text{W}$.
El capacitor absorbe $-1.08366^2 \cdot 5 = -5.87156\,\text{VAR}$ y el inductor $1.21157^2 \cdot 6 = 8.80734\,\text{VAR}$: suman $2.93578\,\text{VAR}$, lo que entrega la fuente.
La netlist de la caja simula el circuito y da la misma potencia compleja.
El apéndice G imprime $P = 15.56\,\text{W}$, $Q = 1.466\,\text{VAR}$ y $|\mathbf{S}| = 15.63\,\text{VA}$, la lectura con el fasor de pico.
