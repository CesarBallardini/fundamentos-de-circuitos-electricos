function ejemplo_18_1()
  % Ejemplo 18.1 (Alexander y Sadiku, 3.ª ed., sección 18.2, pp. 813–814): pares del impulso, de e^(jω0t) y del coseno.
  % a) selección del impulso; b) la inversa de δ(ω − ω0) es e^(jω0t)/2π; c) cos ω0t = (e^(jω0t) + e^(−jω0t))/2.
  % Comprobación de b): el área del pico 2ε/(ε² + (ω − ω0)²), la transformada de e^(jω0t)e^(−ε|t|), es 2π.
  % Respuesta del libro: a) e^(−jωt0) y 1; b) 2πδ(ω − ω0) y 2πδ(ω); c) πδ(ω − ω0) + πδ(ω + ω0).
  w0 = 3; eps = 0.1;   % rad/s; datos supuestos de la comprobación
  pico = @(w) 2 * eps ./ (eps^2 + (w - w0).^2);
  area = integral(pico, -Inf, w0, 'AbsTol', 1e-12, 'RelTol', 1e-10) + integral(pico, w0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  printf('a) transformada de δ(t − t0) = %s\n', 'e^(−jωt0)');
  printf('a) transformada de δ(t) = %s\n', '1');
  printf('b) transformada de e^(jω0t) = %s\n', '2π δ(ω − ω0)');
  printf('b) transformada de 1 = %s\n', '2π δ(ω)');
  printf('c) transformada de cos ω0t = %s\n', 'π δ(ω − ω0) + π δ(ω + ω0)');
  printf('b) área del pico con ε = 0.1 = %.6g\n', area);
end
