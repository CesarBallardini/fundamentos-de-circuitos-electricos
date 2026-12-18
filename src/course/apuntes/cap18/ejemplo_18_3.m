function ejemplo_18_3()
  % Ejemplo 18.3 (Alexander y Sadiku, 3.ª ed., sección 18.2, p. 815): transformada de la exponencial de encendido.
  % Figura 18.7: f = e^(−at)u(t); F(ω) = 1/(a + jω). Se comprueba con a = 2 y ω = 1 (datos supuestos).
  % Respuesta del libro: F(ω) = 1/(a + jω).
  a = 2; w = 1;   % 1/s y rad/s, datos supuestos de la comprobación
  re = integral(@(t) exp(-a * t) .* cos(w * t), 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  im = -integral(@(t) exp(-a * t) .* sin(w * t), 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  F = re + 1i * im;
  printf('F(ω) = %s\n', '1/(a + jω)');
  printf('|F(1)| con a = 2 = %.6g\n', abs(F));
  printf('ángulo de F(1) con a = 2 = %.6g °\n', angle(F) * 180 / pi);
end
