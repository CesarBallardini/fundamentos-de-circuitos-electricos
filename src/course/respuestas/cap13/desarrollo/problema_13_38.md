*Planteo.*
Un transformador de 4 kVA y 2300/230 V eficaces tiene una impedancia equivalente de $2\angle 10^\circ\,\Omega$ del lado primario, en serie con un transformador ideal; la carga del secundario tiene factor de potencia 0.6 en adelanto (esquema propio).
Se pide la impedancia de entrada.
El enunciado no da el tamaño de la carga: se supone que toma los 4 kVA nominales a 230 V.

*Ecuaciones.*
La razón es $n = 230/2300 = 0.1$.
Con fp 0.6 en adelanto el ángulo de la carga es $-\arccos 0.6 = -53.1301^\circ$, y con la potencia aparente nominal a 230 V:

$$
\mathbf{Z}_L = \frac{V_2^2}{|\mathbf{S}|}\angle -53.1301^\circ,
\qquad
\mathbf{Z}_\text{ent} = 2\angle 10^\circ + \frac{\mathbf{Z}_L}{n^2}
$$

*Solución.*

$$
\mathbf{Z}_L = \frac{230^2}{4000}\angle -53.1301^\circ = 13.225\angle -53.1301^\circ = 7.935 - j10.58\,\Omega
$$

La carga reflejada es $\mathbf{Z}_L/0.01 = 793.5 - j1058\,\Omega$, y $2\angle 10^\circ = 1.96962 + j0.347296\,\Omega$:

$$
\mathbf{Z}_\text{ent} = 795.47 - j1057.65 = 1323.41\angle -53.0529^\circ\,\Omega
$$

*Verificación.*
Con 2300 V aplicados, $\mathbf{I}_1 = 2300/\mathbf{Z}_\text{ent} = 1.73794\angle 53.0529^\circ\,\text{A}$ y la fuente entrega $3997.26\,\text{VA}$, apenas menos que los 4 kVA nominales porque la impedancia serie toma parte de la tensión: la carga queda con $|\mathbf{V}_2| = 10 \cdot 1.73794 \cdot 13.225 = 229.843\,\text{V}$.
El factor de potencia de entrada, $\cos 53.0529^\circ = 0.601078$ en adelanto, es casi el de la carga, porque la carga reflejada es unas 660 veces mayor que la impedancia serie.
La netlist de la caja simula el circuito con una fuente de prueba y da la misma impedancia.
