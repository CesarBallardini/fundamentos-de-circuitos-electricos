*Planteo.*
En la figura 9.56, la fuente $v_s$ alimenta el resistor de 2 Ω hasta un nodo $b$ del que bajan la reactancia de $j2\,\Omega$ y la rama del resistor de 1 Ω en serie con la reactancia de $-j1\,\Omega$; $i_x$ circula por esa rama, de $b$ hacia el resistor.
Se sabe que $i_x = 0.5\operatorname{sen} 200t\,\text{A}$ y se pide $v_s(t)$.

*Ecuaciones.*
En coseno, $0.5\operatorname{sen} 200t = 0.5\cos(200t - 90^\circ)$, así que $\mathbf{I}_x = 0.5\angle -90^\circ = -j0.5\,\text{A}$.
Se recorre el circuito desde la rama conocida hacia la fuente:

$$
\mathbf{V}_b = \mathbf{I}_x(1 - j1),
\qquad
\mathbf{I} = \mathbf{I}_x + \frac{\mathbf{V}_b}{j2},
\qquad
\mathbf{V}_s = \mathbf{V}_b + 2\,\mathbf{I}
$$

donde $\mathbf{I}$ es la corriente del resistor de 2 Ω, la misma que entrega la fuente.

*Solución.*

$$
\mathbf{V}_b = -j0.5\,(1 - j1) = -0.5 - j0.5\,\text{V},
\qquad
\frac{\mathbf{V}_b}{j2} = -0.25 + j0.25\,\text{A}
$$

$$
\mathbf{I} = -j0.5 - 0.25 + j0.25 = -0.25 - j0.25\,\text{A}
$$

$$
\mathbf{V}_s = -0.5 - j0.5 + 2(-0.25 - j0.25) = -1 - j1 = 1.41421\angle -135^\circ\,\text{V},
\qquad
v_s(t) = 1.414\cos(200t - 135^\circ)\,\text{V}
$$

*Verificación.*
La impedancia que ve la fuente es $2 + j2 \parallel (1 - j1) = 2 + \dfrac{j2\,(1 - j1)}{1 + j1} = 2 + 2 = 4\,\Omega$, puramente resistiva: con ella, $\mathbf{I} = \mathbf{V}_s/4 = -0.25 - j0.25\,\text{A}$, lo mismo que arriba.
El divisor de corriente hacia la rama de 1 Ω, $\mathbf{I}\,\dfrac{j2}{j2 + 1 - j1} = (-0.25 - j0.25)\,\dfrac{j2}{1 + j1} = -j0.5\,\text{A}$, devuelve el dato $\mathbf{I}_x$.
La netlist de la caja usa la linealidad: con $v_s$ de 1 V mide $i_x$ por volt y divide el dato por esa medida; da el mismo fasor $\mathbf{V}_s$.
