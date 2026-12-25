*Planteo.*
Un circuito de antena sintonizado en serie (esquema propio) tiene un capacitor variable de 40 a 360 pF y una bobina de 240 µH con 12 Ω de resistencia de cd.
Se piden a) el intervalo de frecuencias que sintoniza y b) el factor de calidad en cada extremo.

*Ecuaciones.*
Para el RLC en serie,

$$
f_0 = \frac{1}{2\pi\sqrt{LC}},
\qquad
Q = \frac{\omega_0L}{R}
$$

La frecuencia es mínima con la mayor capacitancia y máxima con la menor.

*Solución.*
a) Con 360 pF, $\omega_0 = 1/\sqrt{240 \times 10^{-6} \cdot 360 \times 10^{-12}} = 3.40207 \times 10^6\,\text{rad/s}$; con 40 pF, $\omega_0 = 1.02062 \times 10^7\,\text{rad/s}$:

$$
f_{\min} = 541.456\,\text{kHz},
\qquad
f_{\max} = 1.62437\,\text{MHz}
$$

b)

$$
Q_{\min} = \frac{3.40207 \times 10^6 \cdot 240 \times 10^{-6}}{12} = 68.0414,
\qquad
Q_{\max} = \frac{1.02062 \times 10^7 \cdot 240 \times 10^{-6}}{12} = 204.124
$$

*Verificación.*
Por otra fórmula, $Q = (1/R)\sqrt{L/C}$: $\sqrt{240 \times 10^{-6}/360 \times 10^{-12}}/12 = 816.497/12 = 68.0414$ y $\sqrt{240 \times 10^{-6}/40 \times 10^{-12}}/12 = 2449.49/12 = 204.124$.
La capacitancia cambia en un factor 9, así que la frecuencia y $Q$ cambian en $\sqrt{9} = 3$: $3 \cdot 541.456\,\text{kHz} = 1.62437\,\text{MHz}$ y $3 \cdot 68.0414 = 204.124$; el intervalo cubre la banda de AM.
La netlist de la caja simula los dos extremos y da las mismas frecuencias y los mismos $Q$, éstos como la tensión del capacitor en la resonancia por volt de la fuente.
