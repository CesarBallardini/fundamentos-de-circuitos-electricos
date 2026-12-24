*Planteo.*
En la figura 9.82, la entrada $\mathbf{V}_i$ alimenta una escalera de tres etapas: el resistor de 20 Ω en serie con $j10\,\Omega$ en derivación, el de 40 Ω con $j30\,\Omega$ en derivación y el de 30 Ω con $j60\,\Omega$ en derivación, sobre la que se toma $\mathbf{V}_o$.
Se piden a) el desfase de la salida respecto de la entrada, b) si es de adelanto o de atraso y c) el módulo de la salida con una entrada de 120 V.

*Ecuaciones.*
La escalera se recorre desde la salida hacia la entrada, con $\mathbf{V}_o = 1\,\text{V}$: en cada nodo se suma a la corriente que sigue hacia la salida la de la derivación, y cada resistor en serie agrega su caída.

$$
\mathbf{I}_k = \mathbf{I}_{k+1} + \frac{\mathbf{V}_k}{\mathbf{Z}_{d,k}},
\qquad
\mathbf{V}_{k-1} = \mathbf{V}_k + R_k\,\mathbf{I}_k
$$

La tensión de entrada que resulta es $1/(\mathbf{V}_o/\mathbf{V}_i)$.

*Solución.*
Etapa de salida: $\mathbf{I}_3 = 1/(j60) = -j0.0166667\,\text{A}$ y $\mathbf{V}_2 = 1 + 30\,\mathbf{I}_3 = 1 - j0.5\,\text{V}$.

Etapa del medio: $\mathbf{I}_2 = \mathbf{I}_3 + \mathbf{V}_2/(j30) = -0.0166667 - j0.05\,\text{A}$ y $\mathbf{V}_1 = \mathbf{V}_2 + 40\,\mathbf{I}_2 = 0.333333 - j2.5\,\text{V}$.

Etapa de entrada: $\mathbf{I}_1 = \mathbf{I}_2 + \mathbf{V}_1/(j10) = -0.266667 - j0.0833333\,\text{A}$ y $\mathbf{V}_i = \mathbf{V}_1 + 20\,\mathbf{I}_1 = -5 - j4.16667\,\text{V}$.

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{1}{-5 - j4.16667} = -0.118033 + j0.0983607 = 0.153644\angle 140.194^\circ
$$

a) El desfase es de $140.19^\circ$.
b) Es positivo: la salida adelanta a la entrada (cada etapa *RL* con salida en el inductor adelanta la fase).
c) $|\mathbf{V}_o| = 120 \cdot 0.153644 = 18.4373\,\text{V}$.

*Verificación.*
En sentido directo, con impedancias: desde el nodo del medio se ve $j30 \parallel (30 + j60) = 3 + j21\,\Omega$, desde el primero $j10 \parallel (40 + 3 + j21) = 1.53025 + j8.89680\,\Omega$, y la entrada ve $21.5302 + j8.89680\,\Omega$.
El producto de los tres divisores, $\dfrac{1.53025 + j8.89680}{21.5302 + j8.89680} \cdot \dfrac{3 + j21}{43 + j21} \cdot \dfrac{j60}{30 + j60} = (0.38751\angle 57.7891^\circ)(0.443291\angle 55.8403^\circ)(0.894427\angle 26.5651^\circ)$, vale $0.153644\angle 140.194^\circ$: cada etapa aporta su adelanto y los tres suman $140.194^\circ$.
La netlist de la caja simula la escalera a 1 rad/s con 120 V de entrada y da el mismo cociente, el mismo desfase y $|\mathbf{V}_o| = 18.4373\,\text{V}$.
