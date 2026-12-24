*Planteo.*
El puente inductivo es el de la figura 9.38 a): $R_1$ arriba a la izquierda, $R_2$ arriba a la derecha, el inductor patrón $L_s$ abajo a la izquierda y el desconocido $L_x$ abajo a la derecha, con la fuente entre los vértices izquierdo y derecho y el medidor entre el de arriba y el de abajo.
El puente se equilibra con $R_1 = 1.2\,\text{k}\Omega$, $R_2 = 500\,\Omega$ y $L_s = 250\,\text{mH}$; se pide $L_x$.

*Ecuaciones.*
En equilibrio el medidor no conduce, y los productos de los brazos opuestos son iguales:

$$
R_1\,(j\omega L_x) = R_2\,(j\omega L_s)
\;\Rightarrow\;
L_x = \frac{R_2}{R_1}\,L_s
$$

*Solución.*

$$
L_x = \frac{500}{1200} \cdot 250\,\text{mH} = 0.416667 \cdot 250\,\text{mH} = 104.167\,\text{mH}
$$

Como en el puente capacitivo, el factor $j\omega$ se cancela y el equilibrio no depende de la frecuencia.

*Verificación.*
A una frecuencia cualquiera, por ejemplo $\omega = 1000\,\text{rad/s}$, con 1 V de fuente y el vértice derecho como referencia: $L_s$ vale $j250\,\Omega$ y $L_x$, $j104.167\,\Omega$.
El vértice de arriba queda a $\dfrac{R_2}{R_1 + R_2} = \dfrac{500}{1700} = 0.294118\,\text{V}$ y el de abajo a $\dfrac{j104.167}{j250 + j104.167} = 0.294118\,\text{V}$, iguales: el medidor marca cero.
Los dos brazos de la izquierda y los dos de la derecha guardan la misma relación: a la izquierda $\omega L_s/R_1 = 250/1200 = 0.208333$ y a la derecha $\omega L_x/R_2 = 104.167/500 = 0.208333$.
No lleva netlist: la respuesta es el componente que equilibra el puente, no una magnitud que la simulación calcule.
