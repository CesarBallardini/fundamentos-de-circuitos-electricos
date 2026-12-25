*Planteo.*
En la figura 12.58, una fuente en delta de 100 V eficaces ($100\angle 0^\circ$ de $b$ a $a$, $100\angle -120^\circ$ de $c$ a $b$ y $100\angle 120^\circ$ de $a$ a $c$, secuencia abc) alimenta por líneas de 5 Ω una delta desbalanceada: entre $A$ y $B$, 8 Ω y $-j6\,\Omega$ en serie; entre $A$ y $C$, 4 Ω y $j3\,\Omega$; entre $B$ y $C$, 10 Ω.
Se pide la potencia real que absorbe la carga.

*Ecuaciones.*
La fuente se reemplaza por su estrella equivalente, que da las mismas tensiones de línea: $\mathbf{V}_{an} = 57.735\angle -30^\circ$, $\mathbf{V}_{bn} = 57.735\angle -150^\circ$, $\mathbf{V}_{cn} = 57.735\angle 90^\circ\,\text{V}$.
Con $n$ como referencia, las LCK en $A$, $B$ y $C$ (admitancias $0.2\,\text{S}$ de cada línea, $0.08 + j0.06$ de AB, $0.16 - j0.12$ de AC y $0.1\,\text{S}$ de BC) son

$$
\begin{bmatrix} 0.44 - j0.06 & -0.08 - j0.06 & -0.16 + j0.12 \\ -0.08 - j0.06 & 0.38 + j0.06 & -0.1 \\ -0.16 + j0.12 & -0.1 & 0.46 - j0.12 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix}
=
0.2 \begin{bmatrix} \mathbf{V}_{an} \\ \mathbf{V}_{bn} \\ \mathbf{V}_{cn} \end{bmatrix}
$$

y la potencia de la carga es $P = \sum |\mathbf{I}_\text{rama}|^2 R_\text{rama}$.

*Solución.*
El sistema da $\mathbf{V}_A = 25.1491\angle -18.9086^\circ$, $\mathbf{V}_B = 22.3831\angle -164.399^\circ$ y $\mathbf{V}_C = 14.3445\angle 98.9579^\circ\,\text{V}$.
Las corrientes de rama son $\mathbf{I}_{AB} = (\mathbf{V}_A - \mathbf{V}_B)/(8 - j6) = 4.54004\angle 34.1808^\circ\,\text{A}$, $\mathbf{I}_{BC} = (\mathbf{V}_B - \mathbf{V}_C)/10 = 2.79474\angle -133.747^\circ\,\text{A}$ e $\mathbf{I}_{CA} = (\mathbf{V}_C - \mathbf{V}_A)/(4 + j3) = 6.85706\angle 102.514^\circ\,\text{A}$:

$$
P = 4.54004^2 \cdot 8 + 2.79474^2 \cdot 10 + 6.85706^2 \cdot 4 = 164.896 + 78.106 + 188.077 = 431.079\,\text{W}
$$

*Verificación.*
Balance de potencia: las corrientes de línea, $\mathbf{I}_a = 6.68157\angle -38.3268^\circ$, $\mathbf{I}_b = 7.29642\angle -141.224^\circ$ e $\mathbf{I}_c = 8.72454\angle 87.065^\circ\,\text{A}$, suman cero, y con ellas la fuente entrega $1301.07 + j17.3863\,\text{VA}$.
Las líneas disipan $5(6.68157^2 + 7.29642^2 + 8.72454^2) = 869.993\,\text{W}$, y $869.993 + 431.079 = 1301.07\,\text{W}$; la reactiva, $-6 \cdot 4.54004^2 + 3 \cdot 6.85706^2 = 17.3863\,\text{var}$, también cierra.
La netlist de la caja simula el circuito con la estrella equivalente de la fuente.
