*Planteo.*
Por el terminal positivo de un elemento entra la carga $q = 10 \sin 4\pi t$ mC, y la tensión del elemento (de $+$ a $-$) es $v = 10 \sin 4\pi t$ V.
Se pide la potencia que recibe en $t = 0.3\,\text{s}$ y la energía que recibe entre 0 y 0.6 s.
Como la corriente entra por el terminal $+$, el producto $v\,i$ es la potencia absorbida (convención pasiva).
No hay circuito: un solo elemento con sus funciones de carga y tensión.

*Ecuaciones.*

$$
i = \frac{dq}{dt}, \qquad p = v\,i, \qquad W = \int_0^{0.6} p\,dt
$$

*Solución.*
La corriente es $i = 10 \cdot 4\pi \cos 4\pi t = 40\pi \cos 4\pi t\,\text{mA}$, y con $\sin x \cos x = \tfrac{1}{2}\sin 2x$:

$$
p = 10 \sin 4\pi t \cdot 0.04\pi \cos 4\pi t = 0.2\pi \sin 8\pi t\,\text{W}
$$

a) $p(0.3) = 0.2\pi \sin 2.4\pi = 0.2\pi \sin 0.4\pi = 0.6283 \cdot 0.95106 = 0.5976\,\text{W}$.

b) La integral de la potencia:

$$
W = \frac{0.2\pi}{8\pi}\left[1 - \cos(8\pi \cdot 0.6)\right] = 0.025\,(1 - \cos 0.8\pi) = 0.025\,(1 + 0.809017) = 0.045225\,\text{J} = 45.23\,\text{mJ}
$$

*Verificación.*
a) Con los factores por separado: $v(0.3) = 10 \sin 1.2\pi = -5.87785\,\text{V}$ e $i(0.3) = 40\pi \cos 1.2\pi = -101.664\,\text{mA}$, y su producto es $0.5976\,\text{W}$: los dos son negativos y el elemento absorbe potencia.
b) La carga y la tensión son proporcionales, $q = C v$ con $C = 10\,\text{mC}/10\,\text{V} = 1\,\text{mF}$: el elemento se comporta como un capacitor, y la energía recibida es el aumento de $\tfrac{1}{2} C v^2$.
Como $v(0) = 0$ y $v(0.6) = 10 \sin 2.4\pi$:

$$
W = \tfrac{1}{2} \cdot 10^{-3} \cdot 100 \sin^2 0.4\pi = 0.05 \cdot 0.904508 = 0.045225\,\text{J}
$$
