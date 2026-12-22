*Planteo.*
El divisor de ocho salidas tiene un nivel de bifurcación más que el del problema 2.75, y todos sus elementos son de 1 Ω.
Del terminal $a$, un resistor llega al nodo $n$, que se abre en dos resistores hacia $P$ y $Q$, unidos por otro resistor; cada uno de $P$ y $Q$ se abre a su vez de la misma forma en dos nodos, y cada uno de esos cuatro nodos alimenta un puente final de cuatro resistores con uno central, cuyo extremo derecho es el terminal $b$.
Se pide $R_{ab}$.

*Ecuaciones.*
Se reduce de derecha a izquierda con el mismo argumento del problema 2.75: un puente simétrico cuyas dos salidas ven 1 Ω cada una hasta $b$ no conduce por su resistor central y vale $(1 + 1) \parallel (1 + 1) = 1\,\Omega$ visto desde su entrada.

$$
R_\text{puente final} = 1\,\Omega,
\qquad
R_{Pb} = R_{Qb} = 1\,\Omega,
\qquad
R_{nb} = 1\,\Omega
$$

*Solución.*
Cada nivel vale 1 Ω visto desde su entrada, sin importar cuántos niveles haya debajo, así que

$$
R_{ab} = 1 + R_{nb} = 1 + 1 = 2\,\Omega
$$

*Verificación.*
Con 1 A de prueba: por el resistor de $a$ circula 1 A, por los dos del primer nivel 0.5 A, por los cuatro del segundo nivel 0.25 A y por los dieciséis de los caminos de los puentes finales 0.125 A; los resistores centrales no conducen.
Balance de potencia: $1 + 2 \cdot 0.25 + 4 \cdot 0.0625 + 16 \cdot 0.015625 = 1 + 0.5 + 0.25 + 0.25 = 2\,\text{W}$, igual a $1^2 \cdot R_{ab}$.
El análisis nodal de la red completa (30 resistores), que hace el código del problema, también da 2 Ω.
