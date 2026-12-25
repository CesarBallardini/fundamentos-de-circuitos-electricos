*Planteo.*
En la figura 13.95, la fuente de $4\angle 60^\circ\,\text{A}$ (flecha hacia arriba) está en paralelo con el resistor de 50 Ω; de su nodo superior, el capacitor de $-j30\,\Omega$ llega a la bobina de $j20\,\Omega$ (punto arriba), que baja a la línea inferior.
Está acoplada, con $k = 0.601$, con la bobina de $j40\,\Omega$ (punto arriba), cargada con el resistor de 10 Ω; $\mathbf{I}_o$ sale por arriba hacia el resistor.
Se pide $\mathbf{I}_o$ y, después, $\mathbf{I}_o$ con el punto del devanado de la derecha cambiado de extremo.

*Ecuaciones.*
$\omega M = 0.601\sqrt{20 \cdot 40} = 16.9988\,\Omega$ (casi $j17\,\Omega$).
La fuente de corriente con su resistor equivale a $50 \cdot 4\angle 60^\circ = 200\angle 60^\circ\,\text{V}$ en serie con 50 Ω.
$\mathbf{I}_1$ baja por el primario y entra por su punto; $\mathbf{I}_o$ sale por el punto del secundario, así que la corriente que entra por ese punto es $-\mathbf{I}_o$.
Con las tensiones de las bobinas ($+$ en los puntos):

$$
200\angle 60^\circ = (50 - j30 + j20)\,\mathbf{I}_1 - j16.9988\,\mathbf{I}_o,
\qquad
j40(-\mathbf{I}_o) + j16.9988\,\mathbf{I}_1 = 10\,\mathbf{I}_o
$$

*Solución.*
La segunda da $\mathbf{I}_o = j16.9988\,\mathbf{I}_1/(10 + j40)$, y la primera queda con la reflejada $16.9988^2/(10 + j40) = 1.69977 - j6.79908\,\Omega$:

$$
\mathbf{I}_1 = \frac{100 + j173.205}{51.6998 - j16.7991} = 0.764885 + j3.59875 = 3.67914\angle 78.0008^\circ\,\text{A}
$$

$$
\mathbf{I}_o = \frac{j16.9988\,\mathbf{I}_1}{10 + j40} = -0.0539173 + j1.51588 = 1.51684\angle 92.037^\circ\,\text{A}
$$

Con el punto del secundario abajo, la tensión inducida cambia de signo: la reflejada es la misma ($M$ al cuadrado), $\mathbf{I}_1$ no cambia e $\mathbf{I}_o$ se invierte:

$$
\mathbf{I}_o' = 0.0539173 - j1.51588 = 1.51684\angle -87.963^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia (pico): la fuente de corriente tiene la tensión $50(\mathbf{I}_s - \mathbf{I}_1) = 61.7558 - j6.73231\,\text{V}$ y entrega $\tfrac{1}{2}(61.7558 - j6.73231)(4\angle 60^\circ)^* = 50.0951 - j113.696\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 50 \cdot |\mathbf{I}_s - \mathbf{I}_1|^2 + \tfrac{1}{2} \cdot 10 \cdot 1.51684^2 = 38.591 + 11.5041 = 50.0951\,\text{W}$, igual en las dos posiciones del punto.
La netlist de la caja simula los dos casos y da las mismas corrientes.
