*Planteo.*
La fuente de corriente dependiente $0.1i_o$ lleva su corriente desde el nodo $M$ hasta el terminal $a$; de $a$ baja el resistor de 10 Ω, con $v_o$ ($+$ arriba), hasta $M$.
El conductor horizontal une el lado izquierdo con $M$, así que la fuente dependiente y el resistor de 40 Ω arrancan también en $M$.
De $M$ baja el resistor de 20 Ω, con $i_o$ hacia abajo, hasta el terminal $b$; el resistor de 40 Ω baja hasta la fuente dependiente $2v_o$, con el $+$ a la izquierda y el $-$ en $b$.
Se toma $b$ como referencia; no hay fuentes independientes.

*Ecuaciones.*
Sin fuentes independientes, $V_{Th} = 0$.
Para $R_{Th}$ se inyecta 1 A de prueba en $a$; con $v_o = v_a - v_M$ e $i_o = v_M/20$, la LCK en $a$ y en $M$ son

$$
1 + 0.1i_o = \frac{v_o}{10},
\qquad
\frac{v_o}{10} - 0.1i_o = i_o + \frac{v_M - 2v_o}{40}
$$

*Solución.*
La primera da $v_o = 10 + v_M/20$, y su lado izquierdo, igual a 1, es el de la segunda: $1 = v_M/20 + v_M/40 - v_o/20$.
Al reemplazar $v_o$: $1.5 = v_M(20 + 10 - 1)/400$, así que

$$
v_M = \frac{600}{29} = 20.6897\,\text{V},
\qquad
v_o = 11.0345\,\text{V},
\qquad
v_a = v_M + v_o = 31.7241\,\text{V}
$$

$$
R_{Th} = \frac{v_a}{1\,\text{A}} = \frac{920}{29} = 31.7241\,\Omega
$$

*Verificación.*
Balance de potencia con la fuente de prueba: $i_o = 1.03448\,\text{A}$ y por el resistor de 40 Ω pasan $(v_M - 2v_o)/40 = -0.034483\,\text{A}$.
Los resistores absorben $11.0345^2/10 + 20.6897^2/20 + 40 \cdot 0.034483^2 = 12.1760 + 21.4031 + 0.0476 = 33.6266\,\text{W}$.
Entregan la fuente de prueba $31.7241\,\text{W}$, la fuente $0.1i_o$, que lleva $0.103448\,\text{A}$ de $M$ a $a$ contra la tensión $v_o$, $1.1415\,\text{W}$, y la fuente $2v_o$, recorrida de $-$ a $+$ por $0.034483\,\text{A}$, $22.069 \cdot 0.034483 = 0.7610\,\text{W}$: en total $33.6266\,\text{W}$.
