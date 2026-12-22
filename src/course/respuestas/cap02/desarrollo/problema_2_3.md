*Planteo.*
Una barra de silicio de largo $L = 4\,\text{cm} = 0.04\,\text{m}$ y sección circular de radio $r$ tiene una resistencia $R = 240\,\Omega$ a temperatura ambiente.
La resistividad del silicio se toma de la tabla 2.1: $\rho = 6.4 \times 10^{2}\,\Omega\cdot\text{m}$.
Se pide el radio $r$.

*Ecuaciones.*
La resistencia de un conductor uniforme, con el área de la sección $A = \pi r^2$:

$$
R = \frac{\rho L}{A} = \frac{\rho L}{\pi r^2}
\quad\Rightarrow\quad
r = \sqrt{\frac{\rho L}{\pi R}}
$$

*Solución.*
El numerador vale $\rho L = 640 \cdot 0.04 = 25.6\,\Omega\cdot\text{m}^2$ y el denominador $\pi R = 753.98\,\Omega$, así que

$$
r^2 = \frac{25.6}{753.98} = 0.033953\,\text{m}^2,
\qquad
r = 0.18426\,\text{m} = 18.43\,\text{cm}
$$

*Verificación.*
Con ese radio, $A = \pi \cdot 0.18426^2 = 0.10667\,\text{m}^2$ y $\rho L/A = 25.6/0.10667 = 240\,\Omega$, la resistencia dada.
Unidades: $\Omega\cdot\text{m} \cdot \text{m} / \Omega = \text{m}^2$ bajo la raíz, de modo que $r$ resulta en metros.
El radio es grande frente al largo porque la resistividad del silicio es alta: una barra de cobre de las mismas medidas ($\rho = 1.72 \times 10^{-8}\,\Omega\cdot\text{m}$, tabla 2.1) tendría $1.72 \times 10^{-8} \cdot 0.04/0.10667 = 6.45 \times 10^{-9}\,\Omega$.
