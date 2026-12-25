*Planteo.*
El problema pide resolver con un simulador el circuito del problema 12.10 (figura 12.43): una fuente en estrella de 220 V eficaces por fase, secuencia abc, alimenta por líneas de $2\,\Omega$ una estrella desbalanceada de $25 - j10\,\Omega$ en la fase a, $20\,\Omega$ en la b y $10 + j5\,\Omega$ en la c, con un neutro sin impedancia.
Se piden las corrientes de línea y la del neutro, contada de $N$ hacia $n$.

*Ecuaciones.*
La netlist de la caja trabaja a $\omega = 1\,\text{rad/s}$: $-j10\,\Omega$ es un capacitor de 0.1 F y $j5\,\Omega$ una bobina de 5 H; el neutro es una fuente de 0 V, que mide su corriente.
El análisis nodal de la red completa tiene como incógnitas los bornes $A$, $B$, $C$ de la carga; como el neutro fija $N$ al potencial de $n$, cada ecuación tiene una sola incógnita y queda la ley de Ohm por fase:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{2 + \mathbf{Z}_A}, \quad \mathbf{I}_b = \frac{\mathbf{V}_{bn}}{2 + \mathbf{Z}_B}, \quad \mathbf{I}_c = \frac{\mathbf{V}_{cn}}{2 + \mathbf{Z}_C}, \qquad \mathbf{I}_n = \mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c
$$

*Solución.*
Las impedancias de cada fase son $27 - j10 = 28.7924\angle -20.3231^\circ$, $22\angle 0^\circ$ y $12 + j5 = 13\angle 22.6199^\circ\,\Omega$:

$$
\mathbf{I}_a = 7.64092\angle 20.3231^\circ\,\text{A}, \qquad \mathbf{I}_b = 10\angle -120^\circ\,\text{A}, \qquad \mathbf{I}_c = 16.9231\angle 97.3801^\circ\,\text{A}
$$

$$
\mathbf{I}_n = 7.16526 + j2.6538 - 5 - j8.66025 - 2.1738 + j16.7829 = -0.0085398 + j10.7764 = 10.7764\angle 90.0454^\circ\,\text{A}
$$

La simulación da los mismos valores, los del problema 12.10.

*Verificación.*
Balance de potencia: las fuentes entregan $\sum \mathbf{V}_{xn}\mathbf{I}_x^* = 7213.04 + j848.117\,\text{VA}$; las líneas disipan $2(7.64092^2 + 10^2 + 16.9231^2) = 889.548\,\text{W}$ y la carga absorbe $6323.5 + j848.117\,\text{VA}$.
