# Erratas del apéndice G

Cada capítulo se resuelve primero sin mirar el apéndice G del libro, «Respuestas a los problemas con número impar».
Después, cada respuesta propia se compara con la impresa. Cuando no coinciden, se rehace el planteo desde el
enunciado y la figura; el apéndice nunca cambia una solución, sólo un error propio hallado así la corrige. Esta
página reúne lo que la comparación encontró en el apéndice.

Por ahora están revisados los capítulos 4 a 6. Las diferencias de redondeo (unas pocas unidades en la última cifra
impresa) no figuran.

Cada número de problema lleva a la sección de la respuesta que lo contiene.

## Respuestas impresas con error

| Problema | Qué imprime el apéndice G | Valor que corresponde al enunciado |
|:--|:--|:--|
| [5.5](cap05-amplificadores-operacionales.md#seccion-52) | 0.9999990. | 0.9999900 con A = 10⁵; el valor impreso corresponde a A = 10⁶. |
| [6.65](cap06-capacitores-e-inductores.md#seccion-65) | En b), 80 J. | 0.5 mJ: 80 J es toda la energía almacenada en los reactores, no la que recibe la caja (∫v·i dt, con v de milivolts). Las corrientes que el mismo apéndice da en c) llevan a 0.5 mJ. |
| [6.69](cap06-capacitores-e-inductores.md#seccion-66) | La figura G.8 rotula los ejes en V y s. | Los números de la figura son correctos, pero en µV y ms. |

## Respuestas impresas que siguen otra lectura del enunciado

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [4.87](cap04-teoremas-de-circuitos.md#seccion-410) | Is = 10 mA y Rs = 8 kΩ, con el resistor de 2 kΩ en paralelo, como dice el enunciado. Esos valores dan lecturas de 9.9751 mA y 9.8765 mA; el enunciado imprime la segunda truncada (9.876 mA), y con ella Rs resulta negativa (véase [Erratas probables de los enunciados](erratas-de-enunciados.md)). | El resistor en serie con el amperímetro, que da Is = 9.976 mA y Rs = 199.5 kΩ. |
| [5.7](cap05-amplificadores-operacionales.md#seccion-52) | vd = −100 nV, con la definición del capítulo vd = v2 − v1. | +100 nV con la polaridad de la figura; la respuesta da también el valor con vd = v2 − v1. |
| [5.49](cap05-amplificadores-operacionales.md#seccion-57) | R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ: la resistencia de entrada es R1. | R1 + R2 = 10 kΩ, la que ve cada fuente en modo común; la respuesta da también el diseño con R1 = 10 kΩ. |
| [5.79](cap05-amplificadores-operacionales.md#seccion-59) | −14.61 V, la salida saturada de una simulación con alimentación de ±15 V. | −5 V, el punto de equilibrio del modelo ideal, que es inestable porque la realimentación es positiva; la nota explica la saturación. |
| [5.81](cap05-amplificadores-operacionales.md#seccion-59) | 343.4 mV y 24.51 µA, con el macromodelo del LM324 de PSpice. | 350.0 mV y 25.00 µA, con un modelo lineal del LM324 (A = 10⁵), porque ngspice no trae el macromodelo. |
| [6.67](cap06-capacitores-e-inductores.md#seccion-66) | 100 cos 50t mV, sin término constante: el capacitor arranca con vo(0) = 100 mV. | El enunciado no da vo(0); con vo(0) = 0, −100(1 − cos 50t) mV. La respuesta da las dos. |
