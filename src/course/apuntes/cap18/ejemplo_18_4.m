function ejemplo_18_4()
  % Ejemplo 18.4 (Alexander y Sadiku, 3.ª ed., sección 18.3, pp. 826–827): transformadas de sgn(t), e^(−a|t|) y sen t/t.
  % a) sgn(t) = 2u(t) − 1: 2/jω; b) e^(−a|t|): 2a/(a² + ω²); c) dualidad con el pulso de ancho 2.
  % Comprobaciones: b) en ω = 2 con a = 1; c) la inversa del rectángulo en t = 2 debe dar sen 2/2.
  % Respuesta del libro: a) 2/jω; b) 2a/(a² + ω²); c) π[u(ω + 1) − u(ω − 1)].
  a = 1; w = 2;   % b): 1/s y rad/s, datos supuestos de la comprobación
  Fb = 2 * integral(@(t) exp(-a * t) .* cos(w * t), 0, Inf, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  t = 2;          % c): s
  fc = integral(@(v) pi * cos(v * t), -1, 1, 'AbsTol', 1e-12, 'RelTol', 1e-10) / (2 * pi);
  printf('a) transformada de sgn(t) = %s\n', '2/(jω)');
  printf('b) transformada de e^(−a|t|) = %s\n', '2a/(a² + ω²)');
  printf('c) transformada de sen t/t = %s\n', 'π[u(ω + 1) − u(ω − 1)]');
  printf('b) F(2) con a = 1 = %.6g\n', Fb);
  printf('c) sen t/t en t = 2, por la inversa = %.6g\n', fc);
end
