*Planteo.*
En la figura 14.104, una escalera de tres secciones lleva en cada una un capacitor de 1 F en serie y un resistor de 1 Ω a tierra; la salida $\mathbf{V}_o$ es la tensión del último resistor.
Se pide graficar la respuesta entre 0.1 y 100 Hz, clasificar el filtro y hallar su $\omega_0$, la frecuencia de media potencia.

*Ecuaciones.*
LCK en $s$, con $\mathbf{V}_1$, $\mathbf{V}_2$ y $\mathbf{V}_3 = \mathbf{V}_o$ los nodos de los resistores, de la entrada a la salida:

$$
s(\mathbf{V}_2 - \mathbf{V}_3) = \mathbf{V}_3,
\qquad
s(\mathbf{V}_1 - \mathbf{V}_2) = \mathbf{V}_2 + s(\mathbf{V}_2 - \mathbf{V}_3),
\qquad
s(\mathbf{V}_i - \mathbf{V}_1) = \mathbf{V}_1 + s(\mathbf{V}_1 - \mathbf{V}_2)
$$

*Solución.*
De atrás hacia adelante: $\mathbf{V}_2 = \mathbf{V}_o(s + 1)/s$, $\mathbf{V}_1 = \mathbf{V}_2(2s + 1)/s - \mathbf{V}_o = \mathbf{V}_o(s^2 + 3s + 1)/s^2$ y $\mathbf{V}_i = \mathbf{V}_1(2s + 1)/s - \mathbf{V}_2$, que da

$$
\mathbf{H}(s) = \frac{s^3}{s^3 + 6s^2 + 5s + 1}
$$

$\mathbf{H}(0) = 0$ y $\mathbf{H}(\infty) = 1$: es un pasaaltas de tercer orden, con polos reales en $-0.307979$, $-0.643104$ y $-5.04892$.
La frecuencia donde $|\mathbf{H}| = 1/\sqrt{2}$, hallada numéricamente, es

$$
\omega_0 = 5.14705\,\text{rad/s},
\qquad
f_0 = 0.819179\,\text{Hz}
$$

En el intervalo pedido, $|\mathbf{H}|$ vale 0.0774932 ($-22.21\,\text{dB}$) en 0.1 Hz, 0.774532 ($-2.219\,\text{dB}$) en 1 Hz, 0.996723 en 10 Hz y 0.999967 en 100 Hz: sube con pendiente cada vez menor y queda en 1 (0 dB).

*Verificación.*
Casos límite: en cd los capacitores son circuitos abiertos y $\mathbf{V}_o = 0$; a frecuencia muy alta son cortocircuitos y $\mathbf{V}_o = \mathbf{V}_i$.
En $\omega_0$, las tres ecuaciones de nodo resueltas numéricamente dan $0.405632 + j0.579191$, de módulo 0.707107, igual que la fórmula.
El apéndice G imprime $f_0 = 1.2\,\text{Hz}$: $\mathbf{H}(s) = s^3/(s^3 + 6s^2 + 5s + 1)$ vale $1/\sqrt{2}$ en 5.147 rad/s, y en 1.2 Hz ya vale 0.827; la propia figura G.34 cruza 0.707 antes de 1 Hz.
La netlist de la caja barre la frecuencia y da los mismos $\omega_0$ y $f_0$.
