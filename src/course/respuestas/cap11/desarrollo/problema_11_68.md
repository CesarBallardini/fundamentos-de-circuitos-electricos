*Planteo.*
En la figura 11.87, la fuente de corriente $I_o\cos\omega t$ (flecha hacia arriba) alimenta la serie de $R$, $L$ y $C$.
Se pide, en forma simbólica, la potencia compleja que entrega la fuente; $I_o$ es una amplitud de pico, así que $\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^*$ con $\mathbf{I} = I_o\angle 0^\circ$.

*Ecuaciones.*
La fuente ve la impedancia de la serie, y su tensión es $\mathbf{V} = \mathbf{I}\mathbf{Z}$:

$$
\mathbf{Z} = R + j\omega L + \frac{1}{j\omega C} = R + j\left(\omega L - \frac{1}{\omega C}\right),
\qquad
\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^* = \tfrac{1}{2}|\mathbf{I}|^2\,\mathbf{Z}
$$

*Solución.*

$$
\mathbf{S} = \tfrac{1}{2}I_o^2\left[R + j\left(\omega L - \frac{1}{\omega C}\right)\right]
$$

$P = \tfrac{1}{2}I_o^2 R$ y $Q = \tfrac{1}{2}I_o^2(\omega L - 1/\omega C)$, positiva si domina el inductor.

*Verificación.*
Conservación por elemento, con la misma corriente en los tres: el resistor absorbe $\tfrac{1}{2}I_o^2 R$, el inductor $j\tfrac{1}{2}I_o^2\omega L$ y el capacitor $-j\tfrac{1}{2}I_o^2/(\omega C)$; la suma es la $\mathbf{S}$ de arriba.
Caso límite: en resonancia, $\omega = 1/\sqrt{LC}$, la parte reactiva se anula y la fuente entrega sólo $\tfrac{1}{2}I_o^2 R$.
Con datos supuestos $R = 10\,\Omega$, $L = 0.1\,\text{H}$, $C = 1\,\text{mF}$, $\omega = 50\,\text{rad/s}$ e $I_o = 2\,\text{A}$: $\mathbf{Z} = 10 + j(5 - 20) = 10 - j15\,\Omega$, $\mathbf{V} = 20 - j30\,\text{V}$ y $\tfrac{1}{2}\mathbf{V}\mathbf{I}^* = 20 - j30\,\text{VA}$, lo mismo que la fórmula, $\tfrac{1}{2} \cdot 4 \cdot (10 - j15)$.
