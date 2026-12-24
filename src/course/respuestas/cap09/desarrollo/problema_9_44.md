*Planteo.*
En la figura 9.51, la fuente $6\cos 200t\,\text{V}$ entrega $i$ por el resistor de 5 Ω hasta un nodo, aquí $b$, del que bajan el resistor de 4 Ω y el inductor de 10 mH y sale el capacitor de 5 mF, en serie con el resistor de 3 Ω hasta la referencia.
Se pide $i(t)$ en estado estable.

*Ecuaciones.*
Con $\omega = 200\,\text{rad/s}$, el inductor vale $j2\,\Omega$ y el capacitor $1/(j1) = -j1\,\Omega$; las tres ramas que bajan de $b$ están en paralelo:

$$
\mathbf{Z} = 5 + 4 \parallel j2 \parallel (3 - j1),
\qquad
\mathbf{I} = \frac{6\angle 0^\circ}{\mathbf{Z}}
$$

*Solución.*
$4 \parallel j2 = 0.8 + j1.6\,\Omega$, y en paralelo con $3 - j1$ da $1.18919 + j0.864865\,\Omega$, así que

$$
\mathbf{Z} = 6.18919 + j0.864865 = 6.24932\angle 7.95489^\circ\,\Omega
$$

$$
\mathbf{I} = 0.960104\angle -7.95489^\circ\,\text{A},
\qquad
i(t) = 0.9601\cos(200t - 7.955^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia media: $\mathbf{V}_b = \mathbf{I}(1.18919 + j0.864865) = 1.41176\angle 28.0725^\circ\,\text{V}$ y la rama del capacitor lleva $\mathbf{V}_b/(3 - j1) = 0.446439\angle 46.5074^\circ\,\text{A}$.
Los resistores absorben $\tfrac{1}{2} \cdot 0.960104^2 \cdot 5 + 1.41176^2/8 + \tfrac{1}{2} \cdot 0.446439^2 \cdot 3 = 2.30450 + 0.249135 + 0.298961 = 2.85260\,\text{W}$, y la fuente entrega $\tfrac{1}{2} \cdot 6 \cdot 0.950865 = 2.85260\,\text{W}$.
La netlist de la caja simula el circuito a 200 rad/s y da el mismo fasor.
