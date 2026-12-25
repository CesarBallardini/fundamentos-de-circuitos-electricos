*Planteo.*
En la figura 14.78, entre los bornes de la izquierda está la bobina $L$, y en paralelo con ella la rama del capacitor $C$ (arriba) en serie con el resistor $R$ (a la derecha).
Se pide la frecuencia de resonancia: aquella en que la admitancia de entrada es real.

*Ecuaciones.*
La admitancia de entrada es la suma de las de las dos ramas:

$$
\mathbf{Y} = \frac{1}{j\omega L} + \frac{1}{R - j/(\omega C)} = -\frac{j}{\omega L} + \frac{R + j/(\omega C)}{R^2 + 1/(\omega^2 C^2)}
$$

*Solución.*
La parte imaginaria se anula cuando

$$
\frac{1}{\omega L} = \frac{1/(\omega C)}{R^2 + 1/(\omega^2 C^2)}
\quad\Longleftrightarrow\quad
R^2 + \frac{1}{\omega^2 C^2} = \frac{L}{C}
$$

Al despejar $\omega$:

$$
\omega_0 = \frac{1}{C\sqrt{L/C - R^2}} = \frac{1}{\sqrt{LC - R^2C^2}}
$$

Sólo existe si $R^2 < L/C$; con una $R$ mayor, la susceptancia no se anula a ninguna frecuencia finita.

*Verificación.*
Caso límite: con $R \to 0$ la rama es un capacitor solo, y $\omega_0 \to 1/\sqrt{LC}$, la resonancia del LC en paralelo.
Con datos supuestos $L = 1\,\text{H}$, $C = 1\,\text{F}$ y $R = 0.5\,\Omega$, la fórmula da $\omega_0 = 1/\sqrt{0.75} = 1.1547\,\text{rad/s}$; allí $1/(\omega C) = 0.866025\,\Omega$, $R^2 + 1/(\omega^2 C^2) = 0.25 + 0.75 = 1$, y la susceptancia es $-1/1.1547 + 0.866025/1 = 0$.
