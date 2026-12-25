*Planteo.*
En la figura 12.61, una fuente en estrella de secuencia abc con $V_p = 240\,\text{V}$ eficaces ($\mathbf{V}_{an} = 240\angle 0^\circ$, $\mathbf{V}_{bn} = 240\angle -120^\circ$, $\mathbf{V}_{cn} = 240\angle 120^\circ\,\text{V}$) alimenta, sin conductor de neutro, una estrella desbalanceada: una bobina de $j100\,\Omega$ en la fase a, $60\,\Omega$ en la b y $80\,\Omega$ en la c.
Se piden a) las corrientes $\mathbf{I}_a$, $\mathbf{I}_b$, $\mathbf{I}_c$ y b) la potencia total que recibe la carga.
Errata del enunciado: la rama de la fase a se dibuja como bobina y se rotula 100 Ω; se toma $j100\,\Omega$, y al final se da también la lectura como resistor.

*Ecuaciones.*
Sin neutro, el centro $N$ de la carga flota; su tensión respecto de $n$ sale del teorema de Millman (la LCK en $N$):

$$
\mathbf{V}_{Nn} = \frac{\mathbf{V}_{an}/\mathbf{Z}_A + \mathbf{V}_{bn}/\mathbf{Z}_B + \mathbf{V}_{cn}/\mathbf{Z}_C}{1/\mathbf{Z}_A + 1/\mathbf{Z}_B + 1/\mathbf{Z}_C}, \qquad \mathbf{I}_a = \frac{\mathbf{V}_{an} - \mathbf{V}_{Nn}}{\mathbf{Z}_A}, \text{ etc.}
$$

Sólo los resistores absorben potencia promedio: $P = |\mathbf{I}_b|^2 \cdot 60 + |\mathbf{I}_c|^2 \cdot 80$.

*Solución.*
El numerador vale $-3.5 - j3.26603\,\text{A}$ y el denominador $0.0291667 - j0.01\,\text{S}$, así que

$$
\mathbf{V}_{Nn} = -73.0235 - j137.015 = 155.259\angle -118.056^\circ\,\text{V}
$$

a) Las corrientes son

$$
\mathbf{I}_a = 3.41697\angle -66.3604^\circ\,\text{A}, \qquad \mathbf{I}_b = 1.41656\angle -123.553^\circ\,\text{A}, \qquad \mathbf{I}_c = 4.35057\angle 97.757^\circ\,\text{A}
$$

b) La bobina absorbe $3.41697^2 \cdot j100 = j1167.57\,\text{VA}$, el resistor de la fase b 120.398 W y el de la c 1514.20 W:

$$
P = 1634.59\,\text{W}, \qquad \mathbf{S} = 1634.59 + j1167.57\,\text{VA}
$$

Con la rama de la fase a como resistor de $100\,\Omega$, $\mathbf{V}_{Nn} = 35.7447\angle -141.787^\circ\,\text{V}$, $\mathbf{I}_a = 2.68995\angle 4.715^\circ\,\text{A}$, $\mathbf{I}_b = 3.45389\angle -116.33^\circ\,\text{A}$, $\mathbf{I}_c = 3.09558\angle 111.787^\circ\,\text{A}$ y $P = 2205.96\,\text{W}$.

*Verificación.*
Las tres corrientes suman cero, en las dos lecturas, como debe ser sin neutro.
Balance de potencia: las fuentes entregan $\sum \mathbf{V}_{xn}\mathbf{I}_x^* = 1634.59 + j1167.57\,\text{VA}$, la misma $\mathbf{S}$ de la carga.
La respuesta impresa en el apéndice G, 2.69∠4.71° A, 3.454∠−116.33° A, 3.096∠111.78° A y 2.205 kW, toma la rama de la fase a como resistor de $100\,\Omega$: coincide con la segunda lectura.
La netlist de la caja simula las dos lecturas.
