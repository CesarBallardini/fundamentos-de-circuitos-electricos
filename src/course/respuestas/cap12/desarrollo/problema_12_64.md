*Planteo.*
El problema pide resolver con un simulador el circuito de la figura 12.58 (el del problema 12.39): una fuente en delta de 100 V eficaces, secuencia abc, alimenta por líneas de $5\,\Omega$ una delta desbalanceada con $8 - j6\,\Omega$ entre $A$ y $B$, $10\,\Omega$ entre $B$ y $C$, y $4 + j3\,\Omega$ entre $C$ y $A$.
Se piden las corrientes de línea y las de fase de la carga.

*Ecuaciones.*
La netlist de la caja trabaja a $\omega = 1\,\text{rad/s}$ ($-j6\,\Omega$ es un capacitor de 1/6 F y $j3\,\Omega$ una bobina de 3 H), pone $1\,\mu\Omega$ en serie con cada fuente de la delta y mide cada corriente con una fuente de 0 V.
A mano, el análisis nodal es el de 12.39: la fuente pasa a su estrella equivalente ($\mathbf{V}_{an} = 57.735\angle -30^\circ\,\text{V}$), las incógnitas son $\mathbf{V}_A$, $\mathbf{V}_B$, $\mathbf{V}_C$, y luego

$$
\mathbf{I}_{aA} = \frac{\mathbf{V}_{an} - \mathbf{V}_A}{5}, \qquad \mathbf{I}_{AB} = \frac{\mathbf{V}_A - \mathbf{V}_B}{8 - j6}, \qquad \mathbf{I}_{BC} = \frac{\mathbf{V}_B - \mathbf{V}_C}{10}, \qquad \mathbf{I}_{CA} = \frac{\mathbf{V}_C - \mathbf{V}_A}{4 + j3}
$$

*Solución.*
Con $\mathbf{V}_A = 25.1491\angle -18.9086^\circ$, $\mathbf{V}_B = 22.3831\angle -164.399^\circ$ y $\mathbf{V}_C = 14.3445\angle 98.9579^\circ\,\text{V}$, las corrientes de línea son

$$
\mathbf{I}_{aA} = 6.68157\angle -38.3268^\circ\,\text{A}, \qquad \mathbf{I}_{bB} = 7.29642\angle -141.224^\circ\,\text{A}, \qquad \mathbf{I}_{cC} = 8.72454\angle 87.065^\circ\,\text{A}
$$

y las de fase

$$
\mathbf{I}_{AB} = 4.54004\angle 34.1808^\circ\,\text{A}, \qquad \mathbf{I}_{BC} = 2.79474\angle -133.747^\circ\,\text{A}, \qquad \mathbf{I}_{CA} = 6.85706\angle 102.514^\circ\,\text{A}
$$

La simulación con la fuente en delta da los mismos valores.

*Verificación.*
LCK en los vértices: $\mathbf{I}_{AB} - \mathbf{I}_{CA} = 5.2416 - j4.14354 = \mathbf{I}_{aA}$, $\mathbf{I}_{BC} - \mathbf{I}_{AB} = -5.68832 - j4.56955 = \mathbf{I}_{bB}$ e $\mathbf{I}_{CA} - \mathbf{I}_{BC} = 0.446716 + j8.71309 = \mathbf{I}_{cC}$; las corrientes de línea suman cero.
El balance de potencia de 12.39 cierra con estas corrientes: la fuente entrega 1301.07 W, 869.993 W en las líneas y 431.079 W en la carga.
