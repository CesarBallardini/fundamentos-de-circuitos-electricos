*Planteo.*
Los dos conductores verticales se toman sin conexión en los cruces (ver la nota): el de la izquierda une la línea inferior con el resistor de 40 Ω, y el de la derecha une el terminal $+$ de la fuente de 120 V con la línea inferior.
Con esa lectura el circuito tiene tres partes que sólo se comunican a través de las fuentes dependientes:

- el lazo del resistor de 40 Ω y la fuente de 120 V, por el que circula $I_o$;
- el nodo $v_o$, con la fuente dependiente $2I_o$ que le inyecta corriente y el resistor de 80 Ω a tierra;
- la rama de la izquierda: la fuente de 100 V, el resistor de 10 Ω hasta el nodo $n_1$, el de 20 Ω y la fuente dependiente $4v_o$.

Las incógnitas nodales son la tensión del nodo $P$, entre el resistor de 40 Ω y el terminal $-$ de la fuente de 120 V, la de $v_o$ y la de $n_1$.

*Ecuaciones.*
El terminal $+$ de la fuente de 120 V está en tierra, así que $v_P = -120\,\text{V}$ sin escribir ninguna LCK.
$I_o$ sube por el conductor izquierdo desde tierra y atraviesa el resistor de 40 Ω hasta $P$:

$$
I_o = \frac{0 - v_P}{40}
$$

LCK en $v_o$ (entra la corriente de la fuente dependiente, sale la del resistor) y en $n_1$, con el terminal $+$ de la fuente $4v_o$ a $4v_o$ volts:

$$
2I_o = \frac{v_o}{80},
\qquad
\frac{100 - v_{n1}}{10} = \frac{v_{n1} - 4v_o}{20}
$$

*Solución.*
$I_o = 120/40 = 3\,\text{A}$ y $v_o = 80 \cdot 2 \cdot 3 = 480\,\text{V}$.
La rama izquierda no interviene en lo pedido; para completar, su ecuación da $3v_{n1} = 200 + 4 \cdot 480$, es decir $v_{n1} = 706.7\,\text{V}$.

*Verificación.*
Cada parte cumple su balance de potencia por separado.
En el lazo de $I_o$, la fuente de 120 V entrega $120 \cdot 3 = 360\,\text{W}$ y el resistor de 40 Ω absorbe $40 \cdot 3^2 = 360\,\text{W}$.
En el nodo $v_o$, la fuente dependiente entrega $480 \cdot 6 = 2880\,\text{W}$ y el resistor de 80 Ω absorbe $480^2/80 = 2880\,\text{W}$.
Con la otra lectura de los cruces, los conductores verticales pondrían $n_1$ y $v_o$ en cortocircuito con tierra, y $v_o$ valdría 0.
