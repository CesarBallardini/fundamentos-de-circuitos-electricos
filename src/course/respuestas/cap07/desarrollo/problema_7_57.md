*Planteo.*
En la figura 7.123, entre el nodo superior y la línea inferior hay cinco ramas en paralelo: la fuente de 5 A (flecha hacia arriba), el resistor de 6 Ω, la llave, la rama de 5 Ω y 2.5 H con $i_1$ hacia abajo, y la rama de 20 Ω y 4 H con $i_2$ hacia abajo.
Según la flecha, la llave se cierra en $t = 0$; se pide $i_1(t)$ e $i_2(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, los inductores son cortocircuitos y la fuente ve los tres resistores en paralelo:

$$
v = \frac{5}{1/6 + 1/5 + 1/20} = \frac{5}{0.416667} = 12\,\text{V},
\qquad
i_1(0) = \frac{12}{5},
\qquad
i_2(0) = \frac{12}{20}
$$

Para $t > 0$, la llave cerrada pone el nodo superior a 0 V: la fuente y el de 6 Ω quedan en cortocircuito, y cada rama RL se descarga por la llave, sin influir en la otra, con su propia constante de tiempo:

$$
\tau_1 = \frac{2.5}{5},
\qquad
\tau_2 = \frac{4}{20}
$$

*Solución.*

$$
\tau_1 = 0.5\,\text{s},
\qquad
i_1(t) = 2.4e^{-2t}\,\text{A},
\qquad
\tau_2 = 0.2\,\text{s},
\qquad
i_2(t) = 0.6e^{-5t}\,\text{A}, \quad t > 0
$$

*Verificación.*
Para $t < 0$, la LCK en el nodo superior: $12/6 + 2.4 + 0.6 = 5\,\text{A}$.
Balance de energía de cada rama: el inductor de 2.5 H guarda $\tfrac{1}{2} \cdot 2.5 \cdot 2.4^2 = 7.2\,\text{J}$ y el de 5 Ω disipa $\int_0^\infty 5 \cdot 5.76e^{-4t}\,dt = 7.2\,\text{J}$; el de 4 H guarda $\tfrac{1}{2} \cdot 4 \cdot 0.6^2 = 0.72\,\text{J}$ y el de 20 Ω disipa $\int_0^\infty 20 \cdot 0.36e^{-10t}\,dt = 0.72\,\text{J}$.
