*Planteo.*
Por el terminal positivo de un dispositivo entra la corriente $i(t) = 3e^{-2t}$ A, y su tensión es $v(t) = 5\,di/dt$ V.
Se pide la carga que recibe entre 0 y 2 s, la potencia que absorbe y la energía que absorbe en los primeros 3 s.
Como la corriente entra por el terminal $+$, $v\,i$ es la potencia absorbida.
No hay circuito: un solo dispositivo con sus funciones de tensión y corriente.

*Ecuaciones.*

$$
q = \int_0^2 i\,dt, \qquad v = 5\frac{di}{dt}, \qquad p = v\,i, \qquad W = \int_0^3 p\,dt
$$

*Solución.*
a) La carga:

$$
q = \int_0^2 3e^{-2t}\,dt = 1.5\,(1 - e^{-4}) = 1.5\,(1 - 0.0183156) = 1.473\,\text{C}
$$

b) La tensión es $v = 5 \cdot (-6e^{-2t}) = -30e^{-2t}$ V, así que

$$
p = -30e^{-2t} \cdot 3e^{-2t} = -90e^{-4t}\,\text{W}
$$

c) La energía:

$$
W = \int_0^3 -90e^{-4t}\,dt = -22.5\,(1 - e^{-12}) = -22.4999\,\text{J} \approx -22.5\,\text{J}
$$

La potencia y la energía absorbidas son negativas: el dispositivo entrega energía.

*Verificación.*
Como $v = L\,di/dt$ con $L = 5\,\text{H}$, el dispositivo se comporta como un inductor, y la energía absorbida es el cambio de $\tfrac{1}{2} L i^2$:

$$
W = \tfrac{1}{2} \cdot 5 \cdot \left[i(3)^2 - i(0)^2\right] = 2.5\,(9e^{-12} - 9) = -22.5\,(1 - e^{-12})\,\text{J}
$$

el mismo resultado: el inductor devuelve la energía que tenía con 3 A.
Caso límite de a): la carga total hasta $t \to \infty$ sería $3/2 = 1.5\,\text{C}$; a los 2 s falta sólo $e^{-4} = 1.83\,\%$ de ella, y $1.5 \cdot 0.98168 = 1.473\,\text{C}$.
