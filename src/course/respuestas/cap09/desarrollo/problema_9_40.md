*Planteo.*
En la figura 9.47, la fuente $4\cos\omega t\,\text{V}$ entrega $i_o$ por el inductor de 1 H hasta el paralelo del resistor de 2 Ω con el capacitor de 0.05 F.
Se pide $i_o$ para $\omega = 1$, 5 y 10 rad/s.

*Ecuaciones.*
La impedancia que ve la fuente depende de $\omega$:

$$
\mathbf{Z}(\omega) = j\omega + 2 \parallel \frac{1}{j0.05\omega},
\qquad
\mathbf{I}_o = \frac{4\angle 0^\circ}{\mathbf{Z}(\omega)}
$$

*Solución.*
a) $\omega = 1$: el capacitor vale $-j20\,\Omega$, $2 \parallel -j20 = 1.98020 - j0.198020\,\Omega$ y $\mathbf{Z} = 1.98020 + j0.801980 = 2.13644\angle 22.0479^\circ\,\Omega$:

$$
\mathbf{I}_o = 1.87228\angle -22.0479^\circ\,\text{A},
\qquad
i_o(t) = 1.872\cos(t - 22.05^\circ)\,\text{A}
$$

b) $\omega = 5$: el capacitor vale $-j4\,\Omega$, $2 \parallel -j4 = 1.6 - j0.8\,\Omega$ y $\mathbf{Z} = 1.6 + j4.2 = 4.49444\angle 69.1455^\circ\,\Omega$:

$$
\mathbf{I}_o = 0.889988\angle -69.1455^\circ\,\text{A},
\qquad
i_o(t) = 0.89\cos(5t - 69.15^\circ)\,\text{A}
$$

c) $\omega = 10$: el capacitor vale $-j2\,\Omega$, $2 \parallel -j2 = 1 - j1\,\Omega$ y $\mathbf{Z} = 1 + j9 = 9.05539\angle 83.6598^\circ\,\Omega$:

$$
\mathbf{I}_o = 0.441726\angle -83.6598^\circ\,\text{A},
\qquad
i_o(t) = 0.4417\cos(10t - 83.66^\circ)\,\text{A}
$$

Al subir la frecuencia crece la reactancia del inductor y la corriente baja y se atrasa más.

*Verificación.*
Balance de potencia media en cada caso: la fuente entrega $\tfrac{1}{2} \cdot 4\operatorname{Re}\,\mathbf{I}_o$ y el resistor absorbe $|\mathbf{V}|^2/4$, con $\mathbf{V} = \mathbf{I}_o(2 \parallel \mathbf{Z}_C)$ la tensión del paralelo.
a) $2 \cdot 1.73536 = 3.47072\,\text{W}$ y $3.72597^2/4 = 3.47072\,\text{W}$; b) $2 \cdot 0.316832 = 0.633663\,\text{W}$ y $1.59206^2/4 = 0.633663\,\text{W}$; c) $2 \cdot 0.0487805 = 0.0975610\,\text{W}$ y $0.624695^2/4 = 0.0975610\,\text{W}$.
La netlist de la caja simula una copia del circuito por frecuencia y da los tres fasores.
