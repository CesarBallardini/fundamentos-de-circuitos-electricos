*Planteo.*
En el esquema, una fuente balanceada de 240 V eficaces de línea entrega en total 8 kVA con factor de potencia 0.6 en atraso a dos cargas en estrella en paralelo; la carga 1 toma 3 kW con fp 1.
Se pide la impedancia por fase $\mathbf{Z}_2$ de la carga 2.

*Ecuaciones.*
Las potencias complejas de cargas en paralelo se suman, así que la de la carga 2 es la diferencia entre el total y la carga 1.
Cada fase de la estrella recibe $V_p = 240/\sqrt{3} = 138.564\,\text{V}$ y toma un tercio de esa potencia:

$$
\mathbf{S}_2 = \mathbf{S} - \mathbf{S}_1, \qquad \mathbf{Z}_2 = \frac{V_p^2}{(\mathbf{S}_2/3)^*}
$$

*Solución.*
$\mathbf{S} = 8000\angle 53.1301^\circ = 4800 + j6400\,\text{VA}$ y $\mathbf{S}_1 = 3000\,\text{VA}$, así que

$$
\mathbf{S}_2 = 1800 + j6400 = 6648.31\angle 74.2914^\circ\,\text{VA}, \qquad \mathbf{S}_2/3 = 600 + j2133.33\,\text{VA}
$$

$$
\mathbf{Z}_2 = \frac{138.564^2}{600 - j2133.33} = \frac{19200}{600 - j2133.33} = 2.3457 + j8.34027 = 8.66386\angle 74.2914^\circ\,\Omega
$$

*Verificación.*
Corrientes de fase, con $\mathbf{V}_{AN} = 138.564\angle 0^\circ\,\text{V}$: la carga 1 es un resistor de $V_p^2/1000 = 19.2\,\Omega$ por fase y toma $7.21688\,\text{A}$; la carga 2 toma $\mathbf{V}_{AN}/\mathbf{Z}_2 = 4.33013 - j15.396\,\text{A}$.
La corriente de línea es la suma, $11.547 - j15.396 = 19.245\angle -53.1301^\circ\,\text{A}$: $\sqrt{3} \cdot 240 \cdot 19.245 = 8000\,\text{VA}$ y $\cos 53.1301^\circ = 0.6$, los datos del total.
