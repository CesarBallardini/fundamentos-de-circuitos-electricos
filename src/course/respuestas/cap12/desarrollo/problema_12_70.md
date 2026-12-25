*Planteo.*
En el esquema, un motor en estrella funciona con 240 V de línea y toma 6 A de línea; dos wattímetros, $W_1$ en la línea a y $W_2$ en la c, con sus bobinas de tensión a la línea b, leen $P_1 = 1200\,\text{W}$ y $P_2 = -400\,\text{W}$.
Se piden el factor de potencia del motor y su impedancia de fase.
Errata del enunciado: una lectura de wattímetro de 1200 Ω; con P1 > P2 la carga sería capacitiva; se lee 1200 W, y al final se da también el resultado con las lecturas intercambiadas.

*Ecuaciones.*
Para una carga balanceada en secuencia abc, el método de los dos wattímetros da la potencia activa, la reactiva y el ángulo de la carga:

$$
P = P_1 + P_2, \qquad Q = \sqrt{3}\,(P_2 - P_1), \qquad \tan\theta = \frac{Q}{P}
$$

La impedancia de fase tiene ese ángulo y el módulo $|\mathbf{Z}_p| = V_p/I_L$, con $V_p = 240/\sqrt{3} = 138.564\,\text{V}$.

*Solución.*
$P = 800\,\text{W}$ y $Q = \sqrt{3}(-400 - 1200) = -2771.28\,\text{var}$, así que

$$
\theta = \arctan\frac{-2771.28}{800} = -73.8979^\circ, \qquad \text{fp} = \cos\theta = 0.27735, \text{ en adelanto}
$$

$$
\mathbf{Z}_p = \frac{138.564}{6}\angle -73.8979^\circ = 23.094\angle -73.8979^\circ = 6.40513 - j22.188\,\Omega
$$

La carga resulta capacitiva; como un motor es inductivo, probablemente las lecturas están intercambiadas, y entonces $\mathbf{Z}_p = 23.094\angle 73.8979^\circ\,\Omega$ con fp 0.27735 en atraso.

*Verificación.*
Con el ángulo hallado, las fórmulas de las lecturas, $W_1 = V_LI_L\cos(\theta + 30^\circ)$ y $W_2 = V_LI_L\cos(\theta - 30^\circ)$, dan 1037.63 W y −345.877 W: tienen el cociente de los datos, pero no sus valores.
Los datos no son del todo coherentes: $P/(\sqrt{3}\,V_LI_L) = 800/2494.15 = 0.32075$, no 0.27735; es decir, $\sqrt{3}\,V_LI_L = 2494.15\,\text{VA}$ y $\sqrt{P^2 + Q^2} = 2884.44\,\text{VA}$ no coinciden.
La respuesta da el ángulo que fijan las dos lecturas y el módulo que fijan $V_L$ e $I_L$.
