*Planteo.*
En la figura 12.68, una fuente en delta de 110 V eficaces y 60 Hz, secuencia abc ($\mathbf{V}_{ab} = 110\angle 0^\circ$, $\mathbf{V}_{bc} = 110\angle -120^\circ$, $\mathbf{V}_{ca} = 110\angle 120^\circ\,\text{V}$), alimenta por líneas de $1\,\Omega$ y 2 mH una estrella desbalanceada sin neutro: $16\,\Omega$ en la fase A, un capacitor de $133\,\mu\text{F}$ en la B y una bobina de 27 mH en la C.
Se piden la corriente $\mathbf{I}_{ab}$ que recorre la fuente $\mathbf{V}_{ab}$ de $a$ hacia $b$ y la corriente de línea $\mathbf{I}_{bB}$.

*Ecuaciones.*
Con $\omega = 376.991\,\text{rad/s}$, cada línea vale $1 + j0.753982\,\Omega$, el capacitor $-j19.9442\,\Omega$ y la bobina $j10.1788\,\Omega$; cada fase, línea más carga, suma $17 + j0.753982$, $1 - j19.1902$ y $1 + j10.9327\,\Omega$.
Para las corrientes de línea, la fuente pasa a su estrella equivalente, $\mathbf{V}_{an} = 63.5085\angle -30^\circ\,\text{V}$, y el centro flotante de la carga sale del teorema de Millman:

$$
\mathbf{V}_{Nn} = \frac{\sum \mathbf{V}_{xn}/\mathbf{Z}_x}{\sum 1/\mathbf{Z}_x}, \qquad \mathbf{I}_{xX} = \frac{\mathbf{V}_{xn} - \mathbf{V}_{Nn}}{\mathbf{Z}_x}
$$

Dentro de la delta, con las tres fuentes iguales, la corriente que circula es nula ($\mathbf{I}_{ab} + \mathbf{I}_{bc} + \mathbf{I}_{ca} = 0$), y la LCK en $a$ y en $b$, $\mathbf{I}_{aA} = \mathbf{I}_{ca} - \mathbf{I}_{ab}$ e $\mathbf{I}_{bB} = \mathbf{I}_{ab} - \mathbf{I}_{bc}$, da

$$
\mathbf{I}_{ab} = \frac{\mathbf{I}_{bB} - \mathbf{I}_{aA}}{3}
$$

*Solución.*
$\mathbf{V}_{Nn} = 138.301 + j18.5505\,\text{V}$, y las corrientes de línea son

$$
\mathbf{I}_{aA} = -5.02142 - j2.7364\,\text{A}, \qquad \mathbf{I}_{bB} = 2.0908 - j10.1818 = 10.3943\angle -78.3958^\circ\,\text{A}
$$

$$
\mathbf{I}_{ab} = \frac{7.11222 - j7.4454}{3} = 2.37074 - j2.48181 = 3.43217\angle -46.3112^\circ\,\text{A}
$$

Con fuentes ideales, $\mathbf{I}_{ab}$ queda fijada sólo si las tres fuentes tienen la misma impedancia interna (la netlist de la caja pone $1\,\text{m}\Omega$ en serie con cada una).

*Verificación.*
Las tres corrientes de línea suman cero; con $\mathbf{I}_{bc} = 7.70511\angle 87.9179^\circ$ e $\mathbf{I}_{ca} = 5.85285\angle -116.929^\circ\,\text{A}$, las diferencias $\mathbf{I}_{ca} - \mathbf{I}_{ab}$ e $\mathbf{I}_{ab} - \mathbf{I}_{bc}$ devuelven $\mathbf{I}_{aA}$ e $\mathbf{I}_{bB}$.
Balance de potencia: las tres fuentes de la delta entregan $839.454 - j130.319\,\text{VA}$, lo mismo que su estrella equivalente y que $\sum |\mathbf{I}_{xX}|^2\mathbf{Z}_x$ en líneas y carga.
La netlist de la caja simula la fuente en delta a 60 Hz.
