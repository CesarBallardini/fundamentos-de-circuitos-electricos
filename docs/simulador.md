# Simulador SPICE en el navegador

Esta página muestra **ngspice** compilado a WebAssembly y ejecutado dentro de la página, sin servidor ni
instalación. Cada bloque de código marcado como `spice` se convierte en un editor: se puede modificar el netlist
y pulsar **Simular** (o <kbd>Ctrl</kbd>+<kbd>Enter</kbd>). Los resultados aparecen en tres pestañas:

- **Resultados**: tabla de tensiones de nodo y corrientes de rama (en `.op`) o un resumen por vector (en los
  barridos), con prefijos del SI.
- **Gráfico**: curvas en SVG, con lectura de valores al pasar el puntero. En `.ac` el eje de frecuencia es
  logarítmico y se elige entre magnitud en dB y fase en grados.
- **Consola**: la salida de ngspice, con los errores y advertencias primero.

El motor se descarga recién al pulsar **Simular** por primera vez y lo comparten todos los ejemplos de la página.
Si una simulación tarda más de 5 s, el motor se reinicia solo.

!!! tip "Pestañas sincronizadas"
    Cada ejemplo tiene la misma solución en SPICE, Python y Octave. Al elegir una pestaña en un ejemplo, todos
    los demás cambian a la misma.

## 1. Punto de operación (`.op`): divisor de tensión

Una fuente de 10 V alimenta \(R_1 = 1\,\text{k}\Omega\) en serie con el paralelo de \(R_2 = R_3 = 2\,\text{k}\Omega\).
El paralelo vale \(1\,\text{k}\Omega\), así que

\[
V_2 = 10\,\text{V}\cdot\frac{1\,\text{k}\Omega}{1\,\text{k}\Omega + 1\,\text{k}\Omega} = 5\,\text{V},
\qquad I = \frac{10\,\text{V}}{2\,\text{k}\Omega} = 5\,\text{mA}.
\]

=== "SPICE (Interactivo)"

    ```spice
    Divisor de tensión con carga
    V1 1 0 DC 10
    R1 1 2 1k
    R2 2 0 2k
    R3 2 0 2k
    .op
    .end
    ```

=== "Python"

    ```python
    import numpy as np

    # Análisis nodal: incógnitas V1, V2 e I (corriente de la fuente).
    G1, G2, G3 = 1 / 1e3, 1 / 2e3, 1 / 2e3
    A = np.array([
        [G1, -G1, 1.0],
        [-G1, G1 + G2 + G3, 0.0],
        [1.0, 0.0, 0.0],
    ])
    b = np.array([0.0, 0.0, 10.0])
    v1, v2, i_v1 = np.linalg.solve(A, b)
    print(f"V(2) = {v2:.4f} V, I(V1) = {i_v1 * 1e3:.4f} mA")
    ```

=== "Octave"

    ```matlab
    % Análisis nodal: incógnitas V1, V2 e I (corriente de la fuente).
    G1 = 1/1e3; G2 = 1/2e3; G3 = 1/2e3;
    A = [ G1, -G1,          1;
         -G1,  G1 + G2 + G3, 0;
          1,   0,            0];
    b = [0; 0; 10];
    x = A \ b;
    printf("V(2) = %.4f V, I(V1) = %.4f mA\n", x(2), x(3) * 1e3);
    ```

La corriente de la fuente sale negativa en SPICE: por convención, la corriente de rama de una fuente se mide
entrando por su terminal positivo.

## 2. Barrido de continua (`.dc`): diodo con resistencia serie

Se barre la fuente de 0 a 5 V y se observa la tensión sobre el diodo, que se estabiliza cerca de 0,6–0,7 V
mientras la corriente crece casi linealmente.

=== "SPICE (Interactivo)"

    ```spice
    Diodo con resistencia serie
    V1 1 0 DC 0
    R1 1 2 1k
    D1 2 0 DMOD
    .model DMOD D(IS=1e-14 N=1)
    .dc V1 0 5 0.05
    .end
    ```

=== "Python"

    ```python
    import numpy as np
    from scipy.optimize import brentq

    IS, N, VT, R = 1e-14, 1.0, 0.025852, 1e3   # VT = kT/q a 27 °C

    def vd(vin):
        # Ley de Kirchhoff: (vin - vd)/R = IS (exp(vd/(N VT)) - 1)
        f = lambda v: (vin - v) / R - IS * np.expm1(v / (N * VT))
        return brentq(f, -1.0, max(vin, 1e-9))

    for vin in (1.0, 2.5, 5.0):
        v = vd(vin)
        print(f"Vin = {vin:.1f} V -> Vd = {v:.4f} V, I = {(vin - v) / R * 1e3:.3f} mA")
    ```

=== "Octave"

    ```matlab
    IS = 1e-14; N = 1; VT = 0.025852; R = 1e3;   % VT = kT/q a 27 °C
    for vin = [1.0, 2.5, 5.0]
      f = @(v) (vin - v) / R - IS * expm1(v / (N * VT));
      v = fzero(f, [-1, max(vin, 1e-9)]);
      printf("Vin = %.1f V -> Vd = %.4f V, I = %.3f mA\n", vin, v, (vin - v) / R * 1e3);
    end
    ```

## 3. Respuesta en frecuencia (`.ac`): pasabajos RC

Con \(R = 1\,\text{k}\Omega\) y \(C = 159{,}15\,\text{nF}\), la frecuencia de corte es
\(f_c = \frac{1}{2\pi R C} \approx 1\,\text{kHz}\). La función de transferencia es

\[
H(j\omega) = \frac{1}{1 + j\omega R C},
\qquad |H(j\omega_c)| = \frac{1}{\sqrt{2}} \approx -3{,}01\,\text{dB},
\qquad \angle H(j\omega_c) = -45^\circ.
\]

=== "SPICE (Interactivo)"

    ```spice
    Pasabajos RC
    V1 in 0 AC 1
    R1 in out 1k
    C1 out 0 159.15n
    .ac dec 20 10 100k
    .end
    ```

=== "Python"

    ```python
    import numpy as np

    R, C = 1e3, 159.15e-9
    f = np.logspace(1, 5, 81)               # 10 Hz a 100 kHz, 20 puntos por década
    H = 1 / (1 + 1j * 2 * np.pi * f * R * C)
    fc = 1 / (2 * np.pi * R * C)
    k = np.argmin(abs(np.log10(f / fc)))
    print(f"fc = {fc:.1f} Hz")
    print(f"|H| = {20 * np.log10(abs(H[k])):.2f} dB, fase = {np.degrees(np.angle(H[k])):.1f}° en f = {f[k]:.1f} Hz")
    ```

=== "Octave"

    ```matlab
    R = 1e3; C = 159.15e-9;
    f = logspace(1, 5, 81);                 % 10 Hz a 100 kHz, 20 puntos por década
    H = 1 ./ (1 + 1j * 2 * pi * f * R * C);
    fc = 1 / (2 * pi * R * C);
    [~, k] = min(abs(log10(f / fc)));
    printf("fc = %.1f Hz\n", fc);
    printf("|H| = %.2f dB, fase = %.1f° en f = %.1f Hz\n", 20 * log10(abs(H(k))), rad2deg(angle(H(k))), f(k));
    ```

## 4. Régimen transitorio (`.tran`): carga de un capacitor

Un escalón de 1 V carga \(C = 1\,\mu\text{F}\) a través de \(R = 1\,\text{k}\Omega\). La constante de tiempo es
\(\tau = R C = 1\,\text{ms}\) y la tensión del capacitor sigue

\[
v_C(t) = 1\,\text{V}\,\left(1 - e^{-t/\tau}\right).
\]

=== "SPICE (Interactivo)"

    ```spice
    Carga de un capacitor (escalón)
    V1 in 0 PULSE(0 1 0 1u 1u 10m 20m)
    R1 in out 1k
    C1 out 0 1u
    .tran 10u 5m
    .end
    ```

=== "Python"

    ```python
    import numpy as np

    R, C = 1e3, 1e-6
    tau = R * C
    t = np.linspace(0, 5e-3, 501)
    vc = 1.0 * (1 - np.exp(-t / tau))
    for n in range(1, 6):
        print(f"t = {n} tau -> vC = {1 - np.exp(-n):.4f} V")
    ```

=== "Octave"

    ```matlab
    R = 1e3; C = 1e-6;
    tau = R * C;
    t = linspace(0, 5e-3, 501);
    vc = 1.0 * (1 - exp(-t / tau));
    for n = 1:5
      printf("t = %d tau -> vC = %.4f V\n", n, 1 - exp(-n));
    end
    ```

## Python y Octave en el navegador

En las cajas «Código del ejemplo» de los apuntes y «Código del problema» de las respuestas, cada programa de Python
y de Octave tiene debajo los botones **Ejecutar**, **Editar** y **Restaurar original**. **Editar** cambia el código
por un editor, y **Ejecutar** (o <kbd>Ctrl</kbd>+<kbd>Enter</kbd>) corre lo que muestra el editor.

- **Python** corre con Pyodide, CPython compilado a WebAssembly, y muestra la salida debajo del programa. La primera
  vez se descargan unos 6 MB; NumPy y SciPy se bajan sólo si el programa los importa (unos 3 MB más con NumPy y
  17 MB con NumPy y SciPy).
- **Octave** abre debajo una consola de GNU Octave en WebAssembly, que corre el programa y queda abierta para seguir
  escribiendo órdenes. La primera vez se descargan unos 75 MB. La consola no muestra los avisos de matriz singular:
  en esta compilación de Octave, `rcond` de una matriz compleja de 2×2 o más da un valor sin sentido, y cada sistema
  con fasores avisaba aunque la solución es correcta.

El contenido de cada caja se carga recién al abrirla. Python y Octave quedan en la caché del navegador después de
la primera descarga, para todas las páginas.

## Cómo escribir un ejemplo nuevo

En Markdown, basta un bloque de código con el lenguaje `spice`. La primera línea del netlist es el título (SPICE
la ignora como circuito) y debe haber al menos una línea de análisis (`.op`, `.dc`, `.ac` o `.tran`):

````markdown
```spice
Mi circuito
V1 1 0 DC 5
R1 1 0 1k
.op
.end
```
````

Si falta `.end`, el simulador lo agrega. Un netlist con sección `.control` ejecuta sus propios comandos y el
widget no agrega `run`.
