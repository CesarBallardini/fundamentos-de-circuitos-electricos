*Planteo.*
En la figura 12.76, una red de cuatro hilos ($a$, $b$, $c$ y el neutro $d$) de 440 V de línea, secuencia abc, alimenta un motor en delta que toma 4 kVA con fp 0.72 en atraso, un capacitor de 1.8 kvar entre las líneas $a$ y $b$, y focos de 800 W entre la línea $c$ y el neutro.
Con $\mathbf{V}_{an} = V_p\angle 0^\circ$, se piden $\mathbf{I}_a$, $\mathbf{I}_b$, $\mathbf{I}_c$ e $\mathbf{I}_n$, con las flechas de la figura (hacia las cargas).

*Ecuaciones.*
Cada carga se resuelve con su potencia compleja y su tensión, $\mathbf{I} = (\mathbf{S}/\mathbf{V})^*$, y las corrientes de línea son la superposición:
el motor, balanceado, toma $\mathbf{S}_m/3$ por fase de su estrella equivalente; el capacitor, $-j1800\,\text{VA}$ con $\mathbf{V}_{ab}$, lleva $\mathbf{I}_C$ de $a$ a $b$; los focos, $800\,\text{W}$ con $\mathbf{V}_{cn}$, llevan $\mathbf{I}_F$ de $c$ al neutro.

$$
\mathbf{I}_a = \mathbf{I}_{ma} + \mathbf{I}_C, \qquad \mathbf{I}_b = \mathbf{I}_{mb} - \mathbf{I}_C, \qquad \mathbf{I}_c = \mathbf{I}_{mc} + \mathbf{I}_F, \qquad \mathbf{I}_n = -\mathbf{I}_F
$$

*Solución.*
$V_p = 440/\sqrt{3} = 254.034\,\text{V}$ y $\mathbf{S}_m = 4000\angle 43.9455^\circ = 2880 + j2775.9\,\text{VA}$; el motor toma $5.24864\,\text{A}$ por línea, atrasados 43.9455° respecto de cada tensión de fase: $\mathbf{I}_{ma} = 3.77902 - j3.64242$, $\mathbf{I}_{mb} = -5.04394 - j1.45152$ e $\mathbf{I}_{mc} = 1.26492 + j5.09394\,\text{A}$.
Con $\mathbf{V}_{ab} = 440\angle 30^\circ\,\text{V}$, $\mathbf{I}_C = (-j1800/440\angle 30^\circ)^* = 4.09091\angle 120^\circ\,\text{A}$; con $\mathbf{V}_{cn} = 254.034\angle 120^\circ\,\text{V}$, $\mathbf{I}_F = 3.14918\angle 120^\circ\,\text{A}$.

$$
\mathbf{I}_a = 1.73642\angle -3.28785^\circ\,\text{A}, \qquad \mathbf{I}_b = 5.82533\angle -120.98^\circ\,\text{A}
$$

$$
\mathbf{I}_c = 7.82734\angle 92.2674^\circ\,\text{A}, \qquad \mathbf{I}_n = 3.14918\angle -60^\circ\,\text{A}
$$

$\mathbf{I}_n$ es la corriente de los focos cambiada de signo, porque su flecha apunta hacia las cargas.

*Verificación.*
Las cuatro corrientes que entran a las cargas suman cero: $1.73357 - 2.99848 - 0.309674 + 1.57459 = 0$ y $-0.099588 - 4.99435 + 7.82121 - 2.72727 = 0$.
Balance de potencia: $\sum \mathbf{V}_{xn}\mathbf{I}_x^* = 3680 + j975.896\,\text{VA}$, igual a $\mathbf{S}_m - j1800 + 800$.
