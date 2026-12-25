*Planteo.*
En la figura 13.145, la fuente $440\angle 0^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por un resistor de 50 Ω y una bobina de $j80\,\Omega$ a los primarios en serie de dos transformadores ideales, 1:2 arriba y 1:3 abajo.
El de arriba tiene el punto del primario arriba y el del secundario abajo; $\mathbf{I}_2$ sale por el borne superior de su secundario hacia la carga de 40 Ω y $-j30\,\Omega$.
El de abajo tiene el punto del primario abajo y el del secundario arriba; $\mathbf{I}_3$ sale por ese punto hacia la carga de 60 Ω y $j50\,\Omega$.
Se piden $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_3$.

*Ecuaciones.*
Los primarios en serie llevan la misma $\mathbf{I}_1$, y cada carga se refleja a su primario dividida por $n^2$; las reflejadas quedan en serie:

$$
\mathbf{Z}_{ent} = 50 + j80 + \frac{40 - j30}{2^2} + \frac{60 + j50}{3^2},
\qquad
\mathbf{I}_1 = \frac{440}{\mathbf{Z}_{ent}}
$$

Los signos salen de los puntos.
Arriba, $\mathbf{I}_1$ entra por el punto del primario e $\mathbf{I}_2$ sale por el borne sin punto, es decir, entra al secundario por su punto: $\mathbf{I}_2 = -\mathbf{I}_1/2$.
Abajo, $\mathbf{I}_1$ entra por el borne sin punto del primario e $\mathbf{I}_3$ sale por el punto del secundario: $\mathbf{I}_3 = -\mathbf{I}_1/3$.

*Solución.*
Las reflejadas son $10 - j7.5$ y $6.66667 + j5.55556\,\Omega$, y $\mathbf{Z}_{ent} = 66.6667 + j78.0556 = 102.650\angle 49.4996^\circ\,\Omega$:

$$
\mathbf{I}_1 = \frac{440}{102.650\angle 49.4996^\circ} = 2.78381 - j3.25938 = 4.28639\angle -49.4996^\circ\,\text{A}
$$

$$
\mathbf{I}_2 = -\frac{\mathbf{I}_1}{2} = 2.14320\angle 130.500^\circ\,\text{A},
\qquad
\mathbf{I}_3 = -\frac{\mathbf{I}_1}{3} = 1.42880\angle 130.500^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia: la fuente entrega $440\,\mathbf{I}_1^* = 1224.88 + j1434.13\,\text{VA}$ (en W y var si el fasor es eficaz), y los elementos absorben $50|\mathbf{I}_1|^2 + 40|\mathbf{I}_2|^2 + 60|\mathbf{I}_3|^2 = 1224.88\,\text{W}$ y $80|\mathbf{I}_1|^2 - 30|\mathbf{I}_2|^2 + 50|\mathbf{I}_3|^2 = 1434.13\,\text{var}$.
Tensiones: el primario de arriba tiene $(10 - j7.5)\,\mathbf{I}_1 = 53.5799\angle -86.3695^\circ\,\text{V}$ y el de abajo $(6.66667 + j5.55556)\,\mathbf{I}_1 = 37.1975\angle -9.69404^\circ\,\text{V}$; su suma más la caída en $50 + j80\,\Omega$ es 440 V.
La netlist de la caja simula el circuito con dos subcircuitos ideales y da las mismas corrientes.
