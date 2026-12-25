*Planteo.*
Una fábrica tiene cuatro cargas: un motor de 5 hp con fp 0.8 atrasado, un calefactor de 1.2 kW con fp unitario, diez lámparas de 120 W y un motor síncrono de 1.6 kVAR con fp 0.6 adelantado.
Se piden las potencias real y reactiva totales y el factor de potencia.
Los 5 hp se toman como la potencia eléctrica que absorbe el motor (rendimiento 1), con $1\,\text{hp} = 745.7\,\text{W}$.

*Ecuaciones.*
La potencia compleja total es la suma de las cuatro, sea cual sea la conexión:

$$
\mathbf{S} = \sum_k \mathbf{S}_k,
\qquad
Q_k = P_k\tan\theta_k,
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|}
$$

El motor síncrono se da por su potencia reactiva, negativa por ser adelantado: $P = |Q|/\tan(\cos^{-1}0.6) = 1600/(4/3) = 1200\,\text{W}$.

*Solución.*
Motor: $P = 5 \cdot 745.7 = 3728.5\,\text{W}$ y $Q = 3728.5 \cdot 0.75 = 2796.375\,\text{VAR}$; calefactor: $1200\,\text{W}$; lámparas: $10 \cdot 120 = 1200\,\text{W}$; motor síncrono: $1200 - j1600\,\text{VA}$.

a)

$$
P = 3728.5 + 1200 + 1200 + 1200 = 7328.5\,\text{W},
\qquad
Q = 2796.375 - 1600 = 1196.375\,\text{VAR}
$$

b) $|\mathbf{S}| = 7425.51\,\text{VA}$ y $\text{fp} = 7328.5/7425.51 = 0.986935$, atrasado.

*Verificación.*
El fp total queda muy cerca de 1 porque el motor síncrono compensa el 57 % de la potencia reactiva del motor de inducción, y las otras dos cargas son resistivas.
Caso límite: sin el motor síncrono, $\mathbf{S} = 6128.5 + j2796.375\,\text{VA}$ y el fp sería $0.909768$, menor.
