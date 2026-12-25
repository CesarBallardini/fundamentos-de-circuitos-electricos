*Planteo.*
En la figura 13.97, la fuente $\mathbf{V}_s$ ($+$ arriba) alimenta, por el resistor de 8 Ω y el capacitor variable de $-jX\,\Omega$, la bobina de $j12\,\Omega$ (punto arriba).
Está acoplada ($j10\,\Omega$) con la bobina de $j15\,\Omega$ (punto arriba), cargada con el resistor de 20 Ω.
Se pide el valor de $X$ que lleva la máxima potencia a la carga de 20 Ω.

*Ecuaciones.*
El secundario sólo se une por la mutua y refleja $\omega^2M^2/\mathbf{Z}_{22} = 100/(20 + j15)$; la impedancia que ve la fuente es

$$
\mathbf{Z}_\text{ent} = 8 - jX + j12 + \frac{100}{20 + j15}
$$

La corriente del secundario es $|\mathbf{I}_2| = 10\,|\mathbf{I}_1|/|20 + j15|$, así que la potencia de la carga, $|\mathbf{I}_2|^2 \cdot 20$ (con $\tfrac{1}{2}$ si el fasor es de pico), crece con $|\mathbf{I}_1| = |\mathbf{V}_s|/|\mathbf{Z}_\text{ent}|$.
La carga de 20 Ω es fija: sólo $X$ se ajusta, y $|\mathbf{Z}_\text{ent}|$ es mínimo cuando su parte imaginaria se anula.

*Solución.*

$$
\frac{100}{20 + j15} = \frac{100(20 - j15)}{625} = 3.2 - j2.4\,\Omega,
\qquad
\mathbf{Z}_\text{ent} = 11.2 + j(9.6 - X)\,\Omega
$$

$$
X = 9.6\,\Omega
$$

*Verificación.*
La potencia de la carga es la que absorbe la parte real de la reflejada: $|\mathbf{I}_2|^2 \cdot 20 = (100/625) \cdot 20\,|\mathbf{I}_1|^2 = 3.2\,|\mathbf{I}_1|^2$.
Con datos supuestos $\mathbf{V}_s = 1\angle 0^\circ\,\text{V}$ de pico, la carga recibe $12.7551\,\text{mW}$ con $X = 9.6\,\Omega$ y $12.6542\,\text{mW}$ con $X = 8.6$ o $10.6\,\Omega$: el máximo está en 9.6 Ω.
El resultado no depende de $\mathbf{V}_s$ ni de los puntos.
La netlist de la caja reemplaza el capacitor por un conductor y mide la reactancia de entrada, $\operatorname{Im}\mathbf{Z}_\text{ent} = 9.6\,\Omega$, la que el capacitor tiene que anular.
