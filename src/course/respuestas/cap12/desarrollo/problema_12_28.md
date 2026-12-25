*Planteo.*
En el esquema, una carga balanceada en estrella con $\mathbf{Z}_1 = \mathbf{Z}_2 = \mathbf{Z}_3 = 25\angle 30^\circ\,\Omega$ recibe tensiones de línea de 440 V eficaces, 60 Hz, en secuencia positiva.
Se piden las corrientes de línea y las tensiones de fase de la carga; se toma $\mathbf{V}_{AB} = 440\angle 0^\circ\,\text{V}$ como referencia (la nota de la respuesta lo dice).

*Ecuaciones.*
En una estrella balanceada de secuencia abc, la tensión de fase atrasa $30^\circ$ a la de línea y es $\sqrt{3}$ veces menor; la corriente sale de la ley de Ohm en cada fase:

$$
\mathbf{V}_{AN} = \frac{\mathbf{V}_{AB}}{\sqrt{3}\angle 30^\circ}, \qquad \mathbf{I}_a = \frac{\mathbf{V}_{AN}}{\mathbf{Z}_1}
$$

La frecuencia no interviene, porque la impedancia está dada.

*Solución.*

$$
\mathbf{V}_{AN} = \frac{440\angle 0^\circ}{\sqrt{3}\angle 30^\circ} = 254.034\angle -30^\circ\,\text{V}, \quad \mathbf{V}_{BN} = 254.03\angle -150^\circ\,\text{V}, \quad \mathbf{V}_{CN} = 254.03\angle 90^\circ\,\text{V}
$$

$$
\mathbf{I}_a = \frac{254.034\angle -30^\circ}{25\angle 30^\circ} = 10.1614\angle -60^\circ\,\text{A}, \quad \mathbf{I}_b = 10.161\angle 180^\circ\,\text{A}, \quad \mathbf{I}_c = 10.161\angle 60^\circ\,\text{A}
$$

*Verificación.*
$\mathbf{V}_{AN} - \mathbf{V}_{BN} = (220 - j127.017) - (-220 - j127.017) = 440\,\text{V}$, la tensión de línea de referencia.
Potencia promedio de dos maneras: $3V_pI_p\cos 30^\circ = 3 \cdot 254.034 \cdot 10.1614 \cdot 0.866025 = 6706.50\,\text{W}$ y $\sqrt{3}\,V_LI_L\cos 30^\circ = \sqrt{3} \cdot 440 \cdot 10.1614 \cdot 0.866025 = 6706.50\,\text{W}$.
La netlist de la caja simula la carga con su fuente.
