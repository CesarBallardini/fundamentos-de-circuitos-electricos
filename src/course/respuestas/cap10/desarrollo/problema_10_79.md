*Planteo.*
En la figura 10.122 hay dos inversores en cascada.
En el primero, la fuente de $5\cos 10^3 t\,\text{V}$ ($+$ arriba) llega por el resistor de 10 kΩ a la entrada inversora, con el resistor de 20 kΩ y el capacitor de 0.1 µF en paralelo como realimentación; su salida es $v_{o1}$.
En el segundo, $v_{o1}$ llega por el capacitor de 0.2 µF a la entrada inversora, con el resistor de 40 kΩ como realimentación; su salida es $v_o$.
Las entradas no inversoras están en la referencia.
Se pide $v_o(t)$.

*Ecuaciones.*
A $\omega = 1000\,\text{rad/s}$: $1/(j1000 \cdot 0.1 \times 10^{-6}) = -j10\,\text{k}\Omega$ y $1/(j1000 \cdot 0.2 \times 10^{-6}) = -j5\,\text{k}\Omega$.
La realimentación del primero es $\mathbf{Z}_f = 20\,\text{k} \parallel (-j10\,\text{k}) = 4 - j8\,\text{k}\Omega$, y cada etapa es un inversor:

$$
\mathbf{V}_{o1} = -\frac{\mathbf{Z}_f}{10\,\text{k}}\,\mathbf{V}_s,
\qquad
\mathbf{V}_o = -\frac{40\,\text{k}}{-j5\,\text{k}}\,\mathbf{V}_{o1} = -j8\,\mathbf{V}_{o1}
$$

La salida de un amplificador ideal no depende de la carga, así que las etapas se calculan por separado.

*Solución.*
Con $\mathbf{V}_s = 5\angle 0^\circ\,\text{V}$: $\mathbf{V}_{o1} = -(0.4 - j0.8) \cdot 5 = -2 + j4\,\text{V}$, y

$$
\mathbf{V}_o = -j8(-2 + j4) = 32 + j16 = 35.7771\angle 26.5651^\circ\,\text{V}
$$

$$
v_o(t) = 35.78\cos(1000t + 26.57^\circ)\,\text{V}
$$

*Verificación.*
La ganancia total es el producto de las dos, $(-0.4 + j0.8)(-j8) = 6.4 + j3.2 = 7.15542\angle 26.5651^\circ$, y por 5 V da $35.7771\,\text{V}$.
Por separado: el primer inversor tiene ganancia de módulo $8.94427/10 = 0.894427$ y fase $180^\circ - 63.4349^\circ = 116.565^\circ$; el segundo, módulo 8 y fase $-90^\circ$; las fases suman $26.5651^\circ$.
La netlist de la caja simula los dos amplificadores como fuentes controladas.
