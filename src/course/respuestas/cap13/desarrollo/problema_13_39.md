*Planteo.*
Un transformador ideal de 1200/240 V eficaces tiene una impedancia de $60\angle -30^\circ\,\Omega$ en serie del lado de alta tensión y alimenta una carga de $0.8\angle 10^\circ\,\Omega$ del lado de baja; se conecta a 1200 V (esquema propio).
Se piden las corrientes primaria y secundaria, con $\mathbf{I}_1$ entrando por el punto del primario e $\mathbf{I}_2$ saliendo por el del secundario.

*Ecuaciones.*
La razón es $n = 240/1200 = 0.2$; la carga reflejada al primario es $\mathbf{Z}_L/n^2 = 25\,\mathbf{Z}_L$, y con las referencias elegidas $\mathbf{I}_2 = \mathbf{I}_1/n$:

$$
\mathbf{I}_1 = \frac{1200}{60\angle -30^\circ + 25 \cdot 0.8\angle 10^\circ},
\qquad
\mathbf{I}_2 = \frac{\mathbf{I}_1}{0.2}
$$

*Solución.*
La reflejada es $20\angle 10^\circ = 19.6962 + j3.47296\,\Omega$ y $60\angle -30^\circ = 51.9615 - j30\,\Omega$; la suma, $71.6577 - j26.527 = 76.4101\angle -20.3141^\circ\,\Omega$:

$$
\mathbf{I}_1 = \frac{1200}{76.4101\angle -20.3141^\circ} = 15.7047\angle 20.3141^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 78.5236\angle 20.3141^\circ\,\text{A}
$$

*Verificación.*
Del lado del secundario, $\mathbf{V}_2 = 0.8\angle 10^\circ \cdot \mathbf{I}_2 = 62.8189\angle 30.3141^\circ\,\text{V}$ y $\mathbf{V}_1 = \mathbf{V}_2/n = 314.095\angle 30.3141^\circ\,\text{V}$; la LTK del primario, $60\angle -30^\circ\,\mathbf{I}_1 + \mathbf{V}_1 = 1200\,\text{V}$, se cumple.
Balance de potencia: la fuente entrega $1200\,\mathbf{I}_1^* = 17673.5 - j6542.59\,\text{VA}$, la suma de $12815.7 - j7399.15\,\text{VA}$ de la impedancia serie y $4857.83 + j856.566\,\text{VA}$ de la carga.
La netlist de la caja simula el circuito y da las mismas corrientes.
