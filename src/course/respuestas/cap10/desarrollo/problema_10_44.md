*Planteo.*
En la figura 10.89, la fuente $i_s = 12\cos(6t + 10^\circ)\,\text{A}$ sube hacia el nodo $A$, del que baja el resistor de 16 Ω con $v_x$ ($+$ arriba); de $A$ salen el resistor de 20 Ω y el inductor de 5 H en serie hasta la fuente $v_s = 50\operatorname{sen} 2t\,\text{V}$ ($+$ arriba).
Se pide $v_x$ por superposición.

*Ecuaciones.*
Las fuentes tienen pulsaciones distintas (6 y 2 rad/s): cada una se resuelve con su propio fasor y su propia impedancia del inductor, y las respuestas se suman en el tiempo.
$\omega = 6\,\text{rad/s}$, sólo $i_s$ ($v_s$ en corto): el inductor vale $j30\,\Omega$ y la fuente ve el paralelo de 16 Ω con $20 + j30\,\Omega$:

$$
\mathbf{V}_x' = 12\angle 10^\circ\,\bigl(16 \parallel (20 + j30)\bigr)
$$

$\omega = 2\,\text{rad/s}$, sólo $v_s$ ($i_s$ abierta): el inductor vale $j10\,\Omega$, la fuente es $50\angle -90^\circ\,\text{V}$ y los tres elementos quedan en serie:

$$
\mathbf{V}_x'' = 50\angle -90^\circ\,\frac{16}{16 + 20 + j10}
$$

*Solución.*
$16 \parallel (20 + j30) = 11.8033 + j3.49727 = 12.3105\angle 16.5044^\circ\,\Omega$, y

$$
\mathbf{V}_x' = 147.726\angle 26.5044^\circ = 132.2 + j65.9251\,\text{V}
$$

$16/(36 + j10) = 0.42823\angle -15.5241^\circ$, y

$$
\mathbf{V}_x'' = 21.4115\angle -105.524^\circ = -5.73066 - j20.6304\,\text{V}
$$

$$
v_x(t) = 147.7\cos(6t + 26.5^\circ) + 21.41\cos(2t - 105.5^\circ)\,\text{V}
$$

*Verificación.*
Balance de potencia por pulsación.
A 6 rad/s, la fuente de corriente entrega $\tfrac{1}{2}\mathbf{V}_x'(12\angle 10^\circ)^* = 849.836 + j251.803\,\text{VA}$; por el resistor de 16 Ω bajan $9.23287\,\text{A}$ y por la rama $4.09718\,\text{A}$, que disipan $\tfrac{1}{2}(16 \cdot 9.23287^2 + 20 \cdot 4.09718^2) = 849.836\,\text{W}$, y el inductor absorbe $\tfrac{1}{2} \cdot 30 \cdot 4.09718^2 = 251.803\,\text{var}$.
A 2 rad/s, la corriente del lazo es $1.33822\,\text{A}$; la fuente entrega $32.235 + j8.95415\,\text{VA}$, que son $\tfrac{1}{2} \cdot 36 \cdot 1.33822^2\,\text{W}$ y $\tfrac{1}{2} \cdot 10 \cdot 1.33822^2\,\text{var}$.
La netlist de la caja simula una copia del circuito por pulsación y da los dos fasores.
