*Planteo.*
En la figura 13.134, la entrada está aplicada al devanado completo de un autotransformador ideal ($N_1$ vueltas arriba de la toma y $N_2$ de la toma al borne inferior, con un punto en el extremo superior de cada parte), y la carga $\mathbf{Z}_L$ está entre la toma y el borne inferior.
Se pide demostrar que $\mathbf{Z}_{ent} = (1 + N_1/N_2)^2\,\mathbf{Z}_L$.

*Ecuaciones.*
Las tensiones de las dos partes se suman y cada una es proporcional a sus vueltas; la carga ve la parte común:

$$
\frac{\mathbf{V}_1}{\mathbf{V}_2} = \frac{N_1 + N_2}{N_2},
\qquad
\mathbf{V}_2 = \mathbf{Z}_L\,\mathbf{I}_2
$$

La parte serie lleva $\mathbf{I}_1$ y la común $\mathbf{I}_2 - \mathbf{I}_1$; el núcleo ideal exige amperios-vuelta compensados:

$$
N_1\,\mathbf{I}_1 = N_2\,(\mathbf{I}_2 - \mathbf{I}_1)
\;\Rightarrow\;
\frac{\mathbf{I}_1}{\mathbf{I}_2} = \frac{N_2}{N_1 + N_2}
$$

*Solución.*

$$
\mathbf{Z}_{ent} = \frac{\mathbf{V}_1}{\mathbf{I}_1}
= \frac{N_1 + N_2}{N_2}\,\mathbf{V}_2 \cdot \frac{N_1 + N_2}{N_2}\,\frac{1}{\mathbf{I}_2}
= \left(\frac{N_1 + N_2}{N_2}\right)^2 \mathbf{Z}_L
= \left(1 + \frac{N_1}{N_2}\right)^2 \mathbf{Z}_L
$$

*Verificación.*
Potencia: $\mathbf{V}_1\mathbf{I}_1^* = \mathbf{V}_2\mathbf{I}_2^*$, porque los factores $(N_1 + N_2)/N_2$ y $N_2/(N_1 + N_2)$ se cancelan: el autotransformador ideal no absorbe potencia.
Caso límite: con $N_1 = 0$ la entrada queda unida a la carga y $\mathbf{Z}_{ent} = \mathbf{Z}_L$, como da la fórmula.
Ejemplo numérico (datos supuestos): con $N_1 = 200$, $N_2 = 100$ y $\mathbf{Z}_L = 10\,\Omega$, la fórmula da $90\,\Omega$; una corriente de entrada de 1 A produce $I_2 = 3\,\text{A}$, $V_2 = 30\,\text{V}$ y $V_1 = 90\,\text{V}$, la misma impedancia.
