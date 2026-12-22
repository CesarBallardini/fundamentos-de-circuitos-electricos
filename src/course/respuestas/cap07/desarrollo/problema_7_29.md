*Planteo.*
Se piden las gráficas de a) $x(t) = 10e^{-t}u(t-1)$, b) $y(t) = 10e^{-(t-1)}u(t)$ y c) $z(t) = \cos 4t\,\delta(t-1)$.

*Ecuaciones.*
El escalón decide desde qué instante existe la exponencial, pero no la desplaza: la exponencial conserva su propio argumento.
Para el impulso vale la propiedad $f(t)\,\delta(t - a) = f(a)\,\delta(t - a)$.

*Solución.*
a) $x$ vale 0 antes de $t = 1$; en $t = 1$ salta a $10e^{-1} = 3.679$ y desde allí decae como $10e^{-t}$, con constante de tiempo de 1 s.

b) $y$ vale 0 antes de $t = 0$; en $t = 0$ salta a $10e^{1} = 27.18$ y desde allí decae como $10e^{-(t-1)}$, que vale 10 en $t = 1$.

c) Sólo importa el valor del coseno en $t = 1$, con el ángulo en radianes:

$$
z(t) = \cos(4)\,\delta(t-1) = -0.6536\,\delta(t-1)
$$

Es un impulso negativo en $t = 1$, de área $-0.6536$.

*Verificación.*
a) En $t = 2$, $x = 10e^{-2} = 1.353$, que es $3.679/e$: un segundo después del salto, la señal es $1/e$ del valor del salto.
b) La relación entre las dos es $y = 10e^{-(t-1)} = e \cdot 10e^{-t}$: misma forma que $x$ multiplicada por $e$, pero encendida en $t = 0$ en lugar de $t = 1$.
c) La integral de $z$ sobre cualquier intervalo que contenga $t = 1$ es $\cos 4 = -0.65364$.
