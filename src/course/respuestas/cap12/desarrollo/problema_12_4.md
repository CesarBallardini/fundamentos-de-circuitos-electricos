*Planteo.*
Una fuente trifásica balanceada en secuencia abc, con tensión de línea de 200 V eficaces, alimenta sin impedancia de línea una carga en estrella de $40\angle 30^\circ\,\Omega$ por fase.
Se piden las corrientes de línea $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$ del esquema.
La fuente se representa por su estrella equivalente y se toma $\mathbf{V}_{an}$ como referencia (la nota de la respuesta lo dice).

*Ecuaciones.*
Equivalente por fase: la tensión de fase es $V_p = V_L/\sqrt{3}$ y, con la carga balanceada, los neutros $n$ y $N$ están al mismo potencial, así que

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}, \qquad \mathbf{I}_b = \mathbf{I}_a\angle -120^\circ, \qquad \mathbf{I}_c = \mathbf{I}_a\angle 120^\circ
$$

*Solución.*
$V_p = 200/\sqrt{3} = 115.470\,\text{V}$, así que $\mathbf{V}_{an} = 115.470\angle 0^\circ\,\text{V}$ y

$$
\mathbf{I}_a = \frac{115.470\angle 0^\circ}{40\angle 30^\circ} = 2.88675\angle -30^\circ\,\text{A}
$$

$$
\mathbf{I}_b = 2.8868\angle -150^\circ\,\text{A}, \qquad \mathbf{I}_c = 2.8868\angle 90^\circ\,\text{A}
$$

*Verificación.*
Potencia promedio de dos maneras: por fase, $3V_pI_p\cos 30^\circ = 3 \cdot 115.470 \cdot 2.88675 \cdot 0.866025 = 866.025\,\text{W}$; con las magnitudes de línea, $\sqrt{3}\,V_LI_L\,\text{fp} = \sqrt{3} \cdot 200 \cdot 2.88675 \cdot 0.866025 = 866.025\,\text{W}$; y en la parte resistiva de la carga, $3 \cdot 2.88675^2 \cdot 34.6410 = 866.025\,\text{W}$.
Las tres corrientes de línea suman cero, de modo que un neutro no llevaría corriente.
La netlist de la caja simula las tres fases y da las mismas corrientes.
