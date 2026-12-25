*Planteo.*
En la figura 13.101, dos transformadores lineales están en cascada, todos los puntos arriba: el primero tiene dos devanados $L_a$ con mutua $M_a$, el segundo dos devanados $L_b$ con mutua $M_b$.
El secundario del primero y el primario del segundo forman la malla del medio; el secundario del segundo está cargado con $R$.
Se pide demostrar la expresión de $\mathbf{Z}_\text{ent}$.

*Ecuaciones.*
Cada malla sólo se une a la vecina por una mutua, así que se refleja de derecha a izquierda (los puntos no influyen: cada $M$ aparece al cuadrado).
La malla de la carga tiene $R + j\omega L_b$ y refleja $\omega^2M_b^2/(R + j\omega L_b)$ en la del medio:

$$
\mathbf{Z}_\text{medio} = j\omega L_a + j\omega L_b + \frac{\omega^2M_b^2}{R + j\omega L_b},
\qquad
\mathbf{Z}_\text{ent} = j\omega L_a + \frac{\omega^2M_a^2}{\mathbf{Z}_\text{medio}}
$$

*Solución.*
Con denominador común,

$$
\mathbf{Z}_\text{medio} = \frac{j\omega R(L_a + L_b) - \omega^2(L_aL_b + L_b^2 - M_b^2)}{R + j\omega L_b}
$$

Sea $D = j\omega R(L_a + L_b) - \omega^2(L_aL_b + L_b^2 - M_b^2)$.
Entonces $\mathbf{Z}_\text{ent} = [\,j\omega L_a D + \omega^2M_a^2(R + j\omega L_b)\,]/D$, y el numerador se desarrolla:

$$
j\omega L_a D + \omega^2M_a^2(R + j\omega L_b)
= -\omega^2R(L_a^2 + L_aL_b - M_a^2) - j\omega^3(L_a^2L_b + L_aL_b^2 - L_aM_b^2 - L_bM_a^2)
$$

Al cambiar el signo de numerador y denominador:

$$
\mathbf{Z}_\text{ent} = \frac{\omega^2R(L_a^2 + L_aL_b - M_a^2) + j\omega^3(L_a^2L_b + L_aL_b^2 - L_aM_b^2 - L_bM_a^2)}{\omega^2(L_aL_b + L_b^2 - M_b^2) - j\omega R(L_a + L_b)}
$$

que es la expresión pedida.

*Verificación.*
Caso límite $M_b = 0$: el numerador queda $\omega^2(L_a^2 + L_aL_b - M_a^2)(R + j\omega L_b)$ y el denominador $-j\omega(L_a + L_b)(R + j\omega L_b)$, así que $\mathbf{Z}_\text{ent} = j\omega L_a + \omega^2M_a^2/[\,j\omega(L_a + L_b)\,]$: el primer transformador con su secundario cerrado sobre $L_a + L_b$, como corresponde.
Con datos supuestos $L_a = 1\,\text{H}$, $L_b = 2\,\text{H}$, $M_a = 0.5\,\text{H}$, $M_b = 1\,\text{H}$, $R = 10\,\Omega$ y $\omega = 1\,\text{rad/s}$, la fórmula da $0.0027027 + j0.916216\,\Omega$, lo mismo que las dos reflexiones sucesivas ($\mathbf{Z}_\text{medio} = 0.0961538 + j2.98077\,\Omega$) y que las tres ecuaciones de malla resueltas con 1 V aplicado.
