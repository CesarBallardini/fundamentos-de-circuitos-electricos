*Planteo.*
En la figura 14.106, la fuente de $1\angle 0^\circ\,\text{A}$ alimenta el nodo $a$, que tiene el resistor de 10 Ω a tierra; de $a$ al nodo $b$ van en paralelo el resistor de 50 Ω y el capacitor de 10 µF, y de $b$ a tierra, en paralelo, el resistor de 20 Ω y la bobina de 4 mH, cuya tensión es $\mathbf{V}_o$.
Se pide el módulo de $\mathbf{V}_o$ entre 100 y 1000 Hz.

*Ecuaciones.*
Las dos ramas en paralelo valen

$$
\mathbf{Z}_{ab} = \frac{50}{1 + 5 \times 10^{-4}s},
\qquad
\mathbf{Z}_b = 20 \parallel sL = \frac{0.08s}{20 + 0.004s}
$$

La corriente de 1 A se divide entre el resistor de 10 Ω y la rama $\mathbf{Z}_{ab} + \mathbf{Z}_b$:

$$
\mathbf{V}_o = 1 \cdot \frac{10}{10 + \mathbf{Z}_{ab} + \mathbf{Z}_b}\,\mathbf{Z}_b
$$

*Solución.*
Con el denominador común $(1 + 5 \times 10^{-4}s)(20 + 0.004s)$,

$$
\mathbf{V}_o(s) = \frac{6.667s^2 + 1.333 \times 10^4 s}{s^2 + 7000s + 2 \times 10^7}\,\text{V}
$$

con un cero en $s = -2000 = -1/(50 \cdot 10^{-5})$ y polos complejos en $-3500 \pm j2783.88$.
Evaluada en $s = j2\pi f$, $|\mathbf{V}_o|$ vale 0.437042 V en 100 Hz, 0.969365 V en 200 Hz, 3.22147 V en 500 Hz y 5.74193 V en 1000 Hz: crece con la frecuencia en todo el intervalo.

*Verificación.*
Casos límite: en cd la bobina pone $b$ a tierra y $\mathbf{V}_o = 0$; a frecuencia muy alta el capacitor es un cortocircuito y la bobina un circuito abierto, y la corriente se divide entre 10 Ω y 20 Ω: $\mathbf{V}_o \to 10 \cdot 20/30 = 6.66667\,\text{V}$, el coeficiente principal de la fórmula.
Por otro método, las dos ecuaciones de nodo en $a$ y $b$ resueltas en 500 Hz dan $|\mathbf{V}_o| = 3.22147\,\text{V}$.
La netlist de la caja barre la frecuencia y da los mismos cuatro módulos.
