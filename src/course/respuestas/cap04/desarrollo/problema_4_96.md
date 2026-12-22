*Planteo.*
Dentro del recuadro, el resistor de 10 Ω une el terminal 3 con el nodo $A$; de $A$ salen el de 60 Ω hasta el nodo $C$ y el de 8 Ω hasta el nodo $D$; de $C$ salen el de 10 Ω hasta el terminal 2 y el de 8 Ω hasta el terminal 1; de $D$ salen el de 10 Ω hasta el terminal 4 y el de 40 Ω hasta el terminal 1.
La batería de 9 V va de 4 ($+$) a 1 ($-$), y el resistor de carga $R$ va de 3 a 2, con $V_o$ con el $+$ en 3.
Se toma el terminal 1 como referencia y se calcula el equivalente de Thevenin entre 3 y 2.

*Ecuaciones.*
Sin $R$, los resistores de 10 Ω de los terminales 3 y 2 no llevan corriente: $v_3 = v_A$ y $v_2 = v_C$.
Desde $D$, el camino $A$-$C$ suma $8 + 60 + 8 = 76\,\Omega$ hasta la referencia y queda en paralelo con el de 40 Ω:

$$
v_D = 9\,\frac{40 \parallel 76}{10 + 40 \parallel 76},
\qquad
V_{Th} = v_A - v_C = 60\,\frac{v_D}{76}
$$

Con la batería en cortocircuito, 4 y 1 quedan unidos y $D$ va a la referencia por $10 \parallel 40 = 8\,\Omega$; entre $A$ y $C$ quedan el de 60 Ω y el camino $8 + 8 + 8 = 24\,\Omega$:

$$
R_{Th} = 10 + 60 \parallel 24 + 10
$$

a) $V_o = V_{Th}\,R/(R + R_{Th}) = 1.8\,\text{V}$, de donde $R = 1.8\,R_{Th}/(V_{Th} - 1.8)$.
b) La corriente $V_{Th}/(R + R_{Th})$ es máxima con $R = 0$.

*Solución.*
$40 \parallel 76 = 26.2069\,\Omega$, $v_D = 6.51429\,\text{V}$, por la rama de $A$ pasan $0.0857143\,\text{A}$ y

$$
V_{Th} = \frac{36}{7} = 5.142857\,\text{V},
\qquad
R_{Th} = 20 + \frac{120}{7} = \frac{260}{7} = 37.142857\,\Omega
$$

a) $R = 1.8 \cdot 37.142857/3.342857 = 20\,\Omega$.
b) $R = 0$ e $i_{\text{máx}} = 5.142857/37.142857 = 0.138462\,\text{A}$.

*Verificación.*
Análisis nodal de la red completa con $R = 20\,\Omega$ (incógnitas $v_3$, $v_A$, $v_C$, $v_2$, $v_D$, con $v_4 = 9\,\text{V}$) da $v_3 = 3.9\,\text{V}$, $v_A = 4.8\,\text{V}$, $v_C = 1.2\,\text{V}$, $v_2 = 2.1\,\text{V}$ y $v_D = 6\,\text{V}$, así que $V_o = 3.9 - 2.1 = 1.8\,\text{V}$.
Con 3 unido a 2, el mismo análisis da una corriente de 0.138462 A de 3 a 2.
