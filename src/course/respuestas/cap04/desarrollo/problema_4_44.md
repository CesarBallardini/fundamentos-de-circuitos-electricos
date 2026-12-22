*Planteo.*
La fuente de 24 V (con el $+$ arriba), el resistor de 3 Ω, el de 4 Ω, el de 5 Ω y el de 2 Ω forman un lazo: el de 3 Ω llega al nodo $m$, el de 4 Ω baja de $m$ al terminal $b$, el de 5 Ω baja de $b$ al terminal $c$ (la línea inferior) y el de 2 Ω cierra hasta el $-$ de la fuente.
De $m$ sale el resistor de 1 Ω hacia el terminal $a$, y la fuente de 2 A sube de $c$ a $b$.
Se toma $c$ como referencia.

*Ecuaciones.*
Con los terminales abiertos no circula corriente por el resistor de 1 Ω.
Con $i$ en el sentido de la fuente de 24 V (sube por ella, baja por el de 4 Ω y el de 5 Ω), por el de 5 Ω circulan $i + 2$, y la LTK del lazo es

$$
24 = 3i + 4i + 5(i + 2) + 2i = 14i + 10
$$

a) $V_{Th} = v_a - v_b = v_m - v_b = 4i$; con las fuentes apagadas, desde $a$-$b$ se ve el de 1 Ω en serie con el paralelo del de 4 Ω y $3 + 2 + 5 = 10\,\Omega$.
b) $V_{Th} = v_b - v_c = 5(i + 2)$; desde $b$-$c$ se ve el de 5 Ω en paralelo con $4 + 3 + 2 = 9\,\Omega$.

*Solución.*
$i = 1\,\text{A}$.
a)

$$
V_{Th} = 4\,\text{V},
\qquad
R_{Th} = 1 + \frac{4 \cdot 10}{14} = \frac{27}{7} = 3.857\,\Omega
$$

b)

$$
V_{Th} = 5 \cdot 3 = 15\,\text{V},
\qquad
R_{Th} = \frac{5 \cdot 9}{14} = \frac{45}{14} = 3.214\,\Omega
$$

*Verificación.*
La corriente de cortocircuito de cada par tiene que ser $V_{Th}/R_{Th}$.
b) Con $b$ unido a $c$, el de 5 Ω queda anulado y el lazo tiene $3 + 4 + 2 = 9\,\Omega$: $i = 24/9 = 2.6667\,\text{A}$, y por el corto bajan $2.6667 + 2 = 4.6667\,\text{A}$, igual a $15 \cdot 14/45$.
a) Con $a$ unido a $b$, el de 1 Ω queda en paralelo con el de 4 Ω (0.8 Ω): $24 = 3i + 0.8i + 5(i + 2) + 2i$ da $i = 1.2963\,\text{A}$, y por el de 1 Ω pasan $1.2963 \cdot 4/5 = 1.0370\,\text{A}$, igual a $4 \cdot 7/27$.
