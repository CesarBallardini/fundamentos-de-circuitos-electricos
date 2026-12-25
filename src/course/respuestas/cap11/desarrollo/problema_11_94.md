*Planteo.*
Una subestación de 1 MVA trabaja a plena carga con factor de potencia 0.7 (atrasado), y se quiere llevarlo a 0.95 con capacitores.
Instalar capacidad de subestación cuesta 120 USD por kVA, y los capacitores, 30 USD por kVA.
Se piden el costo de los capacitores, el ahorro por la capacidad que se libera y si la inversión conviene.

*Ecuaciones.*
La potencia activa de la carga no cambia: $P = 1000 \cdot 0.7 = 700\,\text{kW}$.

$$
Q_C = P(\tan\theta_1 - \tan\theta_2),
\qquad
|\mathbf{S}|_{nueva} = \frac{P}{0.95},
\qquad
\text{liberada} = 1000 - |\mathbf{S}|_{nueva}
$$

con $\theta_1 = \cos^{-1}0.7$ y $\theta_2 = \cos^{-1}0.95$.

*Solución.*
a) $\tan\theta_1 = 1.0202$ y $\tan\theta_2 = 0.328684$:

$$
Q_C = 700(1.0202 - 0.328684) = 484.064\,\text{kVAR},
\qquad
\text{costo} = 30 \cdot 484.064 = 14521.9\,\text{USD}
$$

b)

$$
|\mathbf{S}|_{nueva} = \frac{700}{0.95} = 736.842\,\text{kVA},
\qquad
\text{liberada} = 263.158\,\text{kVA},
\qquad
\text{ahorro} = 120 \cdot 263.158 = 31578.9\,\text{USD}
$$

c) Sí: el ahorro, 31578.9 USD, supera el costo de los capacitores, 14521.9 USD, en 17057 USD.

*Verificación.*
Antes de corregir, $Q_1 = 700 \cdot 1.0202 = 714.143\,\text{kVAR}$ y $|700 + j714.143| = 1000\,\text{kVA}$, la plena carga.
Después, $Q_2 = 714.143 - 484.064 = 230.079\,\text{kVAR}$, y $700/|700 + j230.079| = 0.95$, el fp pedido.
Cada kVAR de capacitor libera $263.158/484.064 = 0.543644\,\text{kVA}$ de subestación, que valen $65.2\,\text{USD}$, más que los 30 USD que cuesta: de ahí la conveniencia.
