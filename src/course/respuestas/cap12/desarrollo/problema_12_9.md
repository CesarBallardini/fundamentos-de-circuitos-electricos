*Planteo.*
En el esquema, un sistema estrella-estrella de cuatro conductores con $\mathbf{V}_{an} = 120\angle 0^\circ$, $\mathbf{V}_{bn} = 120\angle -120^\circ$ y $\mathbf{V}_{cn} = 120\angle 120^\circ\,\text{V}$ (eficaces, secuencia abc) alimenta, por líneas de $1 + j2\,\Omega$, una carga de $19 + j13\,\Omega$ por fase; el neutro une $N$ con $n$ sin impedancia.
Se piden las corrientes de línea y la corriente del neutro $\mathbf{I}_n$, con el sentido de la figura (de $N$ a $n$).

*Ecuaciones.*
El neutro fija $\mathbf{V}_{Nn} = 0$, así que cada fase es un lazo aparte con la línea y la carga en serie:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_Y}, \qquad \mathbf{Z}_l + \mathbf{Z}_Y = 20 + j15 = 25\angle 36.8699^\circ\,\Omega,
\qquad \mathbf{I}_n = \mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c
$$

La última es la LCK en $N$: lo que llega por las tres líneas vuelve por el neutro.

*Solución.*

$$
\mathbf{I}_a = \frac{120\angle 0^\circ}{25\angle 36.8699^\circ} = 4.8\angle -36.8699^\circ = 3.84 - j2.88\,\text{A}
$$

$\mathbf{I}_b = 4.8\angle -156.87^\circ\,\text{A}$ e $\mathbf{I}_c = 4.8\angle 83.13^\circ\,\text{A}$.
Por ser una terna balanceada, $\mathbf{I}_n = 0$.

*Verificación.*
Suma en forma rectangular: $\mathbf{I}_b = -4.41415 - j1.88554\,\text{A}$ e $\mathbf{I}_c = 0.574153 + j4.76554\,\text{A}$; con $\mathbf{I}_a$, las partes reales suman $0$ y las imaginarias también.
Balance de potencia: las fuentes entregan $3 \cdot 120 \cdot 4.8 \cdot \cos 36.8699^\circ = 1382.4\,\text{W}$, lo mismo que disipan los resistores, $3 \cdot 4.8^2 \cdot 20 = 1382.4\,\text{W}$ (de ellos $1313.28\,\text{W}$ en la carga).
La netlist de la caja mide la corriente del neutro con una fuente de 0 V.
