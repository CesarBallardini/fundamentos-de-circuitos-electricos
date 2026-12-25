*Planteo.*
En el esquema, tres cargas trifásicas balanceadas en paralelo se alimentan con 13.8 kV de línea, sin impedancia de línea: la carga 1 toma 250 kVA con fp 0.8 en atraso, la 2, 300 kVA con fp 0.95 en adelanto y la 3, 450 kVA con fp 1.
Se piden la corriente de línea y el factor de potencia de la fuente.

*Ecuaciones.*
Las potencias complejas de cargas en paralelo se suman; cada una es $|\mathbf{S}_k|\angle\theta_k$, con $\theta_k$ positivo en atraso y negativo en adelanto.
La corriente de línea y el factor de potencia salen del total:

$$
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2 + \mathbf{S}_3, \qquad I_L = \frac{|\mathbf{S}|}{\sqrt{3}\,V_L}, \qquad \text{fp} = \frac{P}{|\mathbf{S}|}
$$

*Solución.*
$\mathbf{S}_1 = 250\angle 36.8699^\circ = 200 + j150\,\text{kVA}$, $\mathbf{S}_2 = 300\angle -18.1949^\circ = 285 - j93.675\,\text{kVA}$ y $\mathbf{S}_3 = 450\,\text{kVA}$:

$$
\mathbf{S} = 935000 + j56325 = 936695\angle 3.44737^\circ\,\text{VA}
$$

$$
I_L = \frac{936695}{\sqrt{3} \cdot 13800} = 39.1885\,\text{A}, \qquad \text{fp} = \frac{935000}{936695} = 0.99819, \text{ en atraso}
$$

*Verificación.*
Corrientes de cada carga como fasores, con $\mathbf{V}_{AN} = 13800/\sqrt{3} = 7967.43\angle 0^\circ\,\text{V}$ y $\mathbf{I}_k = (\mathbf{S}_k/3/\mathbf{V}_{AN})^*$: sus módulos son 10.4592, 12.5511 y 18.8266 A, y su suma fasorial, $39.1176 - j2.35647\,\text{A}$, tiene módulo 39.1885 A, la $I_L$ hallada.
La suma de los módulos, 41.8369 A, es mayor porque las tres corrientes no están en fase.
