*Planteo.*
En la figura 11.77, la fuente de $0.2\angle 0^\circ\,\text{V}$ rms ($+$ arriba) alimenta el resistor de 500 Ω, cuyo extremo derecho baja directamente a la línea inferior: $\mathbf{I}_o$ es la corriente de esa malla.
A la derecha, la fuente de corriente controlada $20\mathbf{I}_o$ (flecha hacia abajo) saca su corriente del nodo superior $c$, del que bajan el resistor de 4 kΩ y la serie del capacitor de $-j3\,\text{k}\Omega$, el inductor de $j1\,\text{k}\Omega$ y el resistor de 10 kΩ.
Se pide la potencia compleja que recibe el resistor de 10 kΩ; los fasores son eficaces.

*Ecuaciones.*

$$
\mathbf{I}_o = \frac{0.2}{500},
\qquad
\mathbf{I}_{10} = -20\mathbf{I}_o\,\frac{4}{4 + (10 - j2)},
\qquad
\mathbf{S} = |\mathbf{I}_{10}|^2 \cdot 10\,\text{k}\Omega
$$

La fuente controlada saca $20\mathbf{I}_o$ de $c$, y esa corriente se reparte entre los 4 kΩ y la rama de $10 - j3 + j1 = 10 - j2\,\text{k}\Omega$.

*Solución.*
$\mathbf{I}_o = 0.4\,\text{mA}$ y $20\mathbf{I}_o = 8\,\text{mA}$.
El paralelo de las dos ramas vale $4 \parallel (10 - j2) = 2.88 - j0.16\,\text{k}\Omega$, así que $\mathbf{V}_c = -8\,\text{mA} \cdot (2.88 - j0.16)\,\text{k}\Omega = -23.04 + j1.28\,\text{V}$ y

$$
\mathbf{I}_{10} = \frac{\mathbf{V}_c}{(10 - j2)\,\text{k}\Omega} = -2.24 - j0.32\,\text{mA},
\qquad
|\mathbf{I}_{10}| = 2.26274\,\text{mA}
$$

$$
\mathbf{S} = (2.26274 \times 10^{-3})^2 \cdot 10^4 = 0.0512\,\text{VA} = 51.2\,\text{mW}
$$

Es puramente activa, porque el elemento es un resistor.

*Verificación.*
Por división de corriente en módulo: $|\mathbf{I}_{10}| = 8 \cdot 4/|14 - j2| = 32/14.1421 = 2.26274\,\text{mA}$, el mismo valor.
Balance de la parte derecha: la fuente controlada entrega $-\mathbf{V}_c \cdot (8\,\text{mA}) = 184.32\,\text{mW} - j10.24\,\text{mVAR}$; el resistor de 4 kΩ absorbe $|\mathbf{V}_c|^2/4000 = 133.12\,\text{mW}$ y el de 10 kΩ, $51.2\,\text{mW}$, que suman 184.32 mW; capacitor e inductor absorben $|\mathbf{I}_{10}|^2(-3000 + 1000) = -10.24\,\text{mVAR}$.
La netlist de la caja simula el circuito y da la misma potencia.
