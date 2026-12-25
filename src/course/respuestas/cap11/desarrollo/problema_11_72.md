*Planteo.*
Dos cargas en paralelo, alimentadas con 120 V rms a 60 Hz (esquema propio), toman juntas 2.4 kW con fp 0.8 atrasado; la carga 1 absorbe 1.5 kW con fp 0.707 atrasado.
Se piden el factor de potencia de la carga 2 y el elemento en paralelo que lleva el conjunto a fp 0.9 atrasado.

*Ecuaciones.*
La potencia compleja se conserva, así que la de la carga 2 es la diferencia:

$$
\mathbf{S}_2 = \mathbf{S} - \mathbf{S}_1,
\qquad
\text{fp}_2 = \frac{P_2}{|\mathbf{S}_2|}
$$

Para subir el fp atrasado hace falta un elemento que absorba potencia reactiva negativa, un capacitor, que no cambia $P$:

$$
Q_C = P(\tan\theta_1 - \tan\theta_2),
\qquad
C = \frac{Q_C}{\omega V_{rms}^2}
$$

con $\theta_1 = \cos^{-1}0.8$, $\theta_2 = \cos^{-1}0.9$ y $\omega = 376.991\,\text{rad/s}$.

*Solución.*
a) $\mathbf{S} = 2400 + j2400 \cdot 0.75 = 2400 + j1800\,\text{VA}$ y $\mathbf{S}_1 = 1500 + j1500 \cdot 1.000302 = 1500 + j1500.45\,\text{VA}$:

$$
\mathbf{S}_2 = 900 + j299.547 = 948.54\angle 18.409^\circ\,\text{VA},
\qquad
\text{fp}_2 = \frac{900}{948.54} = 0.948826\ \text{(atrasado)}
$$

b)

$$
Q_C = 2400(0.75 - 0.484322) = 637.627\,\text{VAR},
\qquad
C = \frac{637.627}{376.991 \cdot 120^2} = 117.455\,\mu\text{F}
$$

*Verificación.*
Con el capacitor, $\mathbf{S} = 2400 + j(1800 - 637.627) = 2400 + j1162.37\,\text{VA}$, de módulo $2666.67\,\text{VA}$, y $2400/2666.67 = 0.9$, el fp pedido, todavía atrasado.
La corriente de línea baja de $3000/120 = 25\,\text{A}$ a $2666.67/120 = 22.2222\,\text{A}$ rms.
El fp de la carga 2 queda por encima de los de la carga 1 y del conjunto, como corresponde a una carga que aporta mucha potencia activa y poca reactiva.
