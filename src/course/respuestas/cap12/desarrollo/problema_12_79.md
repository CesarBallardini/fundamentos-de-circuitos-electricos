*Planteo.*
En el esquema, un generador balanceado de secuencia abc con $\mathbf{V}_{an} = 255\angle 0^\circ\,\text{V}$ alimenta, por líneas de $2\,\Omega$, un motor de inducción representado por una estrella balanceada de $12 + j5\,\Omega$ por fase.
Se piden las corrientes de línea y las tensiones de la carga.

*Ecuaciones.*
El sistema estrella-estrella es balanceado: el equivalente por fase es la fuente, la línea y la carga en serie, y las otras fases se obtienen girando 120°:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{2 + 12 + j5}, \qquad \mathbf{V}_{AN} = \mathbf{I}_a(12 + j5)
$$

*Solución.*
Con $14 + j5 = 14.8661\angle 19.6538^\circ\,\Omega$:

$$
\mathbf{I}_a = 17.1532\angle -19.6538^\circ\,\text{A}, \qquad \mathbf{I}_b = 17.1532\angle -139.654^\circ\,\text{A}, \qquad \mathbf{I}_c = 17.1532\angle 100.346^\circ\,\text{A}
$$

Con $12 + j5 = 13\angle 22.6199^\circ\,\Omega$:

$$
\mathbf{V}_{AN} = 222.991\angle 2.96604^\circ\,\text{V}, \qquad \mathbf{V}_{BN} = 222.991\angle -117.034^\circ\,\text{V}, \qquad \mathbf{V}_{CN} = 222.991\angle 122.966^\circ\,\text{V}
$$

*Verificación.*
LTK en la fase a: la caída en la línea, $2\mathbf{I}_a = 32.3077 - j11.5385\,\text{V}$, más $\mathbf{V}_{AN} = 222.692 + j11.5385\,\text{V}$ da $255\angle 0^\circ\,\text{V}$.
Balance de potencia: el generador entrega $3\mathbf{V}_{an}\mathbf{I}_a^* = 12357.7 + j4413.46\,\text{VA}$; las líneas disipan $3 \cdot 17.1532^2 \cdot 2 = 1765.38\,\text{W}$ y el motor absorbe $10592.3 + j4413.46\,\text{VA}$.
La netlist de la caja simula las tres fases.
