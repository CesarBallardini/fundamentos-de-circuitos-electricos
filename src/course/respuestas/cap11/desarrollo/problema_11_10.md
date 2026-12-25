*Planteo.*
En la figura 11.42, la fuente $V_o\cos\omega t\,\text{V}$ está en la entrada no inversora del primer amplificador operacional, cuya salida vuelve a su entrada inversora: es un seguidor.
La misma fuente llega a la entrada no inversora del segundo amplificador.
Los tres resistores $R$ van, según la lectura de la figura de la nota, de la entrada no inversora del segundo amplificador a su salida (arriba), de la salida del seguidor a la entrada inversora del segundo (en el medio) y de esa entrada inversora a la salida (abajo).
Se pide la potencia promedio total de los resistores; los datos son literales.

*Ecuaciones.*
Con amplificadores ideales: el seguidor da $v_1 = V_o\cos\omega t$ en su salida; el segundo amplificador no toma corriente por sus entradas y fuerza $v_- = v_+ = V_o\cos\omega t$.
La corriente del resistor del medio es $(v_1 - v_-)/R$, y la misma corriente sigue por el de abajo, porque la entrada inversora no toma corriente:

$$
i_{medio} = \frac{v_1 - v_-}{R} = 0,
\qquad
v_{sal} = v_- - R\,i_{medio} = V_o\cos\omega t
$$

*Solución.*
Los tres resistores tienen la misma tensión en sus dos extremos: el de arriba, $v_+ - v_{sal} = 0$; el del medio, $v_1 - v_- = 0$; el de abajo, $v_- - v_{sal} = 0$.
Ninguno lleva corriente, y la potencia total es

$$
P = 0\,\text{W}
$$

para todo valor de $R$, $V_o$ y $\omega$.

*Verificación.*
Caso numérico con datos supuestos $R = 1\,\text{k}\Omega$ y $V_o = 1\,\text{V}$: el análisis nodal de la red con los dos amplificadores ideales da las tres tensiones de nodo iguales a $1\,\text{V}$ y potencia nula en cada resistor, lo mismo que calculan los programas de la caja.
El circuito es simbólico (los valores no se dan), por eso la caja no trae netlist.
