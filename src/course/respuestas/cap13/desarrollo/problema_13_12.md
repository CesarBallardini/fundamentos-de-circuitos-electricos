*Planteo.*
En la figura 13.81, la bobina de 2 H va del borne superior a la de 6 H (punto arriba), que baja al borne inferior.
La de 6 H está acoplada (4 H) con la de 8 H (punto abajo), y esta se cierra sobre la bobina de 10 H, sin otra conexión con el primario.
Se pide la inductancia equivalente vista desde los bornes.

*Ecuaciones.*
El secundario es una malla con $L_8 + L_{10} = 18\,\text{H}$, y sólo la mutua la une al primario.
Con la corriente $i_1$ de entrada y la del secundario $i_2$, a una frecuencia cualquiera (se toma $\omega = 1\,\text{rad/s}$, donde la reactancia en ohms es la inductancia en henrios):

$$
\mathbf{V} = j(2 + 6)\,\mathbf{I}_1 \pm j4\,\mathbf{I}_2,
\qquad
0 = \pm j4\,\mathbf{I}_1 + j18\,\mathbf{I}_2
$$

El signo de la mutua depende de los puntos, pero aparece dos veces y el producto es siempre $+$: el secundario refleja $\omega^2M^2/(j\omega \cdot 18)$.

*Solución.*

$$
L_\text{eq} = 2 + 6 - \frac{M^2}{L_8 + L_{10}} = 8 - \frac{16}{18} = 7.11111\,\text{H}
$$

*Verificación.*
Por energía: con $i_2 = \mp(4/18)\,i_1$ (la corriente que el secundario establece), la energía almacenada es $\tfrac{1}{2} \cdot 8\,i_1^2 + \tfrac{1}{2} \cdot 18\,i_2^2 \pm 4\,i_1 i_2 = (4 + 0.444444 - 0.888889)\,i_1^2 = 3.55556\,i_1^2$, que es $\tfrac{1}{2}L_\text{eq} i_1^2$ con $L_\text{eq} = 7.11111\,\text{H}$.
Caso límite: sin acoplamiento ($M \to 0$) quedaría la serie de 2 H y 6 H, 8 H; el secundario en cortocircuito sobre sí mismo reduce la inductancia.
El coeficiente de acoplamiento es $4/\sqrt{6 \cdot 8} = 0.57735$, posible.
La netlist de la caja simula el circuito a $\omega = 1\,\text{rad/s}$ y da la misma inductancia.
