*Planteo.*
En las dos redes conviene identificar primero qué puntos une cada conductor; las resistencias están en kΩ.

a) Se llaman $T$ y $B$ a los terminales superior e inferior y $M$ al punto central de la columna izquierda.
El conductor superior llega a la columna derecha, así que el resistor de 2 kΩ de arriba va de $T$ a $M$, el horizontal de 1 kΩ también va de $M$ a $T$ (por la columna derecha), el de 2 kΩ de abajo va de $M$ a $B$ y el de 1 kΩ de la derecha, de $T$ a $B$.

b) Se llaman $A$ al terminal superior, $N$ al nodo entre los resistores de 4 kΩ y 12 kΩ horizontales y $C$ al nodo de la derecha.
Un conductor vertical une $N$ con el terminal inferior, de modo que $N$ es el terminal inferior.
El de 4 kΩ va de $A$ al terminal inferior; el de 6 kΩ, de $A$ a $C$; y de $C$ al terminal inferior hay dos de 12 kΩ, el horizontal (por $N$) y el vertical.

*Ecuaciones.*

$$
\text{a)}\quad R_\text{eq} = \bigl(2 \parallel 1 + 2\bigr) \parallel 1,
\qquad
\text{b)}\quad R_\text{eq} = 4 \parallel \bigl(6 + 12 \parallel 12\bigr)
$$

*Solución.*
a) $2 \parallel 1 = 2/3\,\text{k}\Omega$, en serie con 2 kΩ da $8/3\,\text{k}\Omega$, y en paralelo con 1 kΩ:

$$
R_\text{eq} = \frac{(8/3) \cdot 1}{8/3 + 1} = \frac{8}{11} = 0.7273\,\text{k}\Omega
$$

b) $12 \parallel 12 = 6\,\text{k}\Omega$, en serie con 6 kΩ da 12 kΩ, y en paralelo con 4 kΩ:

$$
R_\text{eq} = \frac{4 \cdot 12}{4 + 12} = 3\,\text{k}\Omega
$$

*Verificación.*
Por análisis nodal, inyectando 1 mA en el terminal superior y tomando el inferior como referencia (conductancias en mS, tensiones en V).
a) Las ecuaciones de $T$ y $M$ son $2.5\,v_T - 1.5\,v_M = 1$ y $-1.5\,v_T + 2\,v_M = 0$; la segunda da $v_M = 0.75\,v_T$, y la primera, $1.375\,v_T = 1$: $v_T = 0.72727\,\text{V}$, es decir $0.7273\,\text{k}\Omega$.
b) Las de $A$ y $C$ son $(1/4 + 1/6)\,v_A - v_C/6 = 1$ y $-v_A/6 + (1/6 + 1/12 + 1/12)\,v_C = 0$; la segunda da $v_C = v_A/2$, y la primera, $v_A/3 = 1$: $v_A = 3\,\text{V}$, es decir $3\,\text{k}\Omega$.
