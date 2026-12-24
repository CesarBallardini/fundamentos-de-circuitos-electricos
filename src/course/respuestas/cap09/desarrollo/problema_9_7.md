*Planteo.*
Se pide demostrar que $f(\phi) = \cos\phi + j\operatorname{sen}\phi$ es igual a $e^{j\phi}$ (la identidad de Euler).

*Ecuaciones.*
Al derivar $f$ respecto de $\phi$:

$$
\frac{df}{d\phi} = -\operatorname{sen}\phi + j\cos\phi = j(\cos\phi + j\operatorname{sen}\phi) = j f(\phi),
\qquad
f(0) = 1
$$

*Solución.*
Sea $g(\phi) = f(\phi)\,e^{-j\phi}$.
Su derivada es

$$
\frac{dg}{d\phi} = \frac{df}{d\phi}\,e^{-j\phi} - j f(\phi)\,e^{-j\phi} = j f\,e^{-j\phi} - j f\,e^{-j\phi} = 0
$$

así que $g$ es constante e igual a $g(0) = f(0) = 1$.
Entonces $f(\phi)\,e^{-j\phi} = 1$, es decir, $f(\phi) = e^{j\phi}$.

*Verificación.*
Con la serie de Taylor, $e^{j\phi} = \sum_{n=0}^{\infty} (j\phi)^n/n!$; como $j^2 = -1$, los términos pares dan $1 - \phi^2/2! + \phi^4/4! - \dots = \cos\phi$ y los impares $j(\phi - \phi^3/3! + \dots) = j\operatorname{sen}\phi$.
Numéricamente, con $\phi = 1\,\text{rad}$ los diez primeros términos suman $0.540303 + j0.841471$, y $\cos 1 + j\operatorname{sen} 1 = 0.540302 + j0.841471$; la diferencia, $2.7 \times 10^{-7}$, es el resto de la serie.
