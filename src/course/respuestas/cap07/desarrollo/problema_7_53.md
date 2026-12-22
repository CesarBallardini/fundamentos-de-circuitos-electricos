*Planteo.*
En la figura 7.119 *a*), la fuente de 25 V ($+$ arriba) y el resistor de 3 Ω llegan al nodo $m$, del que sale el resistor de 2 Ω hacia el inductor de 4 H, con $i$ hacia abajo; entre $m$ y la línea inferior está la llave, que según la flecha se cierra en $t = 0$.
En la figura 7.119 *b*), la fuente de 6 A (flecha hacia arriba) y el resistor de 4 Ω están en paralelo a la izquierda; la llave del conductor superior, que según la flecha se abre en $t = 0$, los une con el resistor de 2 Ω y el inductor de 3 H, con $i$ hacia abajo.
Se pide la corriente del inductor para $t < 0$ y $t > 0$ en cada circuito.

*Ecuaciones.*
Antes de la maniobra, en cd, el inductor es un cortocircuito; después, se descarga en la resistencia que le queda, con $\tau = L/R$ e $i(\infty) = 0$.

a) Antes, la malla única tiene $3 + 2\,\Omega$: $i(0) = 25/5\,\text{A}$.
Después, la llave une $m$ con la línea inferior: el inductor queda en una malla con el de 2 Ω y la llave, separado de la fuente, y $\tau = 4/2\,\text{s}$.

b) Antes, el inductor pone en cortocircuito a los resistores de 4 Ω y 2 Ω, y toma los 6 A de la fuente: $i(0) = 6\,\text{A}$.
Después, la llave abierta deja al inductor con el de 2 Ω, y $\tau = 3/2\,\text{s}$.

*Solución.*
a)

$$
i = 5\,\text{A}\ (t < 0),
\qquad
i(t) = 5e^{-t/2}\,\text{A}\ (t > 0)
$$

b)

$$
i = 6\,\text{A}\ (t < 0),
\qquad
i(t) = 6e^{-t/1.5} = 6e^{-0.6667t}\,\text{A}\ (t > 0)
$$

*Verificación.*
Balance de energía en cada descarga.
a) El inductor guarda $\tfrac{1}{2} \cdot 4 \cdot 5^2 = 50\,\text{J}$, y el de 2 Ω disipa $\int_0^\infty 2 \cdot 25e^{-t}\,dt = 50\,\text{J}$.
b) El inductor guarda $\tfrac{1}{2} \cdot 3 \cdot 6^2 = 54\,\text{J}$, y el de 2 Ω disipa $\int_0^\infty 2 \cdot 36e^{-4t/3}\,dt = 72 \cdot 0.75 = 54\,\text{J}$.
