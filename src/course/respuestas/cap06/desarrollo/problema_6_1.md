*Planteo.*
Un capacitor de 5 F tiene entre sus terminales la tensión $v = 2te^{-3t}\,\text{V}$; se piden la corriente $i(t)$ y la potencia $p(t)$.
Se usa la convención pasiva: $i$ entra por el terminal positivo de $v$, de modo que $p = vi$ es la potencia absorbida.

*Ecuaciones.*
La relación del capacitor y la definición de potencia:

$$
i = C\,\frac{dv}{dt}, \qquad p = v\,i
$$

*Solución.*
La regla del producto da

$$
\frac{dv}{dt} = 2e^{-3t} - 6te^{-3t} = 2(1 - 3t)e^{-3t}\,\text{V/s}
$$

y entonces

$$
i(t) = 5 \cdot 2(1 - 3t)e^{-3t} = 10(1 - 3t)e^{-3t}\,\text{A}
$$

$$
p(t) = 2te^{-3t} \cdot 10(1 - 3t)e^{-3t} = 20t(1 - 3t)e^{-6t}\,\text{W}
$$

*Verificación.*
La energía almacenada es $w = Cv^2/2 = 2.5 \cdot 4t^2e^{-6t} = 10t^2e^{-6t}\,\text{J}$, y su derivada, $20te^{-6t} - 60t^2e^{-6t} = 20t(1 - 3t)e^{-6t}$, coincide con $p(t)$.
En $t = 0.1\,\text{s}$, la derivada numérica de $v$ por 5 F da 5.18573 A, lo mismo que $10 \cdot 0.7\,e^{-0.3}$.
