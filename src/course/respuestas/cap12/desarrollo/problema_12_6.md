*Planteo.*
En la figura 12.41, una fuente en estrella de secuencia abc, con $\mathbf{V}_{an} = 220\angle 0^\circ$, $\mathbf{V}_{bn} = 220\angle -120^\circ$ y $\mathbf{V}_{cn} = 220\angle 120^\circ\,\text{V}$ (eficaces, $-$ en $n$), se une sin impedancia de línea a una carga en estrella de $10 + j5\,\Omega$ por fase (resistor de 10 Ω y reactancia de $j5\,\Omega$ de cada borne $A$, $B$, $C$ al neutro $N$).
Se piden las corrientes de línea, las tensiones de línea y las tensiones de la carga.

*Ecuaciones.*
El sistema es balanceado: $N$ queda al potencial de $n$ y cada fase es un circuito aparte.
Con $\mathbf{Z}_Y = 10 + j5 = 11.1803\angle 26.5651^\circ\,\Omega$,

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}, \qquad \mathbf{V}_{ab} = \sqrt{3}\,\mathbf{V}_{an}\angle 30^\circ, \qquad \mathbf{V}_{AN} = \mathbf{I}_a\mathbf{Z}_Y
$$

y las magnitudes de las fases b y c se giran $-120^\circ$ y $+120^\circ$.

*Solución.*

$$
\mathbf{I}_a = \frac{220\angle 0^\circ}{11.1803\angle 26.5651^\circ} = 17.6 - j8.8 = 19.6774\angle -26.5651^\circ\,\text{A}
$$

$\mathbf{I}_b = 19.677\angle -146.57^\circ\,\text{A}$ e $\mathbf{I}_c = 19.677\angle 93.43^\circ\,\text{A}$.
Las tensiones de línea son $\mathbf{V}_{ab} = 381.051\angle 30^\circ$, $\mathbf{V}_{bc} = 381.05\angle -90^\circ$ y $\mathbf{V}_{ca} = 381.05\angle 150^\circ\,\text{V}$.
Sin impedancia de línea, cada fase de la carga recibe la tensión de fase de la fuente: $\mathbf{V}_{AN} = 220\angle 0^\circ$, $\mathbf{V}_{BN} = 220\angle -120^\circ$ y $\mathbf{V}_{CN} = 220\angle 120^\circ\,\text{V}$.

*Verificación.*
La potencia que entregan las fuentes, $3\mathbf{V}_{an}\mathbf{I}_a^* = 3 \cdot 220\,(17.6 + j8.8) = 11\,616 + j5808\,\text{VA}$, es la que disipan los resistores, $3 \cdot 19.6774^2 \cdot 10 = 11\,616\,\text{W}$, y coincide con $\sqrt{3}\,V_LI_L\cos\theta = \sqrt{3} \cdot 381.051 \cdot 19.6774 \cdot \cos 26.5651^\circ = 11\,616\,\text{W}$.
$\mathbf{I}_a\mathbf{Z}_Y = (17.6 - j8.8)(10 + j5) = 220\,\text{V}$, la tensión de fase.
La netlist de la caja simula las tres fases.
