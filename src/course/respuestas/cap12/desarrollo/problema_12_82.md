*Planteo.*
En el esquema, una línea de $2 + j6\,\Omega$ por fase alimenta dos cargas balanceadas en paralelo con 2400 V eficaces de línea en sus bornes: una estrella que absorbe 400 kVA con fp 0.8 en atraso y una delta de $10 + j8\,\Omega$ por rama.
Se piden el módulo de la tensión de línea en la fuente y la potencia compleja total de las dos cargas.

*Ecuaciones.*
Cada rama de la delta recibe la tensión de línea, así que su potencia es $3V_L^2/\mathbf{Z}_\Delta^*$; con la potencia total y $\mathbf{V}_{AN} = 2400/\sqrt{3}\angle 0^\circ = 1385.64\angle 0^\circ\,\text{V}$ como referencia, el equivalente por fase da la tensión de la fuente:

$$
\mathbf{S} = \mathbf{S}_1 + \frac{3V_L^2}{\mathbf{Z}_\Delta^*}, \qquad \mathbf{I}_a = \left(\frac{\mathbf{S}/3}{\mathbf{V}_{AN}}\right)^*, \qquad \mathbf{V}_{an} = \mathbf{V}_{AN} + \mathbf{I}_a(2 + j6)
$$

*Solución.*
$\mathbf{S}_1 = 400\angle 36.8699^\circ = 320 + j240\,\text{kVA}$ y $3 \cdot 2400^2/(10 - j8) = 1053.66 + j842.927\,\text{kVA}$, así que

$$
\mathbf{S} = 1.37366 + j1.08293 = 1.74919\angle 38.2506^\circ\,\text{MVA}
$$

$\mathbf{I}_a = 330.451 - j260.512 = 420.79\angle -38.2506^\circ\,\text{A}$, y la caída en la línea es $\mathbf{I}_a(2 + j6) = 2223.97 + j1461.68\,\text{V}$:

$$
\mathbf{V}_{an} = 3609.61 + j1461.68 = 3894.33\angle 22.0451^\circ\,\text{V}, \qquad V_L = \sqrt{3} \cdot 3894.33 = 6745.18\,\text{V}
$$

*Verificación.*
Balance de potencia: la línea absorbe $3 \cdot 420.79^2(2 + j6) = 1.06238 + j3.18715\,\text{MVA}$; con las cargas suma $2.43604 + j4.27008\,\text{MVA}$, que es $3\mathbf{V}_{an}\mathbf{I}_a^*$, y su módulo dividido por $\sqrt{3}\,I_L$ vuelve a dar 6745.18 V.
Por separado, la estrella toma $400000/(\sqrt{3} \cdot 2400) = 96.225\,\text{A}$ y la delta $\sqrt{3} \cdot 2400/|10 + j8| = 324.601\,\text{A}$; su suma fasorial es la $\mathbf{I}_a$ hallada.
