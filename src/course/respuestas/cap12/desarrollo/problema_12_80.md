*Planteo.*
En el esquema, una fuente balanceada alimenta tres cargas balanceadas en paralelo: la carga 1 toma 6 kVA con fp 0.83 en atraso, la 2 es desconocida y la 3 toma 8 kW con fp 0.7071 en adelanto.
En conjunto toman 84.6 A eficaces de línea con 208 V eficaces de línea en las cargas y fp 0.8 en atraso.
Se pide la carga desconocida.

*Ecuaciones.*
La potencia compleja total sale de los datos de línea, y la de la carga 2 es lo que falta para completarla:

$$
\mathbf{S} = \sqrt{3}\,V_LI_L\angle\arccos 0.8, \qquad \mathbf{S}_2 = \mathbf{S} - \mathbf{S}_1 - \mathbf{S}_3
$$

*Solución.*
$\mathbf{S} = \sqrt{3} \cdot 208 \cdot 84.6\angle 36.8699^\circ = 30478.6\angle 36.8699^\circ = 24382.8 + j18287.1\,\text{VA}$.
Las otras dos cargas son $\mathbf{S}_1 = 6000\angle 33.9013^\circ = 4980 + j3346.58\,\text{VA}$ y $\mathbf{S}_3 = (8000/0.7071)\angle -45.0005^\circ = 8000 - j8000.15\,\text{VA}$, así que

$$
\mathbf{S}_2 = 11402.8 + j22940.7 = 25618.4\angle 63.57^\circ\,\text{VA}
$$

La carga 2 toma 25.6184 kVA con fp $\cos 63.57^\circ = 0.445104$ en atraso (11.4028 kW y 22.9407 kvar).

*Verificación.*
Corrientes de línea de cada carga, con $\mathbf{V}_{AN} = 120.089\angle 0^\circ\,\text{V}$ y $\mathbf{I}_k = (\mathbf{S}_k/3/\mathbf{V}_{AN})^*$: $16.6543\angle -33.9013^\circ$, $71.1095\angle -63.57^\circ$ y $31.404\angle 45.0005^\circ\,\text{A}$, cuya suma es $84.6\angle -36.8699^\circ\,\text{A}$, el dato de la corriente total con su fp.
