*Planteo.*
En la figura 12.49, un generador trifásico en estrella de secuencia positiva, con $\mathbf{V}_{an} = 400\angle 60^\circ\,\text{V}$ (eficaces), alimenta sin impedancia de línea una delta con un resistor de 12 Ω y una reactancia de $j9\,\Omega$ en serie en cada rama.
Se piden las corrientes de fase de la carga $\mathbf{I}_{AB}$, $\mathbf{I}_{BC}$ e $\mathbf{I}_{CA}$.

*Ecuaciones.*
Sin impedancia de línea, cada rama de la delta está sobre una tensión de línea del generador:

$$
\mathbf{V}_{AB} = \sqrt{3}\,\mathbf{V}_{an}\angle 30^\circ, \qquad \mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_\Delta}, \qquad \mathbf{Z}_\Delta = 12 + j9 = 15\angle 36.8699^\circ\,\Omega
$$

*Solución.*
$\mathbf{V}_{AB} = \sqrt{3} \cdot 400\angle 90^\circ = 692.820\angle 90^\circ\,\text{V}$, y

$$
\mathbf{I}_{AB} = \frac{692.820\angle 90^\circ}{15\angle 36.8699^\circ} = 46.188\angle 53.1301^\circ = 27.7128 + j36.9504\,\text{A}
$$

$$
\mathbf{I}_{BC} = 46.188\angle -66.87^\circ\,\text{A}, \qquad \mathbf{I}_{CA} = 46.188\angle 173.13^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia: las ramas disipan $3 \cdot 46.188^2 \cdot 12 = 76\,800\,\text{W}$.
Del lado del generador, la corriente de línea es $\mathbf{I}_a = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ = 80\angle 23.1301^\circ\,\text{A}$ y las tres fases entregan $3\mathbf{V}_{an}\mathbf{I}_a^* = 76\,800 + j57\,600\,\text{VA}$, con la reactiva igual a $3 \cdot 46.188^2 \cdot 9$.
La netlist de la caja simula el generador y la delta.
