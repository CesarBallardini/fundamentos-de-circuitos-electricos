*Planteo.*
La batería de 6 V alimenta el motor, modelado como una resistencia de 20 mΩ, a través del fusible de 0.01 Ω y de una cadena de resistores $R_1$, $R_2$ y $R_3$.
El selector se conecta arriba de $R_1$ (posición baja), entre $R_1$ y $R_2$ (media) o entre $R_2$ y $R_3$ (alta), así que intercala $R_1 + R_2 + R_3$, $R_2 + R_3$ o sólo $R_3$.
Las corrientes tienen que ser 1 A, 3 A y 5 A en las posiciones baja, media y alta; se piden $R_1$, $R_2$ y $R_3$.

*Ecuaciones.*
En cada posición hay una sola malla, con la resistencia fija $0.01 + 0.02 = 0.03\,\Omega$ del fusible y el motor:

$$
\begin{aligned}
\text{alta:}\quad & 0.03 + R_3 = 6/5 \\
\text{media:}\quad & 0.03 + R_2 + R_3 = 6/3 \\
\text{baja:}\quad & 0.03 + R_1 + R_2 + R_3 = 6/1
\end{aligned}
$$

*Solución.*
De arriba abajo, cada ecuación agrega una incógnita:

$$
R_3 = 1.2 - 0.03 = 1.17\,\Omega,
\qquad
R_2 = 2 - 0.03 - 1.17 = 0.8\,\Omega,
\qquad
R_1 = 6 - 0.03 - 1.17 - 0.8 = 4\,\Omega
$$

*Verificación.*
Alta: $6/(0.03 + 1.17) = 6/1.2 = 5\,\text{A}$.
Media: $6/(0.03 + 0.8 + 1.17) = 6/2 = 3\,\text{A}$.
Baja: $6/(0.03 + 4 + 0.8 + 1.17) = 6/6 = 1\,\text{A}$.
La corriente mayor, 5 A, queda por debajo de los 10 A del fusible.
