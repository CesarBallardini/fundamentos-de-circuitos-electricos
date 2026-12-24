*Planteo.*
El puente capacitivo es el de la figura 9.38 b): $R_1$ arriba a la izquierda, $R_2$ arriba a la derecha, el capacitor patrón $C_s$ abajo a la izquierda y el desconocido $C_x$ abajo a la derecha, con la fuente entre los vértices izquierdo y derecho y el medidor entre el de arriba y el de abajo.
El puente se equilibra con $R_1 = 100\,\Omega$, $R_2 = 2\,\text{k}\Omega$ y $C_s = 40\,\mu\text{F}$; se pide $C_x$.

*Ecuaciones.*
En equilibrio el medidor no conduce, y la condición del puente general ($\mathbf{Z}_2\mathbf{Z}_3 = \mathbf{Z}_1\mathbf{Z}_x$) iguala los productos de los brazos opuestos:

$$
R_1\,\frac{1}{j\omega C_x} = R_2\,\frac{1}{j\omega C_s}
\;\Rightarrow\;
C_x = \frac{R_1}{R_2}\,C_s
$$

*Solución.*

$$
C_x = \frac{100}{2000} \cdot 40\,\mu\text{F} = 0.05 \cdot 40\,\mu\text{F} = 2\,\mu\text{F}
$$

El factor $j\omega$ se cancela: el equilibrio no depende de la frecuencia.

*Verificación.*
A una frecuencia cualquiera, por ejemplo $\omega = 1000\,\text{rad/s}$, con 1 V de fuente y el vértice derecho como referencia: $C_s$ vale $-j25\,\Omega$ y $C_x$, $-j500\,\Omega$.
El vértice de arriba queda a $\dfrac{R_2}{R_1 + R_2} = \dfrac{2000}{2100} = 0.952381\,\text{V}$ y el de abajo a $\dfrac{-j500}{-j25 - j500} = 0.952381\,\text{V}$: los dos extremos del medidor están a la misma tensión.
Coherencia: del lado derecho el resistor es 20 veces el del izquierdo, así que la reactancia de $C_x$ también tiene que ser 20 veces la de $C_s$, y su capacitancia 20 veces menor.
No lleva netlist: la respuesta es el componente que equilibra el puente, no una magnitud que la simulación calcule.
