*Planteo.*
En el esquema, un generador balanceado alimenta, por una línea de $0.5 + j2\,\Omega$ por fase, una estrella balanceada $\mathbf{Z}_Y$ que toma 450 kW con factor de potencia 0.708 en atraso y 440 V eficaces de línea en sus bornes.
Se pide la tensión de línea en el generador.

*Ecuaciones.*
La tensión de fase en la carga se toma como referencia, $\mathbf{V}_{AN} = 440/\sqrt{3}\angle 0^\circ = 254.034\angle 0^\circ\,\text{V}$.
La corriente de línea sale de la potencia de la carga y atrasa $\theta = \arccos 0.708 = 44.9276^\circ$ respecto de $\mathbf{V}_{AN}$; la LTK en la fase a da la tensión del generador:

$$
I_L = \frac{P}{\sqrt{3}\,V_L\,\text{fp}}, \qquad \mathbf{V}_{an} = \mathbf{V}_{AN} + \mathbf{I}_a(0.5 + j2), \qquad V_L' = \sqrt{3}\,|\mathbf{V}_{an}|
$$

*Solución.*

$$
I_L = \frac{450000}{\sqrt{3} \cdot 440 \cdot 0.708} = 834.000\,\text{A}, \qquad \mathbf{I}_a = 834.000\angle -44.9276^\circ = 590.472 - j588.981\,\text{A}
$$

La caída en la línea es $\mathbf{I}_a(0.5 + j2) = 1473.20 + j886.453 = 1719.33\angle 31.0362^\circ\,\text{V}$, mucho mayor que la tensión de fase de la carga:

$$
\mathbf{V}_{an} = 1727.23 + j886.453 = 1941.42\angle 27.1679^\circ\,\text{V}, \qquad V_L' = \sqrt{3} \cdot 1941.42 = 3362.65\,\text{V}
$$

Con 834 A la caída en la línea supera la tensión de la carga: el resultado es correcto para los datos, aunque no describe un sistema realista.

*Verificación.*
Balance de potencia: la carga absorbe $450000 + j448864\,\text{VA}$ ($Q = P\tan\theta$) y la línea $3 \cdot 834.000^2(0.5 + j2) = 1.04333 + j4.17334\,\text{MVA}$; la suma, $1.49333 + j4.62220\,\text{MVA}$, es $3\mathbf{V}_{an}\mathbf{I}_a^*$.
Su módulo, 4.85744 MVA, dividido por $\sqrt{3}\,I_L$ da otra vez $V_L' = 3362.65\,\text{V}$.
La respuesta impresa en el apéndice G, 2.109∠24.83° kV, suma la caída en la línea a los 440 V tomados como tensión de fase y mezcla tensión de línea y de fase.
