*Planteo.*
En la figura 14.85, la fuente $\mathbf{I}$ alimenta un nodo con el resistor de 1 Ω y la bobina de 1 H a tierra; de allí un resistor de 1 Ω lleva al nodo de salida, con el capacitor de 1 F y el resistor de 1 Ω de $\mathbf{V}_o$ a tierra.
Se pide rediseñarlo con los resistores escalados por 1000 y los elementos que dependen de la frecuencia escalados por $10^4$; se lee como un escalamiento con $K_m = 1000$ y $K_f = 10^4$, como en la nota de la solución.

*Ecuaciones.*

$$
R' = K_mR,
\qquad
L' = \frac{K_m}{K_f}L,
\qquad
C' = \frac{C}{K_mK_f}
$$

*Solución.*

$$
R' = 1000 \cdot 1 = 1\,\text{k}\Omega,
\qquad
L' = \frac{1000}{10^4} \cdot 1 = 0.1\,\text{H},
\qquad
C' = \frac{1}{1000 \cdot 10^4} = 0.1\,\mu\text{F}
$$

Los tres resistores pasan a 1 kΩ, la bobina a 0.1 H y el capacitor a 0.1 µF.

*Verificación.*
La respuesta del circuito escalado es la original, multiplicada por $K_m$ y corrida a $\omega' = K_f\omega$: la transimpedancia original $\mathbf{V}_o/\mathbf{I} = 0.5s/(s + 1)^2$ vale $0.25\,\Omega$ en $\omega = 1\,\text{rad/s}$, y las dos ecuaciones de nodo del circuito escalado en $\omega = 10^4\,\text{rad/s}$ dan $\mathbf{V}_o/\mathbf{I} = 250\,\Omega = 1000 \cdot 0.25\,\Omega$.
