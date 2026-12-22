*Planteo.*
La figura 1.24 da la carga que recorre un alambre: sube en línea recta de 0 a 50 C entre 0 y 2 s, baja en línea recta hasta $-50$ C en 6 s (pasa por cero en 4 s) y vuelve a 0 en 8 s.
Se pide la corriente; como la carga es poligonal, la corriente es constante en cada tramo y basta dar esos valores para trazarla.
No hay circuito: sólo la relación entre carga y corriente.

*Ecuaciones.*

$$
i = \frac{dq}{dt} = \frac{\Delta q}{\Delta t} \quad \text{en cada tramo recto}
$$

*Solución.*

$$
\begin{aligned}
0 < t < 2\,\text{s}\text{:}\quad & i = \frac{50 - 0}{2 - 0} = 25\,\text{A} \\
2 < t < 6\,\text{s}\text{:}\quad & i = \frac{-50 - 50}{6 - 2} = -25\,\text{A} \\
6 < t < 8\,\text{s}\text{:}\quad & i = \frac{0 - (-50)}{8 - 6} = 25\,\text{A}
\end{aligned}
$$

La gráfica de la corriente es una onda rectangular: 25 A entre 0 y 2 s, $-25$ A entre 2 y 6 s y 25 A entre 6 y 8 s.

*Verificación.*
Integrando la corriente se recupera la carga de la figura: $q(2) = 25 \cdot 2 = 50\,\text{C}$, $q(4) = 50 - 25 \cdot 2 = 0$, $q(6) = 50 - 25 \cdot 4 = -50\,\text{C}$ y $q(8) = -50 + 25 \cdot 2 = 0$.
El área neta de la corriente entre 0 y 8 s es nula porque la carga empieza y termina en cero.
