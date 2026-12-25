*Planteo.*
En la figura 14.82 a), entre los bornes está el capacitor $C$, y en paralelo con él la rama de la bobina $L$ (arriba) en serie con el resistor $R$.
En la b), entre los bornes está el resistor $R$, y en paralelo con él la rama del capacitor $C$ (arriba) en serie con la bobina $L$.
Se pide la frecuencia de resonancia de cada uno: aquella en que la impedancia de entrada es real.

*Ecuaciones.*
a) La admitancia de entrada es

$$
\mathbf{Y} = j\omega C + \frac{1}{R + j\omega L} = j\omega C + \frac{R - j\omega L}{R^2 + \omega^2 L^2}
$$

b) La rama en serie tiene la reactancia $X = \omega L - 1/(\omega C)$, y la impedancia de entrada es

$$
\mathbf{Z} = \frac{R \cdot jX}{R + jX} = \frac{RX^2 + jR^2X}{R^2 + X^2}
$$

*Solución.*
a) La parte imaginaria se anula cuando $\omega C = \omega L/(R^2 + \omega^2 L^2)$, es decir $R^2 + \omega^2 L^2 = L/C$:

$$
\omega_0 = \sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}
$$

b) La parte imaginaria se anula cuando $X = 0$:

$$
\omega_0 = \frac{1}{\sqrt{LC}}
$$

En b) la rama LC en serie es allí un cortocircuito y la entrada queda en cortocircuito: $\mathbf{Z}(\omega_0) = 0$, real.

*Verificación.*
a) Caso límite: con $R \to 0$ queda un LC en paralelo y $\omega_0 \to 1/\sqrt{LC}$; con los datos del problema 14.39 (40 mH, 50 Ω y 1 µF) la fórmula da 4841.23 rad/s, el resultado de ese problema.
b) En los extremos, con $\omega \to 0$ y $\omega \to \infty$ la rama LC es un circuito abierto y $\mathbf{Z} \to R$; la parte imaginaria cambia de signo sólo en $\omega_0$, donde $X$ pasa de capacitiva a inductiva.
El apéndice G imprime 2.357 krad/s y 1 Ω: es la respuesta del problema 14.44, correcta para ese problema.
